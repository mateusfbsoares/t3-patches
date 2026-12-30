# Groups in All Tabs

Settled and Archived group threads the way Inbox does.

```text
Archived                      Settled
▾ Work              2         ▾ Work              2
    Grouped thread                Settled thread
  ▾ Docs            1           ▾ Docs            1
      Nested thread                 Nested thread
  Loose thread                  Loose thread
```

- **Settled** lists subgroups, at any depth, instead of one flat list per group.
- **Archived** lists groups and subgroups. A group sits where its newest archived thread is. Click a heading to open or close it; hold Ctrl over it to preview its threads. Groups start closed, as in Snoozed and Settled, and close again when you open a thread outside them.
- **Locate** opens the archived group and subgroups that hold the open thread.

Working and Snoozed already listed groups and subgroups. Two things stay in Inbox only: dragging threads between groups, and empty subgroups. Archived headings have no actions menu.

Requires [Sidebar Tabs](../sidebar-tabs), [Thread Subgroups](../workspace-thread-subgroups) and [Nested Subgroups](../zzzzzzzzzzz-nested-subgroups). Made on top of the whole patch set, so it applies last. Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly groups threads in every sidebar tab.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzzzzzzzzzz-groups-in-all-tabs)
