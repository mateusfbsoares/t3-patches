# Side Chats in Pop-outs

Side chats work in a thread's pop-out window as they do in the main window. Officially a pop-out leaves **Side chat** out of the panel, `/side` answers "Return to the main window to start a side chat", and side chats you already had open stay hidden until the thread goes back.

- `/side`, the **Side chat** launcher and opening a side chat from the thread details all open it as a tab in the pop-out's right panel.
- Subagent and linked-thread tabs show there too. The tabs follow the thread back to the main window.
- Opening a side chat from the main window, for example from the sidebar, adds its tab to the pop-out and brings that window forward.
- Find (Ctrl+F) inside such a side chat searches in the pop-out.
- Quotes that point into a side chat of a popped-out thread still open in the main window, as officially.

Run `./install.sh side-chat-popouts` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly offers side chats in pop-outs. Every rebuild for a new version compares the official code that hides them with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/55676) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-popouts)
