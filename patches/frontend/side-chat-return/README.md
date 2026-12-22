# Side Chat Return

Leave a thread while typing in its side chat, come back, and the side chat still has focus. Officially focus moves to the main chat, so the next message can go to the wrong one.

- It works whether you switch threads with the mouse or the keyboard, and as many times as you like.
- Reading or clicking anywhere in the side chat counts. You return to its message input, with the cursor at the end of your draft, as the main chat already does.
- A subagent tab gets focus back too. It has no message input, so its pane takes it.
- If the side chat was closed meanwhile, or another tab is in front, the main chat gets focus.
- Other panel tabs, such as files, diffs and the browser, still return to the main chat, as in the official app. Terminals already return to themselves there.
- It lasts until the app reloads or restarts.

Run `./install.sh side-chat-return` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly returns focus to the side chat. Every rebuild for a new version compares the official code that restores focus with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Upstream report](https://github.com/pingdotgg/t3code/issues/63465) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-return)
