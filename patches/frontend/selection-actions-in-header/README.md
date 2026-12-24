# Selection Actions in Header

Selecting text in a reply no longer opens a toolbar over it. **Cite**, **Ask in side chat** and **Read from here** appear beside the thread title instead, only while something is selected, so they stay reachable with the mouse alone.

- When the chat is narrow, the buttons show only their icons. Side chats and subagents always do, in their own header.
- Keyboard shortcuts for these actions work as before.
- Scrolling hides the buttons for a moment, and they stay hidden while the selection is off screen.
- Where a chat has no header, the toolbar still opens by the selection. The ones in file previews and HTML previews are unchanged.

Run `./install.sh selection-actions-in-header` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly can keep the toolbar away from the selection. Every rebuild for a new version compares the official toolbar with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/48322) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/selection-actions-in-header)
