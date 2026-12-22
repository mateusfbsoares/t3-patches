# Exact Scroll Position

Threads reopen exactly where you left them:

- **After a reload or restart**, not only when switching threads. Expanded sections come back too, and older turns load if your place was further back. If you were at the end, you stay at the end.
- **After opening a quote.** Coming back to a thread you opened through a quote used to replay it, racing through the whole thread to reach the quote again. Now it stays where you left it. Clicking the quote again still goes there.

Positions of the last 100 threads are kept in the app's local storage (row ids and offsets, no message text). If your place can't be loaded within 3 seconds, the thread opens at your last prompt. **Settings → Opening threads → Open threads at your last message** still decides where a thread opens when it has no saved position, or when a new prompt arrived while you were away.

Run `./install.sh exact-scroll-position` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly keeps scroll positions across restarts and stops replaying quotes on return. Every rebuild for a new version compares the official code with the sections listed in [upstream.json](upstream.json), and notifies when they change.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/exact-scroll-position)
