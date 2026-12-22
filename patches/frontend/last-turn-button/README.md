# Last Turn Button

The up arrow above the minimap pins your latest prompt to the top, as if you had just sent it. If a prompt is already at the top, it goes to the one before it, so repeated clicks step back through the thread.

It replaces the *Previous turn* button. The `thread.previousTurn` shortcut is unchanged.

**Requires [Anchor Prompt on Reply](../anchor-prompt-on-reply)**, which does the pinning.

Run `./install.sh anchor-prompt-on-reply last-turn-button` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly has a button that returns to the latest prompt. Every rebuild for a new version compares the official code with the sections listed in [upstream.json](upstream.json), and notifies when they change.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/last-turn-button) (on top of the Anchor Prompt on Reply branch)
