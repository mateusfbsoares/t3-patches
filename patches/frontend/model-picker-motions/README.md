# Model Picker Motions

With the model picker open, **Ctrl+Shift+J** moves down the shown model list (Favorites, or the provider you picked) and **Ctrl+Shift+K** moves up, like the arrow keys, while you keep typing in the search box. **Enter** picks the highlighted model. The keys go by position, so they work on any keyboard layout.

If **Thread: Next** and **Thread: Previous** also use Ctrl+Shift+J/K, give them the condition `!modelPickerOpen` in **Settings → Keybindings**, or the thread switches before the picker sees the key.

The keys are fixed in [the patch](0001-ctrl-shift-j-k-move-through-models.patch). To change provider from the keyboard, use the official **Model Picker: Previous/Next Provider** commands (Ctrl+Shift+Up/Down by default).

Run `./install.sh model-picker-motions` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly lets keys move through the model list.
