# Nested Subgroups

Subgroups inside subgroups, at any depth.

```text
▾ T3                      4
  ▾ Patches               3
    ▾ Sidebar             2
      ▾ Subgroups         1
          Nesting patch
        Preview patch
      Notes patch
    Loose thread
```

- **Make one:** right-click a subgroup heading (or open its ⋯ menu) → **New subgroup…**. A thread's **Subgroup → New subgroup…** makes it inside the subgroup the selected threads share.
- **Move:** a heading's **Move to** lists every group and subgroup, as **Group / Sidebar / Subgroups**. A thread's **Subgroup** menu and **Move to group…** list every level too.
- **Drag threads** onto or between the rows of any level. Nudging one past a subgroup's edge takes it out one level.
- **Drag subgroup headings** between two rows of a subgroup to put them inside it. Drag one above its parent's heading to take it out. Moving past a sibling only reorders. The dragged heading shows the depth it will land at.
- **Rename, remove, collapse and move** carry everything inside. Removing a subgroup lifts its threads and subgroups one level. A closed subgroup hides all its levels and shows their most urgent status.
- **Make it its own group** and **Move into group** keep the levels.

As before, only this app sees subgroups. Ones saved before stay as they were.

Requires [Thread Subgroups](../workspace-thread-subgroups), [Manual Subgroup Order](../zzzzzz-manual-subgroup-order) and [Thread Path](../workspace-z-thread-path). Made on top of the whole patch set, so it applies last. Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly nests thread groups at any depth.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzzzzzzzzz-nested-subgroups)
