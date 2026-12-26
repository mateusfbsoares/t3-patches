# Side Chats from Side Chats

`/side` and `/btw` work inside a side chat. They start another side chat of the **same main thread**, as if you had typed the command there. Side chats still do not nest.

- The new side chat starts from the main thread's conversation, not from the side chat you typed in.
- It uses that side chat's model and permission mode, and opens as a new tab in the same panel.
- **Ask in side chat** on selected text inside a side chat now works the same way.
- Subagent threads still cannot start side chats.

Requires [Side Chats in Pop-outs](../side-chat-popouts). Run `./install.sh side-chat-popouts side-chats-from-side-chats` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly starts side chats from side chats. Every rebuild for a new version compares the official refusal with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/side-chats-from-side-chats)
