# Same Rows in All Tabs

Snoozed, Archived and Settled draw the same two-line row, and Archived rows get the hover preview.

```text
Title of the thread                363d
Description, or the project name
```

- **Snoozed** and **Settled** rows take the Archived look: small full-colour title, time on the right and one faint line under it. Snoozed keeps its wake time, with the clock, and the picker on it. Project icons, the model line, pull request and issue badges and terminal icons are left to the hover preview.
- **Archived** rows open the hover preview while Ctrl is held, as Inbox rows do. Their "Open (stays archived)" tooltip is gone.

The buttons on a hovered row are the same as before. Inbox and Working keep their cards.

Requires [Sidebar Tabs](../sidebar-tabs), [Groups in All Tabs](../zzzzzzzzzzzz-groups-in-all-tabs) and [Archived Thread Preview](../zzzzzzzzzz-archived-thread-preview). Made on top of the whole patch set, so it applies last. Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly draws these tabs' rows alike.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzzzzzzzzzzz-same-rows-in-all-tabs)
