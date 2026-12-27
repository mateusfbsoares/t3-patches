#!/usr/bin/env python3
"""Read-only synthetic fixture tests for thread-summaries, palette_search, and t3-now."""

from concurrent.futures import ThreadPoolExecutor
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SUMMARIES_DIR = ROOT / "services" / "thread-summaries"
NOW_PATH = ROOT / "services" / "now-threads" / "t3-now"
sys.path.insert(0, str(SUMMARIES_DIR))

import palette_search  # noqa: E402


def load_script(name, path):
    loader = importlib.machinery.SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def create_fixture_db(path):
    db = sqlite3.connect(path)
    db.executescript(
        """
        pragma journal_mode = wal;
        create table orchestration_events (
            sequence integer primary key,
            aggregate_kind text not null,
            stream_id text not null,
            event_type text not null,
            occurred_at text not null,
            payload_json text not null
        );
        create table orchestration_v2_projection_threads (
            thread_id text primary key,
            title text not null,
            created_at text not null,
            updated_at text not null,
            deleted_at text,
            archived_at text,
            payload_json text not null
        );
        create table orchestration_v2_projection_messages (
            message_id text primary key,
            thread_id text not null,
            run_id text,
            role text not null,
            created_at text not null,
            updated_at text not null,
            payload_json text not null,
            search_text text
        );
        create table orchestration_v2_projection_runs (
            run_id text primary key,
            thread_id text not null,
            status text not null,
            ordinal integer not null,
            completed_at text,
            payload_json text not null
        );
        create table orchestration_v2_projection_turn_items (
            item_id text primary key,
            thread_id text not null,
            run_id text not null,
            type text not null,
            payload_json text not null
        );
        """
    )
    db.commit()
    return db


def seed_thread(db, seq, thread_id, title, prompt_text, reply_text=None, settled=False, updated_at="2026-12-27T01:00:00Z"):
    payload = {"settledAt": updated_at} if settled else {}
    db.execute(
        "insert into orchestration_events values (?, 'thread', ?, 'thread.created', ?, ?)",
        (seq, thread_id, updated_at, json.dumps({"title": title})),
    )
    db.execute(
        "insert into orchestration_v2_projection_threads values (?, ?, ?, ?, null, null, ?)",
        (thread_id, title, updated_at, updated_at, json.dumps(payload)),
    )
    run_id = f"run-{thread_id}-1"
    db.execute(
        "insert into orchestration_v2_projection_runs values (?, ?, ?, 1, ?, ?)",
        (run_id, thread_id, "completed" if reply_text else "running", updated_at if reply_text else None, "{}"),
    )
    db.execute(
        "insert into orchestration_v2_projection_messages values (?, ?, ?, 'user', ?, ?, ?, ?)",
        (
            f"msg-{thread_id}-u1",
            thread_id,
            run_id,
            updated_at,
            updated_at,
            json.dumps({"id": f"msg-{thread_id}-u1", "text": prompt_text}),
            prompt_text,
        ),
    )
    if reply_text:
        db.execute(
            "insert into orchestration_v2_projection_messages values (?, ?, ?, 'assistant', ?, ?, ?, ?)",
            (
                f"msg-{thread_id}-a1",
                thread_id,
                run_id,
                updated_at,
                updated_at,
                json.dumps({"id": f"msg-{thread_id}-a1", "text": reply_text}),
                reply_text,
            ),
        )
    db.commit()


def ro_connect(path):
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True, timeout=5)
    db.execute("pragma query_only = on")
    return db


class PaletteSearchTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.db_path = self.root / "statev2.sqlite"
        self.writer = create_fixture_db(self.db_path)
        seed_thread(self.writer, 1, "t1", "Alpha", "First alpha prompt", "Alpha reply", settled=False, updated_at="2026-12-27T01:00:00Z")
        seed_thread(self.writer, 2, "t2", "Beta", "First beta prompt", "Beta reply", settled=False, updated_at="2026-12-27T01:01:00Z")
        seed_thread(self.writer, 3, "t3", "Gamma", "First gamma prompt", "Gamma reply", settled=True, updated_at="2026-12-27T01:02:00Z")

    def tearDown(self):
        self.writer.close()
        self.tmp.cleanup()

    def test_incremental_dirty_indexing_and_fallbacks(self):
        snap = palette_search.ReadOnlySnapshot(self.db_path, lambda: ro_connect(self.db_path))
        state = palette_search.SearchState()
        try:
            db, version = snap.current()
            db.execute("begin")
            self.assertEqual(state.sync(db, version[:2]), "full")
            db.rollback()
            self.assertEqual(set(state.base_rows.keys()), {"t1", "t2", "t3"})

            # Single-thread event updates only t1 without querying t2 or t3.
            self.writer.execute(
                "insert into orchestration_events values (4, 'thread', 't1', 'thread.message.created', '2026-12-27T02:00:00Z', '{}')"
            )
            self.writer.execute(
                "insert into orchestration_v2_projection_messages values ('msg-t1-u2', 't1', 'run-t1-1', 'user', '2026-12-27T02:00:00Z', '2026-12-27T02:00:00Z', ?, ?)",
                (json.dumps({"id": "msg-t1-u2", "text": "Second alpha prompt"}), "Second alpha prompt"),
            )
            self.writer.execute(
                "update orchestration_v2_projection_threads set updated_at = '2026-12-27T02:00:00Z' where thread_id = 't1'"
            )
            self.writer.commit()

            called = []
            real_recent = palette_search.recent_messages
            with mock.patch.object(
                palette_search,
                "recent_messages",
                side_effect=lambda conn, tid: (called.append(tid), real_recent(conn, tid))[1],
            ):
                db, version2 = snap.current()
                self.assertNotEqual(version, version2)
                db.execute("begin")
                self.assertEqual(state.sync(db, version2[:2]), "incremental")
                db.rollback()
            self.assertEqual(called, ["t1"])
            self.assertIn("Second alpha prompt", [m["text"] for m in state.base_rows["t1"]["messages"]])

            # Projection rewrite (no new sequence) falls back to full scan and catches settled message edit.
            self.writer.execute(
                "update orchestration_v2_projection_messages set updated_at = '2026-12-27T03:00:00Z', search_text = 'Rewritten gamma' where message_id = 'msg-t3-u1'"
            )
            self.writer.commit()
            db, version3 = snap.current()
            self.assertNotEqual(version2, version3)
            db.execute("begin")
            self.assertEqual(state.sync(db, version3[:2]), "full")
            db.rollback()
            self.assertIn("Rewritten gamma", [m["text"] for m in state.base_rows["t3"]["messages"]])

            # Unverified cross-thread event (aggregate_kind != 'thread') falls back to full scan.
            self.writer.execute(
                "insert into orchestration_events values (5, 'project', 'proj-1', 'project.updated', '2026-12-27T03:05:00Z', '{}')"
            )
            self.writer.commit()
            db, version4 = snap.current()
            db.execute("begin")
            self.assertEqual(state.sync(db, version4[:2]), "full")
            db.rollback()

            # Silent cross-thread deletion detected via visible count mismatch -> full-scan fallback.
            self.writer.execute(
                "insert into orchestration_events values (6, 'thread', 't1', 'thread.metadata-updated', '2026-12-27T03:10:00Z', '{}')"
            )
            self.writer.execute(
                "update orchestration_v2_projection_threads set deleted_at = '2026-12-27T03:10:00Z' where thread_id = 't2'"
            )
            self.writer.commit()
            db, version5 = snap.current()
            db.execute("begin")
            self.assertEqual(state.sync(db, version5[:2]), "full")
            db.rollback()
            self.assertEqual(set(state.base_rows.keys()), {"t1", "t3"})

            # Database file replacement (new inode) triggers reopen and full scan.
            replacement = self.root / "statev2.new.sqlite"
            new_writer = create_fixture_db(replacement)
            seed_thread(new_writer, 1, "t9", "Fresh", "Fresh prompt", "Fresh reply")
            new_writer.close()
            self.writer.close()
            for suffix in ("-wal", "-shm"):
                Path(f"{self.db_path}{suffix}").unlink(missing_ok=True)
            os.replace(replacement, self.db_path)
            self.writer = sqlite3.connect(self.db_path)

            db, version6 = snap.current()
            self.assertNotEqual(version5[:2], version6[:2])
            db.execute("begin")
            self.assertEqual(state.sync(db, version6[:2]), "full")
            db.rollback()
            self.assertEqual(set(state.base_rows.keys()), {"t9"})
        finally:
            snap.close()

    def test_summary_only_merge_and_skip_unchanged_writes(self):
        snap = palette_search.ReadOnlySnapshot(self.db_path, lambda: ro_connect(self.db_path))
        state = palette_search.SearchState()
        try:
            db, version = snap.current()
            db.execute("begin")
            state.sync(db, version[:2])
            db.rollback()
        finally:
            snap.close()

        writes = []

        def fake_write(path, value):
            writes.append(path.name)
            path.write_text(json.dumps(value))

        output = self.root / "thread-summaries.json"
        index = palette_search.SearchIndex(output, fake_write)
        summaries_v1 = {"threads": {"t1": {"title": "Gen Alpha", "description": "Desc 1"}}, "titleHistory": {}}
        rows_v1 = palette_search.merge_summaries(state.base_rows, summaries_v1)
        self.assertTrue(index.publish("env-1", rows_v1))
        self.assertEqual(writes, ["thread-search-base.json", "thread-search.json"])

        # Same rows -> skipped write.
        writes.clear()
        self.assertFalse(index.publish("env-1", rows_v1))
        self.assertEqual(writes, [])

        # Summary-only change needs no SQL and writes only delta.
        summaries_v2 = {"threads": {"t1": {"title": "Gen Alpha 2", "description": "Desc 2"}}, "titleHistory": {}}
        rows_v2 = palette_search.merge_summaries(state.base_rows, summaries_v2)
        self.assertTrue(index.publish("env-1", rows_v2))
        self.assertEqual(writes, ["thread-search.json"])
        self.assertEqual(rows_v2["t1"]["generated"], "Gen Alpha 2")

        # Missing delta after frontend deployment recreates both base and delta.
        writes.clear()
        index.delta.unlink()
        self.assertTrue(index.publish("env-1", rows_v2))
        self.assertEqual(writes, ["thread-search-base.json", "thread-search.json"])

    def test_recent_messages_preserves_older_prompt_past_many_noise_rows(self):
        # Insert 50 notification/thinking rows between two valid human prompts.
        for i in range(50):
            ts = f"2026-12-27T01:10:{i:02d}Z"
            self.writer.execute(
                "insert into orchestration_v2_projection_messages values (?, 't1', 'run-t1-1', 'user', ?, ?, ?, ?)",
                (f"notif-{i}", ts, ts, json.dumps({"id": f"notif-{i}", "text": "noise", "notification": True}), "noise"),
            )
        self.writer.execute(
            "insert into orchestration_v2_projection_messages values ('msg-t1-u2', 't1', 'run-t1-1', 'user', '2026-12-27T01:20:00Z', '2026-12-27T01:20:00Z', ?, ?)",
            (json.dumps({"id": "msg-t1-u2", "text": "Latest prompt"}), "Latest prompt"),
        )
        self.writer.commit()

        db = ro_connect(self.db_path)
        try:
            msgs = palette_search.recent_messages(db, "t1")
        finally:
            db.close()
        user_texts = [m["text"] for m in msgs if m["source"] == "user"]
        self.assertEqual(user_texts, ["Latest prompt", "First alpha prompt"])


class ThreadSummariesTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.userdata = self.root / "userdata"
        self.state_dir = self.root / "state"
        self.frontend = self.root / "frontend"
        self.userdata.mkdir()
        self.state_dir.mkdir()
        self.frontend.mkdir()
        (self.userdata / "environment-id").write_text("env-test\n")
        self.db_path = self.userdata / "statev2.sqlite"
        self.writer = create_fixture_db(self.db_path)
        seed_thread(self.writer, 1, "t1", "Alpha", "Prompt A", "Reply A")
        seed_thread(self.writer, 2, "t2", "Beta", "Prompt B", "Reply B")

        self.mod = load_script("thread_summaries_mod", SUMMARIES_DIR / "thread-summaries")
        self.mod.USERDATA = self.userdata
        self.mod.STATE = self.state_dir
        self.mod.CONFIG_FILE = self.root / "config.json"
        self.mod.OUTPUT = self.frontend / "thread-summaries.json"
        self.mod.VERSION_OUTPUT = self.mod.OUTPUT.with_name("thread-summaries.version")
        self.mod.SAVED = self.state_dir / "summaries.json"
        self.mod.SAVED_NATIVE_TITLES = self.state_dir / "native-titles.json"

    def tearDown(self):
        self.writer.close()
        self.tmp.cleanup()

    def test_snapshot_reuse_no_tx_during_provider_and_version_contract(self):
        watcher = self.mod.Watcher()
        snap = palette_search.ReadOnlySnapshot(self.db_path, self.mod.connect)
        tx_during_provider = []

        def fake_generate(config, prompt, topic, allow_new_topic):
            tx_during_provider.append(snap.db.in_transaction)
            return {
                "title": "Topic",
                "topic": "Topic",
                "focus": "",
                "description": "Short summary sentence.",
            }, 0.0

        try:
            db, version = snap.current()
            with mock.patch.object(self.mod, "generate", side_effect=fake_generate):
                more = watcher.step(self.mod.DEFAULTS, db=db, db_version=version)
            self.assertTrue(more)
            self.assertEqual(tx_during_provider, [False, False])
            self.assertFalse(db.in_transaction)

            # Verify JSON + version file content hash.
            out_bytes = self.mod.OUTPUT.read_bytes()
            expected_ver = hashlib.sha256(out_bytes).hexdigest()[:16] + "\n"
            self.assertEqual(self.mod.VERSION_OUTPUT.read_text(), expected_ver)

            # Repeat publish with no changes skips writes.
            with mock.patch.object(self.mod, "write_bytes", wraps=self.mod.write_bytes) as spy_write:
                watcher.publish()
                self.assertEqual(spy_write.call_count, 0)

            # Failed JSON write must NOT update version file.
            watcher.saved["t1"]["description"] = "Updated description."
            old_ver = self.mod.VERSION_OUTPUT.read_text()
            real_write_bytes = self.mod.write_bytes

            def fail_on_output(path, content):
                if path == self.mod.OUTPUT:
                    raise OSError("disk full")
                return real_write_bytes(path, content)

            with mock.patch.object(self.mod, "write_bytes", side_effect=fail_on_output):
                with self.assertRaises(OSError):
                    watcher.publish()
            self.assertEqual(self.mod.VERSION_OUTPUT.read_text(), old_ver)

            # Simulate frontend folder deployment: hard-link JSON, omit version file.
            watcher.saved["t1"]["description"] = "Short summary sentence."
            watcher.publish()
            new_frontend = self.root / "frontend-new"
            new_frontend.mkdir()
            os.link(self.mod.OUTPUT, new_frontend / "thread-summaries.json")
            old_inode = self.mod.OUTPUT.stat().st_ino
            self.frontend.rename(self.root / "frontend-old")
            new_frontend.rename(self.frontend)
            self.assertTrue(self.mod.OUTPUT.exists())
            self.assertFalse(self.mod.VERSION_OUTPUT.exists())

            with mock.patch.object(self.mod, "write_bytes", wraps=self.mod.write_bytes) as spy_write:
                watcher.publish()
                # JSON was hard-linked with matching stat+bytes, so only .version is written!
                written_names = [call.args[0].name for call in spy_write.call_args_list]
                self.assertEqual(written_names, ["thread-summaries.version"])
            self.assertEqual(self.mod.OUTPUT.stat().st_ino, old_inode)
            self.assertEqual(self.mod.VERSION_OUTPUT.read_text(), expected_ver)
        finally:
            snap.close()

    def test_watcher_incremental_pending(self):
        watcher = self.mod.Watcher()
        snap = palette_search.ReadOnlySnapshot(self.db_path, self.mod.connect)
        try:
            db, v1 = snap.current()
            db.execute("begin")
            jobs1 = watcher.pending(db, self.mod.DEFAULTS, db_identity=v1[:2], db_version=v1)
            db.rollback()
            self.assertEqual(len(jobs1), 2)

            # Same db_version hits cached path.
            db.execute("begin")
            self.assertEqual(watcher._sync_threads(db, self.mod.DEFAULTS, db_identity=v1[:2], db_version=v1), "cached")
            db.rollback()

            # Single-thread event updates only t1.
            self.writer.execute(
                "insert into orchestration_events values (3, 'thread', 't1', 'thread.message.created', '2026-12-27T02:00:00Z', '{}')"
            )
            self.writer.execute(
                "insert into orchestration_v2_projection_messages values ('msg-t1-u2', 't1', 'run-t1-1', 'user', '2026-12-27T02:00:00Z', '2026-12-27T02:00:00Z', ?, ?)",
                (json.dumps({"id": "msg-t1-u2", "text": "Prompt A2"}), "Prompt A2"),
            )
            self.writer.execute(
                "update orchestration_v2_projection_threads set updated_at = '2026-12-27T02:00:00Z' where thread_id = 't1'"
            )
            self.writer.commit()

            called = []
            real_state = self.mod.thread_state
            with mock.patch.object(
                self.mod,
                "thread_state",
                side_effect=lambda conn, tid, settled: (called.append(tid), real_state(conn, tid, settled))[1],
            ):
                db, v2 = snap.current()
                db.execute("begin")
                mode = watcher._sync_threads(db, self.mod.DEFAULTS, db_identity=v2[:2], db_version=v2)
                watcher.pending(db, self.mod.DEFAULTS, db_identity=v2[:2], db_version=v2)
                db.rollback()
            self.assertEqual(mode, "incremental")
            self.assertEqual(called, ["t1"])
        finally:
            snap.close()


class NowThreadsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.now_mod = load_script("t3_now_mod", NOW_PATH)
        self.now_mod.FILE = self.root / "now-threads.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_entry_cache_thread_safety_and_copy(self):
        self.now_mod.FILE.write_text(json.dumps({"entries": [{"threadId": "t1", "until": None, "reason": "r"}]}))
        first = self.now_mod.read_entries()
        first.append({"threadId": "mutated"})
        self.assertEqual(len(self.now_mod.read_entries()), 1)

        errors = []
        stop = threading.Event()

        def writer_loop():
            for i in range(40):
                tmp = self.now_mod.FILE.with_suffix(".tmp")
                tmp.write_text(json.dumps({"entries": [{"threadId": f"t-{i}"}]}))
                os.replace(tmp, self.now_mod.FILE)
            self.now_mod.FILE.unlink(missing_ok=True)
            stop.set()

        def reader_loop():
            while not stop.is_set():
                try:
                    entries = self.now_mod.read_entries()
                    assert isinstance(entries, list)
                except Exception as exc:  # pragma: no cover
                    errors.append(exc)

        with ThreadPoolExecutor(max_workers=12) as pool:
            readers = [pool.submit(reader_loop) for _ in range(10)]
            writer = pool.submit(writer_loop)
            writer.result()
            for r in readers:
                r.result()
        self.assertEqual(errors, [])
        self.assertEqual(self.now_mod.read_entries(), [])

    def test_desk_items_singleflight_and_freshness(self):
        self.now_mod.DESK_CACHE_TTL = 0.15
        self.now_mod.desk_cache = None
        calls = []
        lock = threading.Lock()

        def fake_desk_get(path):
            with lock:
                calls.append(path)
            time.sleep(0.05)
            if path == "/api/inbox":
                return {
                    "items": [
                        {
                            "id": "i1",
                            "title": "Urgent item",
                            "url": "/inbox#i1",
                            "done": False,
                            "urgency": "high",
                            "detail": "",
                        }
                    ]
                }
            return {"items": [], "groups": []}

        with mock.patch.object(self.now_mod, "desk_get", side_effect=fake_desk_get):
            with ThreadPoolExecutor(max_workers=8) as pool:
                results = list(pool.map(lambda _: self.now_mod.desk_items(), range(8)))
            # All 8 concurrent callers share 1 fetch of /api/tasks + /api/inbox.
            self.assertEqual(len(calls), 2)
            for res in results:
                self.assertEqual(len(res), 1)
                self.assertEqual(res[0]["id"], "i1")

            # Immediate follow-up hits cache.
            self.assertEqual(len(self.now_mod.desk_items()), 1)
            self.assertEqual(len(calls), 2)

            # After TTL expires, fresh fetch runs.
            time.sleep(0.18)
            self.assertEqual(len(self.now_mod.desk_items()), 1)
            self.assertEqual(len(calls), 4)

            # T3_NOW_DESK=0 bypasses cache immediately.
            with mock.patch.dict(os.environ, {"T3_NOW_DESK": "0"}):
                self.assertEqual(self.now_mod.desk_items(), [])


if __name__ == "__main__":
    unittest.main()
