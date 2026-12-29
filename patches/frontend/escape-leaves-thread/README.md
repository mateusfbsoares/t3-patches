# Escape Leaves Thread

Press **Esc** in a thread, working or not, and T3 Code opens a new thread with **No project**, the same as **Chat: New Without Project** (Ctrl+N). No thread stays selected in the sidebar, so the thread list stays clean.

Esc never stops a working thread anymore, here or in side chats and pop-outs. Use the Stop button, or bind **Thread: Stop** to another key in **Settings → Keybindings**.

Esc does not leave:

- With text in the composer, while dictating, in a side chat, a thread pop-out or a new thread that has not been sent yet.
- When menus, dialogs, the usage limits panel, thread find, text selection, sidebar multi-selection or read aloud take Esc first.

It takes the Esc binding of **Thread: Stop** and its conditions, such as an empty composer.

Run `./install.sh escape-leaves-thread` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly gives Esc this job. Every rebuild for a new version compares the official Escape handling and default binding with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/escape-leaves-thread)
