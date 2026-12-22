# Shift Tap Select

Tap `Shift` alone to select text in a thread, and press `Escape` to unselect it:

- **Tap `Shift` while the pointer is over the thread:** selects the line, paragraph, heading, table row, code line, or bullet point closest to the mouse pointer (replacing any current selection, and bringing up the selection toolbar so you can cite, copy, or ask in a side chat).
- **Press `Escape` while something in the thread is selected:** unselects it (without triggering other Escape actions).

Highlighting with [Shift Hover Select](../shift-hover-select) or moving the pointer while holding `Shift` is not a tap, however short. Chords (`Shift+A`, `Shift+Click`, `Shift+Tab`, etc.), held `Shift`, and text selections inside inputs or textareas are left alone.

Run `./install.sh shift-tap-select` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/63518) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/shift-tap-select)
