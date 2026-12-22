# Restore Thread Windows

Threads you had open in their own windows open again with the app. Officially they are gone after every restart, and you have to pop each one out again.

- It works after quitting, an app update, a reload or a crash.
- Each window comes back at the size it had. It does not come back at the same place on the screen: Wayland does not let apps choose that.
- A window you closed yourself, or a thread you brought back to the main window, stays closed. The exception is closing it less than a second before the app: the two look the same, so it opens again.
- A thread that was archived or deleted meanwhile is skipped. One on another machine opens once that machine connects.
- It needs **Settings → Labs → Thread pop-out windows**, the official setting for these windows.

The list is kept in the app's local storage (thread ids and window sizes only).

Run `./install.sh restore-thread-windows` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly reopens these windows after a restart. Every rebuild for a new version compares the official code that manages them with the sections listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/53433) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/restore-thread-windows)
