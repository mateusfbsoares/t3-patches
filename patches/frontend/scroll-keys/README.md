# Scroll Keys

Scroll a chat from the keyboard instead of the touchpad or mouse wheel:

- **Alt+Shift+J** (Option+Shift+J on Mac): scroll down (`thread.scrollDown`).
- **Alt+Shift+K** (Option+Shift+K on Mac): scroll up (`thread.scrollUp`).

A press moves a fifth of the visible height. Holding the key keeps scrolling smoothly and speeds up, like holding Page Down, until you let go of the key, Alt or Shift.

The keys go to the chat that has focus: the side chat when focus is in it, otherwise the main thread. They do nothing in a terminal.

Alt+Shift+J/K have no official default, so Ctrl+Shift+J/K keep theirs (**Preview: Toggle** and **Pull Request: Copy Number**) and stay free for [Model Picker Motions](../model-picker-motions). Because the official server does not know the new commands, changing their keys in Settings fails to save; edit the defaults in [the patch](0001-alt-shift-j-k-scroll-the-focused-chat.patch) and rebuild instead.

Run `./install.sh scroll-keys` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly adds commands that scroll the focused chat.
