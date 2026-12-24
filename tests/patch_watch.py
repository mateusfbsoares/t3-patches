#!/usr/bin/env python3
"""Runs patch-watch against a fake journal and fake commands. Touches nothing outside a temp folder."""
import json
import os
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    calls = tmp / "calls"

    def fake(name, body):
        path = tmp / name
        path.write_text(f"#!/bin/sh\n{body}\n")
        path.chmod(0o755)
        return str(path)

    def journal(message, cursor):
        entry = {"__CURSOR": cursor, "__REALTIME_TIMESTAMP": str(int(time.time() * 1e6) + 10**9),
                 "_SYSTEMD_USER_UNIT": "t3code-media-pause.service", "PRIORITY": "6", "MESSAGE": message}
        (tmp / "journal").write_text(json.dumps(entry) + "\n")

    def agent(verdict):
        fake("agent", f"""cat >/dev/null; echo agent >>{calls}; echo '{{"verdict": "{verdict}", "summary": "s"}}'""")

    env = {**os.environ, "PATCH_WATCH_STATE": str(tmp / "state"),
           "JOURNALCTL": fake("journalctl", f"cat {tmp}/journal"),
           "SYSTEMCTL": fake("systemctl", "true"),
           "NOTIFY_SEND": fake("notify", f'echo "notify $2" >>{calls}'),
           "ASK_MATEUS": fake("ask", f'[ "$1" = ask ] && echo "ask $3" >>{calls}; true'),
           "PATCH_WATCH_AGENT": str(tmp / "agent")}

    def watch():
        calls.write_text("")
        subprocess.run([ROOT / "services/patch-watch/patch-watch"], env=env, check=True)
        return calls.read_text()

    # The watcher skips its AI step while this checkout has fresh uncommitted edits.
    dirty = subprocess.run(["git", "-C", ROOT, "status", "--porcelain", "--", "patches", "services", "bin"],
                           capture_output=True, text=True).stdout.replace("?? services/thread-summaries/__pycache__/\n", "")
    assert not dirty, f"commit first: {dirty}"
    journal("resumed spotify", "a")
    agent("fixed")
    assert watch() == "", "a normal line is ignored"
    journal("session bus unavailable: org.freedesktop.DBus.Error.Disconnected", "b")
    out = watch()
    assert "Investigating" in out and "agent" in out and "problem fixed" in out, out
    journal("session bus unavailable: org.freedesktop.DBus.Error.Disconnected", "c")
    assert "problem fixed" in watch(), "coming back is investigated again"
    journal("session bus unavailable: org.freedesktop.DBus.Error.Disconnected", "d")
    out = watch()
    assert "keeps coming back" in out and "agent" not in out, out
    agent("harmless")
    journal("could not frobnicate", "e")
    assert "Nothing broken" in watch()
    assert watch() == "", "a judged problem stays quiet"
    agent("needs_mateus")
    journal("Traceback (most recent call last):", "f")
    assert "needs your decision" in watch()
print("patch-watch: ok")
