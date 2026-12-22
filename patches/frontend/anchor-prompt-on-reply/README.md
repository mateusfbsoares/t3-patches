# Anchor Prompt on Reply

Keeps your latest prompt anchored near the top of the viewport with the assistant's reply streaming below it, instead of chasing the growing tail to the bottom:

- **Works on every turn**, not only the first message in a thread (`resolveChatListAnchoredEndSpace` now matches any user message in the timeline).
- **Stays anchored through tool calls and reasoning** instead of releasing the anchor and jumping to the end as soon as tool or reasoning rows appear.
- **Stays put when the reply finishes** so long responses start at the top rather than scrolling to the bottom.
- **Stays put when tool calls fold away.** That can bring the end into view by itself, which used to turn following back on.
- **Jump to latest** appears as soon as the reply overflows below the viewport, and manual scrolling always takes over immediately.
- **Last turn button:** the up arrow above the minimap pins your latest prompt to the top again, as if you had just sent it. If a prompt is already at the top, it goes to the one before it, so repeated clicks step back through the thread. It replaces *Previous turn*; the `thread.previousTurn` shortcut is unchanged.
- **Exact position after a reload or restart:** a thread reopens where you left it, folds included, loading older turns if needed. If you were at the end, it stays at the end. Positions of the last 100 threads are kept in the app's local storage (row ids and offsets, no message text). If the row can't be loaded within 3 seconds, the thread opens at your last prompt.

**Settings → Opening threads → Open threads at your last message** still decides where a thread opens when there is no saved position, or when a new prompt arrived while you were away.

Run `./install.sh anchor-prompt-on-reply` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly adds a setting or default behavior to keep the latest prompt anchored near the top while a response streams and finishes. Every rebuild for a new version compares the official scroll-anchoring code with the sections listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/12042) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/anchor-prompt-on-reply)
