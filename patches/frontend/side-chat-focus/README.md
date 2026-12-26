# Side Chat Focus

While a side chat is open next to the main thread, a thin accent line marks the chat that keyboard shortcuts go to. It sits under the main thread's header or at the top of the side chat, and moves when focus does. Officially nothing shows this.

- It matters most with [Side Chat Settle](../side-chat-settle), where the settle key acts on the marked chat.
- Focus anywhere outside the side chat, such as the thread list, counts as the main thread, because that is where the keys go.
- Clicking another thread does not move the line on the way out. If the click opens nothing, the line moves to the main thread half a second later, or at the next key press.
- An open subagent tab gets the same line. With neither open, there is no line.

Run `./install.sh side-chat-focus` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly shows which chat has focus. Every rebuild for a new version compares the official rule for which chat owns a key with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-focus)
