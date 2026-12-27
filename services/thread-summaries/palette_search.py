"""Read-only desktop search snapshots, independent of model calls and retries."""

import json
import re
import sqlite3
import time
import uuid

# Keep webhook credentials out of excerpts, including JSON-escaped URLs.
WEBHOOK = re.compile(
    r"""(/(?:v1\\*/hooks\\*/[0-9a-f]{16}|api\\*/hooks)\\*/[^/\s"'\\]+\\*/)(?:[A-Za-z0-9_-]|%[\da-fA-F]{2})+"""
)
# Events that may cascade across threads or rewrite projection state trigger a full scan.
CROSS_THREAD_EVENT_MARKERS = (
    "delete", "archive", "restore", "handoff", "merge", "migrate", "rebuild", "reset", "bulk",
)
MAX_DIRTY_BATCH = 64


def dirty_threads(db, last_sequence):
    """Return (dirty_thread_ids_or_None, high_water) from orchestration_events.

    Returns dirty=None whenever a conservative full scan is safer:
    - initial scan (last_sequence is None)
    - sequence reset or truncation (high_water < last_sequence)
    - database changed without advancing sequence (high_water == last_sequence),
      which can indicate a projection rewrite or out-of-band update
    - any event outside single-thread scope, missing stream_id, or with cross-thread risk
    - large batches (> MAX_DIRTY_BATCH threads)
    """
    high_water = db.execute("select coalesce(max(sequence), 0) from orchestration_events").fetchone()[0]
    if last_sequence is None or high_water <= last_sequence:
        return None, high_water
    dirty = set()
    for kind, stream_id, event_type in db.execute(
        "select distinct aggregate_kind, stream_id, event_type"
        " from orchestration_events where sequence > ? and sequence <= ?",
        (last_sequence, high_water),
    ):
        if kind != "thread" or not isinstance(stream_id, str) or not stream_id:
            return None, high_water
        lowered = (event_type or "").lower()
        if any(marker in lowered for marker in CROSS_THREAD_EVENT_MARKERS):
            return None, high_water
        dirty.add(stream_id)
        if len(dirty) > MAX_DIRTY_BATCH:
            return None, high_water
    if not dirty:
        return None, high_water
    return dirty, high_water


def recent_messages(db, thread_id):
    """Two human prompts, one final reply per answered run, plus the ongoing reply."""
    messages = []
    prompts = 0
    answered = set()
    rows = db.execute("""
        select m.message_id, m.run_id, m.role, m.updated_at, m.payload_json, r.status, m.search_text
        from orchestration_v2_projection_messages m
        left join orchestration_v2_projection_runs r on r.run_id = m.run_id
        where m.thread_id = ? and r.status is not 'rolled_back'
          and m.message_id not like 'async-answer:%'
          and (r.status is not 'cancelled' or exists (
              select 1 from orchestration_v2_projection_turn_items i
              where i.thread_id = m.thread_id and i.run_id = r.run_id
                and i.type in ('user_message', 'assistant_message')
                and json_valid(i.payload_json)
                and json_extract(i.payload_json, '$.messageId') = +m.message_id
                and (json_extract(i.payload_json, '$.inputIntent') is not 'queued_turn'
                     or json_extract(r.payload_json, '$.startedAt') is not null)
          ))
        order by m.created_at desc, m.message_id desc
    """, (thread_id,))
    for message_id, run_id, role, at, payload, status, readable in rows:
        if role not in ('assistant', 'user') or '%3Athinking%3A' in message_id:
            continue
        message = json.loads(payload)
        if any(message.get(key) for key in ('notification', 'idleCompaction', 'workflowScript', 'delegatedCompletion')):
            continue
        text = (readable or message.get('text') or '').strip()
        if not text or text.startswith('[User attached one or more files without additional text.'):
            continue
        if role == 'user':
            if message.get('createdBy', 'user') != 'user':
                continue
            clean_text = WEBHOOK.sub(r'\1[withheld]', text)
            for prev in reversed(messages):
                if prev['source'] == 'assistant' and 'prompt' not in prev:
                    prev['prompt'] = ' '.join(clean_text.split())[:240]
            if prompts == 2:
                if all(m['source'] != 'assistant' or 'prompt' in m for m in messages):
                    break
                continue
            prompts += 1
            messages.append({
                'id': message_id, 'source': role, 'text': clean_text, 'at': at,
            })
            if prompts == 2 and len(answered) == 2 and all(
                m['source'] != 'assistant' or 'prompt' in m for m in messages
            ):
                break
            continue
        elif status not in ('running', 'starting', 'waiting', 'preparing', 'queued'):
            # Progress updates in a completed turn must not displace the preceding answer.
            key = run_id or message_id
            if key in answered or len(answered) == 2:
                continue
            answered.add(key)
        messages.append({
            'id': message_id, 'source': role, 'text': WEBHOOK.sub(r'\1[withheld]', text), 'at': at,
        })
    return messages


def _thread_base_row(db, thread_id, title, created, updated, payload, old=None, reuse_settled=False):
    """Build the SQL-derived portion of a searchable thread row, or None if excluded."""
    thread = json.loads(payload)
    lineage = thread.get('lineage') or {}
    if title.strip().casefold() in ('pin', '📌', '📌️'):
        return None
    if (lineage.get('relationshipToParent') == 'subagent'
            or lineage.get('workflowStep') or thread.get('delegatedFrom')
            or (thread.get('handoff') or {}).get('state') == 'departed'):
        return None
    settled = bool(thread.get('settledAt'))
    if reuse_settled and old and old['updated'] == updated and old['settled'] and settled:
        messages = old['messages']
    else:
        messages = recent_messages(db, thread_id)
    row = {
        'title': title,
        'messages': messages,
        'updated': updated,
        'settled': settled,
        'activity': max((message['at'] for message in messages), default=created),
    }
    if lineage.get('sideChat'):
        row['sideChat'] = True
        if lineage.get('parentThreadId'):
            row['parentThreadId'] = lineage['parentThreadId']
    return row


def merge_summaries(base_rows, summaries):
    """Combine SQL-derived thread data with summary metadata without touching SQLite."""
    summary_threads = summaries.get('threads', {})
    summary_history = summaries.get('titleHistory', {})
    result = {}
    for thread_id, base in base_rows.items():
        summary = summary_threads.get(thread_id, {})
        titles = summary_history.get(thread_id, [])
        row = {
            **base,
            'generated': summary.get('title'),
            'titles': titles,
            'descriptions': summary.get('descriptions') or [summary.get('description', '')],
        }
        result[thread_id] = row
    return result


def search_rows(db, previous, summaries):
    """Follow T3's searchable thread scope, including settled rows outside the client window."""
    rows = db.execute("""
        select thread_id, title, created_at, updated_at, payload_json
        from orchestration_v2_projection_threads
        where deleted_at is null and archived_at is null
    """)
    base_rows = {}
    for thread_id, title, created, updated, payload in rows:
        base = _thread_base_row(
            db, thread_id, title, created, updated, payload,
            old=previous.get(thread_id), reuse_settled=True,
        )
        if base is not None:
            base_rows[thread_id] = base
    return merge_summaries(base_rows, summaries)


class SearchState:
    """Incrementally maintain SQL-derived thread rows with conservative full-scan fallbacks."""

    def __init__(self):
        self.base_rows = {}
        self.raw_visible_ids = set()
        self.msg_signatures = {}
        self.last_sequence = None
        self.last_identity = None

    def reset(self):
        self.base_rows = {}
        self.raw_visible_ids = set()
        self.msg_signatures = {}
        self.last_sequence = None
        self.last_identity = None

    def _message_signatures(self, db, thread_ids=None):
        if thread_ids is None:
            return {
                thread_id: (count, latest)
                for thread_id, count, latest in db.execute(
                    "select thread_id, count(*), coalesce(max(updated_at), '')"
                    " from orchestration_v2_projection_messages group by thread_id"
                )
            }
        placeholders = ",".join("?" for _ in thread_ids)
        return {
            thread_id: (count, latest)
            for thread_id, count, latest in db.execute(
                "select thread_id, count(*), coalesce(max(updated_at), '')"
                f" from orchestration_v2_projection_messages where thread_id in ({placeholders})"
                " group by thread_id",
                tuple(thread_ids),
            )
        }

    def _full_scan(self, db, force_refresh=False):
        signatures = self._message_signatures(db)
        rows = db.execute("""
            select thread_id, title, created_at, updated_at, payload_json
            from orchestration_v2_projection_threads
            where deleted_at is null and archived_at is null
        """).fetchall()
        new_base = {}
        new_visible = set()
        for thread_id, title, created, updated, payload in rows:
            new_visible.add(thread_id)
            old = None if force_refresh else self.base_rows.get(thread_id)
            same_msgs = (not force_refresh) and self.msg_signatures.get(thread_id) == signatures.get(thread_id)
            base = _thread_base_row(
                db, thread_id, title, created, updated, payload,
                old=old, reuse_settled=same_msgs,
            )
            if base is not None:
                new_base[thread_id] = base
        self.base_rows = new_base
        self.raw_visible_ids = new_visible
        self.msg_signatures = signatures

    def sync(self, db, identity):
        """Refresh SQL-derived rows inside an active read transaction. Returns 'incremental' or 'full'."""
        if self.last_identity != identity or self.last_sequence is None:
            self.reset()
            high_water = db.execute("select coalesce(max(sequence), 0) from orchestration_events").fetchone()[0]
            self._full_scan(db, force_refresh=True)
            self.last_sequence = high_water
            self.last_identity = identity
            return 'full'

        dirty, high_water = dirty_threads(db, self.last_sequence)
        if dirty is None:
            # Sequence went backwards (DB reset/restore): rebuild settled threads too.
            force_refresh = high_water < self.last_sequence
            self._full_scan(db, force_refresh=force_refresh)
            self.last_sequence = high_water
            return 'full'

        dirty_list = tuple(dirty)
        placeholders = ",".join("?" for _ in dirty_list)
        rows = db.execute(
            "select thread_id, title, created_at, updated_at, deleted_at, archived_at, payload_json"
            f" from orchestration_v2_projection_threads where thread_id in ({placeholders})",
            dirty_list,
        ).fetchall()
        found = {row[0]: row for row in rows}
        tentative_visible = set(self.raw_visible_ids)
        for thread_id in dirty_list:
            row = found.get(thread_id)
            if row is not None and row[4] is None and row[5] is None:
                tentative_visible.add(thread_id)
            else:
                tentative_visible.discard(thread_id)

        actual_count = db.execute(
            "select count(*) from orchestration_v2_projection_threads"
            " where deleted_at is null and archived_at is null"
        ).fetchone()[0]
        if actual_count != len(tentative_visible):
            self._full_scan(db, force_refresh=True)
            self.last_sequence = high_water
            return 'full'

        dirty_sigs = self._message_signatures(db, dirty_list)
        for thread_id in dirty_list:
            row = found.get(thread_id)
            if row is None or row[4] is not None or row[5] is not None:
                self.base_rows.pop(thread_id, None)
                self.msg_signatures.pop(thread_id, None)
                continue
            _, title, created, updated, _, _, payload = row
            base = _thread_base_row(
                db, thread_id, title, created, updated, payload,
                old=self.base_rows.get(thread_id), reuse_settled=False,
            )
            if base is None:
                self.base_rows.pop(thread_id, None)
            else:
                self.base_rows[thread_id] = base
            if thread_id in dirty_sigs:
                self.msg_signatures[thread_id] = dirty_sigs[thread_id]
            else:
                self.msg_signatures.pop(thread_id, None)

        self.raw_visible_ids = tentative_visible
        self.last_sequence = high_water
        return 'incremental'


class SearchIndex:
    """Keep a stable base and a small delta so every streamed chunk needn't rewrite every thread."""

    def __init__(self, output, write):
        self.base = output.with_name('thread-search-base.json')
        self.delta = output.with_name('thread-search.json')
        self.write = write
        self.rows = {}
        self.changes = {}
        self.version = None

    def publish(self, environment, rows):
        changes = dict(self.changes)
        for key, row in rows.items():
            if self.rows.get(key) != row:
                changes[key] = row
        removed = self.rows.keys() - rows.keys()
        if self.version and self.base.exists() and self.delta.exists() and len(changes) <= 32 and not removed:
            if changes == self.changes:
                return False
            version = self.version
        else:
            version = uuid.uuid4().hex
            self.write(self.base, {'version': version, 'threads': rows})
            changes = {}
        self.write(self.delta, {'version': version, 'environmentId': environment, 'threads': changes})
        self.version, self.rows, self.changes = version, rows, changes
        return True


class ReadOnlySnapshot:
    """Reuse a read-only connection, reopening it when the database file is replaced."""

    def __init__(self, path, connect):
        self.path = path
        self.connect = connect
        self.db = None
        self.identity = None

    def current(self):
        stat = self.path.stat()
        identity = (stat.st_dev, stat.st_ino)
        if self.db is None or self.identity != identity:
            self.close()
            self.db = self.connect()
            self.identity = identity
        version, = self.db.execute("pragma data_version").fetchone()
        return self.db, (*identity, version)

    def close(self):
        if self.db is not None:
            self.db.close()
            self.db = None
        self.identity = None


def watch_search(connect, database, output, write, environment, log):
    index = SearchIndex(output, write)
    source = ReadOnlySnapshot(database, connect)
    state = SearchState()
    stamp = None
    db_version = None
    published = None
    summaries = {}
    while True:
        try:
            stat = output.stat()
            modified = (stat.st_ino, stat.st_size, stat.st_mtime_ns)
            if modified != stamp:
                summaries = json.loads(output.read_text())
                stamp = modified
            db, version = source.current()
            if version != db_version:
                db.execute('begin')
                try:
                    state.sync(db, version[:2])
                finally:
                    db.rollback()
                db_version = version
            revision = (db_version, stamp)
            if revision != published or not index.base.exists() or not index.delta.exists():
                rows = merge_summaries(state.base_rows, summaries)
                index.publish(environment, rows)
                published = revision
        except FileNotFoundError:
            pass  # Waiting for the first summary file or a frontend switch.
        except (sqlite3.Error, OSError, ValueError, KeyError) as error:
            source.close()
            state.reset()
            db_version = None
            published = None
            log(f'Palette search refresh failed ({type(error).__name__})')
            time.sleep(10)
        time.sleep(1)
