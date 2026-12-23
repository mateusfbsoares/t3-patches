# Escape Leaves Thread

Press **Esc** in a thread, working or not, and T3 Code opens a new thread with **No project**, the same as **Chat: New Without Project** (Ctrl+N). Then it settles the thread you left, with the usual Undo notice. No thread stays selected in the sidebar, so the thread list stays clean.

Esc never stops a working thread anymore, here or in side chats and pop-outs. Use the Stop button, or bind **Thread: Stop** to another key in **Settings → Keybindings**. T3 Code refuses to settle a thread that is still running, so a working thread you leave with Esc stays active and keeps going. If settling fails for another reason, such as a pending approval or a queued message, a notice says why and the thread stays active.

Esc does not leave:

- With text in the composer, while dictating, in a side chat, a thread pop-out or a new thread that has not been sent yet.
- When menus, dialogs, thread find, text selection, sidebar multi-selection or read aloud take Esc first.

It takes the Esc binding of **Thread: Stop** and its conditions, such as an empty composer.

Run `./install.sh escape-leaves-thread` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly gives Esc this job. Every rebuild for a new version compares the official Escape handling and default binding with the ones listed in [upstream.json](upstream.json), and notifies when they change.
