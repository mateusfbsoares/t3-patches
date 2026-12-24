# Thread Subgroups

Split a sidebar thread group into collapsible subgroups, one level deep.

```text
▾ T3                4
  ▾ Rules           1
      Global rules
    Loose thread
  ▾ Patches         2
      Notes patch
      Sidebar patch
```

- **Make one:** right-click a grouped thread (or a selection from one group) → **Subgroup → New subgroup…**. The same menu moves it to another subgroup or takes it out.
- **Join one:** **Move to group…** also lists subgroups, as **Group / Subgroup**.
- **Nest a whole group:** on its heading, **Move into group** makes it a subgroup of the group you pick. Any subgroups it had merge into that one.
- **On a subgroup heading** (right-click or ⋯): rename it, **Make it its own group**, or remove it, which leaves its threads in the parent group.
- Click the heading to collapse it. A collapsed subgroup still shows its most urgent status.

**Only this app sees subgroups.** Each thread keeps its real group, so mobile, other devices and agents list one flat group. The arrangement is saved in this app's local storage, under `t3code:sidebar:subgroups`.

Threads cannot be dragged into a subgroup; use the menu. The Settled tab lists groups without subgroups.

Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once). It builds on Tidy Collapsed Groups and Working Side Chats, so the folder name sorts after them.

**Retire when** an official nightly nests thread groups.
