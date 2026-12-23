# Side Chat Return

Leave a thread while using its side chat, come back, and the side chat still has focus. T3 Code does this officially since nightly 0.1.18-nightly.20261223.6670 when you were typing in the side chat. This patch adds what the official version leaves out:

- It survives reloads and restarts, such as an update.
- Reading or clicking anywhere in the side chat counts. You return to its message input, with the cursor at the end of your draft, as the main chat already does.
- A subagent tab gets focus back too. It has no message input, so its pane takes it.
- It also works in a thread's pop-out window, with [Side Chats in Pop-outs](../side-chat-popouts).
- If the side chat was closed meanwhile, or another tab is in front, the main chat gets focus.
- Other panel tabs, such as files, diffs and the browser, still return to the main chat, as in the official app. Terminals already return to themselves there.

Run `./install.sh side-chat-return` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly also remembers it after a restart, or when that is not worth a patch any more. Every rebuild for a new version compares the official code that restores focus with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Upstream report](https://github.com/pingdotgg/t3code/issues/63465) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-return)
