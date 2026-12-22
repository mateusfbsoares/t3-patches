# Enter Finishes Dictation

While you dictate in the composer, Enter writes the transcript instead of sending it.

| While dictating | Before | With the patch |
| --- | --- | --- |
| Enter | Finishes and sends | Finishes and leaves the text in the composer. Press Enter again to send. |
| Ctrl+Enter (Cmd+Enter on Mac) | Finishes, then sends and opens the next thread, queues, or starts in the background, depending on the thread | Finishes and sends in the open thread |
| Send button | Finishes and sends | Unchanged |

If you press Enter again before the transcript is ready, the message is sent once it is. Outside dictation, both shortcuts work as before.

- **0001** is [upstream PR 49331](https://github.com/pingdotgg/t3code/pull/49331) by [Hristijan Manasijev](https://github.com/KIKOmanasijev), unmodified.
- **0002** adds the Ctrl+Enter behavior and needs 0001.

Run `./install.sh enter-finishes-dictation` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly does this, through that PR or any other change. Every rebuild for a new version compares the official dictation keys, settings and docs with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream PR](https://github.com/pingdotgg/t3code/pull/49331) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/enter-finishes-dictation)
