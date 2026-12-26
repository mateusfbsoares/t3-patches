# Thread Snooze Hover

Hovering a snoozed thread's remaining snooze time opens a compact picker to the right with all snooze presets, **Custom…**, and **Wake now**, so you can change or clear the snooze duration in one click.

- **In the Snoozed tab hover preview** (with [Sidebar Tabs](../sidebar-tabs) and [Thread Snippet](../thread-snippet)): hovering the `Snoozed for …, … left` badge opens the picker to the right while keeping the tab preview open.
- **On a snoozed thread row in the sidebar:** the snooze time badge stays visible alongside the Wake button on row hover; hovering the badge opens the snooze picker to the right and cleanly suppresses the row's details hover card so the two popovers never overlap.

Run `./install.sh thread-snooze-hover` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** upstream lets you hover a snoozed thread's remaining time to change its snooze duration. Upstream request: [Discussion #63587](https://github.com/pingdotgg/t3code/discussions/63587).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/thread-snooze-hover)
