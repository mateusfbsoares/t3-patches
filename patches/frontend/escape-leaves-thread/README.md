# Escape Leaves Thread

Press **Esc** in a thread that is not working, and T3 Code opens a new thread with **No project**, the same as **Chat: New Without Project** (Ctrl+N). No thread stays selected in the sidebar, so the thread list stays clean.

Esc still does what it did before whenever something else wants it:

- In a working thread it stops the agent, as before.
- With text in the composer, while dictating, in a side chat, a thread pop-out or a new thread that has not been sent yet, it does nothing new.
- Menus, dialogs, thread find, text selection, sidebar multi-selection and read aloud still take Esc first.

It follows your **Thread: Stop** key and its conditions in **Settings → Keybindings**. Moving Stop to another key moves this too.

Run `./install.sh escape-leaves-thread` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly gives Esc this job. Every rebuild for a new version compares the official Escape handling and default binding with the ones listed in [upstream.json](upstream.json), and notifies when they change.
