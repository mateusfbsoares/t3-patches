# Anchor Prompt on Reply

Keeps your latest prompt anchored near the top of the viewport with the assistant's reply streaming below it, instead of chasing the growing tail to the bottom:

- **Works on every turn**, not only the first message in a thread (`resolveChatListAnchoredEndSpace` now matches any user message in the timeline).
- **Stays anchored through tool calls and reasoning** instead of releasing the anchor and jumping to the end as soon as tool or reasoning rows appear.
- **Stays put when the reply finishes** so long responses start at the top rather than scrolling to the bottom.
- **Stays put when tool calls fold away.** That can bring the end into view by itself, which used to turn following back on.
- **Jump to latest** appears as soon as the reply overflows below the viewport, and manual scrolling always takes over immediately.

Pair with **Settings → Opening threads → Open threads at your last message**. The anchor does not survive a window reload (each frontend rebuild causes one) or a thread switch, and without that setting the thread can then open at the bottom.

Run `./install.sh anchor-prompt-on-reply` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly adds a setting or default behavior to keep the latest prompt anchored near the top while a response streams and finishes. Every rebuild for a new version compares the official scroll-anchoring code with the sections listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/12042) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/anchor-prompt-on-reply)
