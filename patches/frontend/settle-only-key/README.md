# Settle Only Key

The **Thread: Settle** key only settles. Officially, pressing it on a settled thread un-settles it.

On a thread that is already settled, it opens an active thread instead, the topmost in the sidebar first. If no thread is active, it opens a new thread with **No project**. Snoozed threads do not count as active.

To un-settle, use **Un-settle** above the composer, the thread's menu or Undo.

Run `./install.sh settle-only-key` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** the official key no longer un-settles. Every rebuild for a new version compares the official settle command with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/settle-only-key)
