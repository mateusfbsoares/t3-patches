# Side Chat Shortcut

Select text in a reply and press **Ctrl+Alt+C** (Cmd+Option+C on Mac). A side chat opens with the selection cited in its composer, like clicking **Ask in side chat**. Nothing is sent until you send it.

**Ctrl+Shift+S** (Cmd+Shift+S) works too if you have moved **Thread: Settle** to another key. Until then it keeps settling the thread.

With nothing selected, or where the button is not offered (inside a side chat, for example), the key does nothing. The key does not act on text selected in an HTML preview: use the button there.

The command is `chat.askInSideChat`, listed as **Chat: Ask in Side Chat** in **Settings → Keybindings**. The official server does not know it yet, so changing or unassigning it there fails to save. To use another key, edit the `chat.askInSideChat` lines in [the patch](0001-ask-in-side-chat-shortcut.patch) and rebuild. The label appears in English in every language.

Run `./install.sh side-chat-shortcut` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly has a command for this. Every rebuild for a new version compares the official selection toolbar and key commands with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/40860) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-shortcut)
