# Sidebar Thread Model Picker

Left-click any thread's model label in the sidebar or in a [Sidebar Tabs](../sidebar-tabs) hover preview to open the full composer model and effort picker without opening the thread, with the same keyboard navigation ([Model Picker Motions](../model-picker-motions): `Ctrl+Shift+H/J/K/L`, `Enter`, `Escape`).

Also adds the provider lock icon directly to the left of each thread's model label (sharing the same lock state as [Response Usage](../response-usage)), so you can see at a glance whether a thread is locked and click to lock or unlock it without opening the thread.

Requires [Visible Thread Model](../visible-thread-model), [Response Usage](../response-usage), [Sidebar Tabs](../sidebar-tabs), and [Thread Notes Count](../visible-thread-notes).

Run `./install.sh` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** upstream lets you change and lock a thread's model directly from sidebar thread rows and tab previews.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-thread-model-picker)
