# Scroll Keys

Scroll a chat from the keyboard instead of the touchpad or mouse wheel:

- **Ctrl+Shift+J** (Cmd+Shift+J on Mac): scroll down (`thread.scrollDown`).
- **Ctrl+Shift+K** (Cmd+Shift+K on Mac): scroll up (`thread.scrollUp`).

A press moves a fifth of the visible height. Holding the key keeps scrolling smoothly and speeds up, like holding Page Down, until you let go of the key, Ctrl or Shift.

The keys go to the chat that has focus: the side chat when focus is in it, otherwise the main thread. They do nothing in a terminal, and while the model picker is open they are left to [Model Picker Motions](../model-picker-motions).

They replace the official defaults on these keys, **Preview: Toggle** (Ctrl+Shift+J) and **Pull Request: Copy Number** (Ctrl+Shift+K). Give those other keys in **Settings → Keybindings** if you use them. Because the official server does not know the new commands, changing their keys in Settings fails to save; edit the defaults in [the patch](0001-ctrl-shift-j-k-scroll-the-focused-chat.patch) and rebuild instead. A custom binding of **Thread: Next** or **Thread: Previous** on Ctrl+Shift+J/K in `keybindings.json` wins over these keys, so remove it.

Run `./install.sh scroll-keys` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly adds commands that scroll the focused chat.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/scroll-keys)
