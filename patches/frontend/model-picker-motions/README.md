# Model Picker Motions

With the model picker open, **Ctrl+J** moves down the model list and **Ctrl+K** moves up, like the arrow keys, while you keep typing in the search box. **Enter** picks the highlighted model. The keys go by position, so they work on any keyboard layout.

Changing provider needs no patch: the official **Model Picker: Previous Provider** and **Next Provider** commands can take any key in **Settings → Keybindings**. To match, give them Ctrl+Shift+K and Ctrl+Shift+J with the condition `modelPickerOpen`. Your Ctrl+Shift+J/K thread shortcuts keep working whenever the picker is closed.

The keys are fixed in [the patch](0001-ctrl-j-k-move-through-models.patch). They take priority over Ctrl+K (command palette) only while the picker is open.

Run `./install.sh model-picker-motions` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly lets keys move through the model list.
