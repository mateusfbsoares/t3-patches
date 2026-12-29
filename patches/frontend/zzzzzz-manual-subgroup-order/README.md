# Manual Subgroup Order

Drag a subgroup heading and it stays where you drop it, also when it has no threads.

A subgroup used to sit wherever its first thread did, so an empty one snapped back to the end of its group, and a new thread could move the others. The dragged order is now saved in this app's local storage, with the rest of the subgroup arrangement. Empty subgroups sit between other subgroups or at the end of the group.

Thread groups are still dragged as before: their order is kept by the server, through their threads.

Requires [Thread Subgroups](../workspace-thread-subgroups). Applies on top of the complete frontend patch stack.

Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly nests thread groups.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzzzz-manual-subgroup-order)
