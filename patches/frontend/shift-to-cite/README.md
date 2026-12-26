# Shift to Cite

Releasing `Shift` after selecting assistant reply text immediately starts citing it, without clicking **Cite**:

- **Shift hold** ([Shift Hover Select](../shift-hover-select)): hold `Shift`, move the mouse across text, and let go of `Shift` to open the citation comment right away.
- **Shift tap** ([Shift Tap Select](../shift-tap-select)): tap `Shift` over a reply to select the closest block and open its citation comment right away.
- **Add `Ctrl` to cite in a side chat instead:** hold or tap `Ctrl` together with `Shift` (before, during, or within one second after letting go of `Shift` while the comment box is still empty) to open a side chat citing that passage instead of citing in the main thread. The cited passage briefly highlights in the main thread to confirm what was selected.

`Ctrl+Shift+<key>` shortcuts and `Ctrl+<key>` chords in the comment box (such as `Ctrl+V` or `Ctrl+Enter`) continue to work normally. Non-citable selections (such as user messages or overly long selections) stay highlighted as before.

Requires [Shift Hover Select](../shift-hover-select) and/or [Shift Tap Select](../shift-tap-select).

Run `./install.sh shift-hover-select shift-tap-select shift-to-cite` (or `./install.sh` for all patches) from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/shift-to-cite)
