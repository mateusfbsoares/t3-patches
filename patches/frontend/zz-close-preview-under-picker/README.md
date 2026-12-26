# No Preview Under Pickers

In a sidebar popup, opening a row's **Change snooze** or model picker now closes the large thread preview. Before, both opened to the right of the row and overlapped.

The preview comes back when you hover another row.

Requires [Sidebar Tabs](../sidebar-tabs), [Thread Snooze Hover](../thread-snooze-hover) and [Sidebar Thread Hover Preview](../z-sidebar-thread-hover-preview). Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once).

**Retire when** those patches are gone.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zz-close-preview-under-picker)
