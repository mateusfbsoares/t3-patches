# Group Hover Preview

Hover a thread group or subgroup heading in the sidebar to see its threads in a popup beside it, like the one a sidebar tab shows.

- Running threads are listed too, so a group that is all working still shows what is in it. In the Snoozed and Settled tabs, the popup lists what that tab has for the group.
- Click a thread to open it. Hover one for its full preview.
- The finished check keeps its own popover, and the group popup steps aside for it.

Requires [Sidebar Tabs](../sidebar-tabs), [Thread Subgroups](../workspace-thread-subgroups), [Finished Threads Hover](../workspace-unread-done-ack), [Sidebar Thread Hover Preview](../z-sidebar-thread-hover-preview) and [No Preview Under Pickers](../zz-close-preview-under-picker). Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly previews a group's threads on hover.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zz-group-hover-preview)
