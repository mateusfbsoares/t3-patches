# Panel Focus Shortcuts

Direct shortcuts to jump between the main chat and the right panel (side chat), and to cycle through tabs in the right panel:

- **Ctrl+Shift+H** (Cmd+Shift+H on Mac): focus the main chat (`chat.focusMain`), disabled while the model picker is open (`!modelPickerOpen`).
- **Ctrl+Shift+L** (Cmd+Shift+L on Mac): focus the right panel / side chat (`rightPanel.focus`), disabled while the model picker is open (`!modelPickerOpen`). Opens the panel if it has tabs and is closed.
- **Ctrl+Tab** / **Ctrl+Shift+Tab** (desktop): while focus is in the right panel (a side chat, files, a diff and so on), switch to the tab to the right or left there (`rightPanel.nextTab` / `rightPanel.previousTab`), wrapping around at the ends. Anywhere else they keep their official job, **Thread: Next** / **Thread: Previous** (the thread below or above the current one in the sidebar list that is showing), but only while the thread list on the left shows. With it hidden, they do nothing there. Officially they switch threads even with the list hidden.

Ctrl+Shift+H and Ctrl+Shift+L work from both the main chat and an open side chat. A custom binding of **Thread: Next** or **Thread: Previous** replaces all of that command's default keys, Ctrl+Tab included, so leave those two at their defaults to keep thread switching on Ctrl+Tab. A Ctrl+Tab binding you add yourself can require the list with the `threadSidebarOpen` condition, as the defaults do. The official server sends the official Ctrl+Tab thread rules back with your saved keybindings, because the patched defaults differ from its own; the patch swaps those copies for its narrowed ones so they never outrank the right panel. Because the official server does not know these commands yet, changing them in **Settings → Keybindings** fails to save; edit the default bindings in [the patch](0001-focus-main-side-chat-and-cycle-panel-tabs.patch) and rebuild if you want different keys.

Run `./install.sh panel-focus-shortcuts` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly adds commands to focus the main chat, focus the right panel, and cycle right panel tabs. Every rebuild for a new version compares the official right panel shortcuts with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request (panel tab cycling)](https://github.com/pingdotgg/t3code/discussions/58861) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/panel-focus-shortcuts)
