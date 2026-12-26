# Model Picker Motions

With the model picker open, **Ctrl+Shift+J** and **Ctrl+Shift+K** move down and up the shown model list (Favorites, or the provider you picked) while you keep typing in the search box, or step through the docked effort column and option menus when focus is there. **Ctrl+Shift+L** moves focus right into the docked effort column (selecting the highlighted model first when it differs from the active one), and **Ctrl+Shift+H** returns left to the model list (or closes an open option submenu first). In the docked composer picker, **Enter** on a model selects it without closing the popup, while **Enter** on an effort level selects it and closes the picker. The keys go by position, so they work on any keyboard layout.

If **Thread: Next**, **Thread: Previous**, or panel focus shortcuts also use Ctrl+Shift+H/J/K/L, give them the condition `!modelPickerOpen` in **Settings → Keybindings**, or they handle the key before the picker sees it.

The keys are fixed in [0001](0001-ctrl-shift-j-k-move-through-models.patch) and [0002](0002-ctrl-shift-h-l-effort-column-and-enter-to-close.patch). To change provider from the keyboard, use the official **Model Picker: Previous/Next Provider** commands (Ctrl+Shift+Up/Down by default).

Run `./install.sh model-picker-motions` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly lets keys move through the model list and effort column and close the picker on Enter in the effort column.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/model-picker-motions)
