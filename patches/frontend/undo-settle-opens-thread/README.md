# Undo Settle Opens Thread

**Ctrl+Z** (**Cmd+Z**) undoes settle, snooze, unpin, archive and draft discard, and reopens the thread or draft only if it was open when you acted. Officially the undo lasts 5 seconds, and undoing a settle never reopens the thread.

The sidebar notice stays for 10 seconds, but the actions remain undoable until T3 Code reloads, newest first. Actions of the same kind made while the notice is up are undone together.

An undo icon with a count stays at the bottom of the sidebar. Hovering it lists the last five undos, the next one highlighted. Click any of them to undo just that one; the others stay undoable.

A text field you edited since your last action keeps Ctrl+Z as its own text undo. Side chats are restored without taking the main chat. A discarded draft's uploaded attachments are no longer released after 5 seconds.

Run `./install.sh undo-settle-opens-thread` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** the official Undo lasts and reopens threads this way.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/undo-settle-opens-thread)
