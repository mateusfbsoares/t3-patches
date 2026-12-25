# Enter Finishes Dictation

While you dictate in the composer, Enter writes the transcript instead of sending it.

| While dictating | Before | With the patch |
| --- | --- | --- |
| Enter | Finishes and sends | Finishes and leaves the text in the composer. Press Enter again to send. |
| Ctrl+Enter (Cmd+Enter on Mac) | Finishes, then sends and opens the next thread, queues, or starts in the background, depending on the thread | Finishes and sends in the open thread |
| Ctrl+Shift+Enter (Cmd+Shift+Enter on Mac) | Sends the first queued message now, if there is one | Finishes and queues behind the running turn, or steers it if queueing is your default. With nothing running, it just sends. |
| Send button | Finishes and sends | Unchanged |

If you press Enter again before the transcript is ready, the message is sent once it is. Outside dictation, these shortcuts work as before.

- **0001** is [upstream PR 49331](https://github.com/pingdotgg/t3code/pull/49331) by [Hristijan Manasijev](https://github.com/KIKOmanasijev), with only its context rebased onto newer nightlies.
- **0002** adds the Ctrl+Enter behavior and needs 0001.
- **0003** adds the Ctrl+Shift+Enter behavior and needs 0002.

To queue with Ctrl+Shift+Enter while typing too, no patch is needed. In `~/.t3/userdata/keybindings.json`, replace the `composer.sendAlternate` rule and the `mod+shift+enter` rule of `thread.steerQueuedMessage` with these, in this order:

```json
{ "key": "mod+shift+enter", "command": "thread.steerQueuedMessage", "when": "!terminalFocus && (!composerFocus || composerEmpty || !turnRunning)" },
{ "key": "mod+shift+enter", "command": "composer.sendAlternate", "when": "composerFocus && turnRunning && !composerEmpty" }
```

While a turn runs, Ctrl+Shift+Enter then queues what you typed, Ctrl+Enter steers like Enter, and Shift+Enter still adds a new line. With an empty composer, Ctrl+Shift+Enter still sends the first queued message.

Run `./install.sh enter-finishes-dictation` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly does this, through that PR or any other change. Every rebuild for a new version compares the official dictation keys, settings and docs with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream PR](https://github.com/pingdotgg/t3code/pull/49331) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/enter-finishes-dictation)
