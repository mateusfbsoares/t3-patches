# Thread Subgroups

Split a sidebar thread group into collapsible subgroups. [Nested Subgroups](../zzzzzzzzzzz-nested-subgroups) lets them hold more subgroups.

```text
▾ T3                4
  ▾ Rules           1
      Global rules
    Loose thread
  ▾ Patches         2
      Notes patch
      Sidebar patch
```

- **Make an empty subgroup:** right-click a group's heading (or open its ⋯ menu) → **New subgroup…**. Empty subgroups persist with a count of `0` until removed.
- **Make an empty group:** right-click the **Inbox** tab → **New group…**. Creates a group backed by a hidden `📌` placeholder thread (requires Thread Placeholders).
- **Make a subgroup from threads:** right-click a grouped thread (or a selection from one group) → **Subgroup → New subgroup…**. The same menu moves it to another subgroup or takes it out.
- **Drag and drop:**
  - Drag threads into expanded, collapsed, or empty subgroups (from orphans, loose group slots, or other groups/subgroups), drag them out to loose group slots or orphans, and drag subgroup headings to reorder within a group or move the whole subgroup into another group.
  - At a group or subgroup boundary, dragging slightly past the edge enters or leaves the group/subgroup in place (without swapping with the neighboring thread), with a live destination badge (`Into …`, `Out of …`, `Ungroup`) and matching indent depth (`ps-0` / `ps-5` / `ps-9`).
  - Multi-selected threads (Ctrl/Cmd-click or Shift-click) move together when dragging any selected thread, with a count badge on the dragged row and dimmed peers.
  - Subgroup headings participate in sortable layout so rows never overlap during drags.
- **Join one:** **Move to group…** also lists subgroups, as **Group / Subgroup** (including empty subgroups).
- **Nest a whole group:** on its heading, **Move into group** makes it a subgroup of the group you pick. Any subgroups it had merge into that one.
- **On a subgroup heading** (right-click or ⋯): rename it, **Move to group**, **Make it its own group**, or remove it (leaving its threads in the parent group).
- Click the heading to collapse it. A collapsed subgroup still shows its most urgent status.

**Only this app sees subgroups.** Each thread keeps its real group, so mobile, other devices and agents list one flat group. The arrangement (including empty subgroups) is saved in this app's local storage, under `t3code:sidebar:subgroups`.

The Settled tab lists groups without subgroups, unless [Groups in All Tabs](../zzzzzzzzzzzz-groups-in-all-tabs) is applied.

Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once). It builds on Tidy Collapsed Groups and Working Side Chats, so the folder name sorts after them.

**Retire when** an official nightly nests thread groups.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-thread-subgroups)
