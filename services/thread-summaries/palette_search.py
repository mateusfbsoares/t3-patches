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


def search_rows(db, previous, summaries):
    """Follow T3's searchable thread scope, including settled rows outside the client window."""
    rows = db.execute("""
        select thread_id, title, created_at, updated_at, payload_json
        from orchestration_v2_projection_threads
        where deleted_at is null and archived_at is null
    """)
    result = {}
    for thread_id, title, created, updated, payload in rows:
        thread = json.loads(payload)
        lineage = thread.get('lineage') or {}
        if title.strip().casefold() in ('pin', '📌', '📌️'):
            continue
        if (lineage.get('relationshipToParent') == 'subagent'
                or lineage.get('workflowStep') or thread.get('delegatedFrom')
                or (thread.get('handoff') or {}).get('state') == 'departed'):
            continue
        old = previous.get(thread_id)
        settled = bool(thread.get('settledAt'))
        if old and old['updated'] == updated and old['settled'] and settled:
            messages = old['messages']
        else:
            messages = recent_messages(db, thread_id)
        summary = summaries.get('threads', {}).get(thread_id, {})
        titles = summaries.get('titleHistory', {}).get(thread_id, [])
        row = {
            'title': title, 'generated': summary.get('title'), 'titles': titles,
            'descriptions': summary.get('descriptions') or [summary.get('description', '')],
            'messages': messages, 'updated': updated, 'settled': settled,
            'activity': max((message['at'] for message in messages), default=created),
        }
        if lineage.get('sideChat'):
            row['sideChat'] = True
            if lineage.get('parentThreadId'):
                row['parentThreadId'] = lineage['parentThreadId']
        result[thread_id] = row
    return result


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
                return
            version = self.version
        else:
            version = uuid.uuid4().hex
            self.write(self.base, {'version': version, 'threads': rows})
            changes = {}
        self.write(self.delta, {'version': version, 'environmentId': environment, 'threads': changes})
        self.version, self.rows, self.changes = version, rows, changes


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
    stamp = None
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
            revision = (version, stamp)
            if revision != published or not index.base.exists() or not index.delta.exists():
                db.execute('begin')
                try:
                    rows = search_rows(db, index.rows, summaries)
                finally:
                    db.rollback()
                index.publish(environment, rows)
                published = revision
        except FileNotFoundError:
            pass  # Waiting for the first summary file or a frontend switch.
        except (sqlite3.Error, OSError, ValueError, KeyError) as error:
            source.close()
            published = None
            log(f'Palette search refresh failed ({type(error).__name__})')
            time.sleep(10)
        time.sleep(1)
