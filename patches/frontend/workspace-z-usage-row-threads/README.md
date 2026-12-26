# Usage Row Threads

Shows how each provider is being used, on the [Response Usage](../response-usage) rows. The counts show in the sidebar, in a new chat and under the newest response; the menu only in the sidebar.

- Each row ends with two counts: **working** threads, then **inbox** threads. A zero is dimmed. They match the sidebar tabs, project filter included.
- Hovering a **sidebar** row opens, at once, a menu of that provider's threads, at any of its models: **Working**, **Inbox**, **Snoozed**, then **Archived**, highest reasoning first in each. It scrolls when it does not fit, and its rows work like the [Sidebar Tabs](../sidebar-tabs) previews.
- A working thread counts under the provider running it. Any other counts under the one picked for its next message. Antigravity's two rows split its threads by quota pool.
- Settled threads are left out.

The sidebar tabs' previews also open with no delay.

Requires Response Usage and Sidebar Tabs, and applies after every patch that changes their thread rows, hence the folder's name. A window without the sidebar shows the rows without counts or menu.

Run `./install.sh response-usage sidebar-tabs workspace-z-usage-row-threads` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** upstream shows each provider's threads next to its limits.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-usage-row-threads)
