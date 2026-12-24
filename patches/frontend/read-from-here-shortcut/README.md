# Read From Here Shortcut

Press **Ctrl+Shift+R** to read a reply aloud from the start of the selected text, like clicking **Read from here**. With nothing selected, it starts at the word closest to the mouse.

- The starting word is tinted as soon as you press it, while the speech is still being prepared.
- Press it again while reading to start over from the new place.
- **Esc** stops reading. A second **Esc** does what it did before, such as stopping the agent.
- **F5** now reloads the app, and **Ctrl+Shift+R** no longer does.
- With both a main chat and a side chat open, it reads the one with the selection, or else the one under the mouse.
- To change the shortcut, look for **Read from here** in **Settings → Keybindings**.

While focus is inside the built-in browser or an HTML preview, T3 Code does not receive the keys, so Ctrl+Shift+R can still reload the app there. It does nothing in the terminal.

Run `./install.sh read-from-here-shortcut` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly has a shortcut that reads from the selection. Every rebuild for a new version compares the official read-aloud shortcuts with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/63529) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/read-from-here-shortcut)
