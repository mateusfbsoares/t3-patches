# Undo Settle Opens Thread

Undoing a settle, with **Ctrl+Z** (**Cmd+Z**) or the sidebar notice's **Undo**, un-settles the thread and opens it in the main chat. Officially it only un-settles it.

The undo window is 15 seconds instead of 5: both the shortcut and the sidebar notice stay that long. The notice is shared, so this also covers undoing a snooze, unpin, archive or draft discard.

After settling several threads in a row, one Undo restores them all and opens the last one settled. Side chats are restored without taking the main chat.

Run `./install.sh undo-settle-opens-thread` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** the official Undo opens the thread it restores.
