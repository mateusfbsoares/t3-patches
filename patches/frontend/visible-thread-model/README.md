# Visible Thread Model

Shows each thread's provider icon and exact model name in sidebar thread cards and in the [Sidebar Tabs](../sidebar-tabs) hover previews.

- **In sidebar thread cards:** displays the thread's formatted model name in compact, muted text right beside the provider icon so you can see which model each thread uses without opening the hover card.
- **In Sidebar Tabs hover previews (Inbox, Working, Snoozed, Settled):** displays the current provider icon and model name (or the last one used when snoozed or settled), aligned cleanly on the right side of each preview row.
- **Effort:** the effort (Light, Medium, High…) follows the model name, in those places and in thread hover cards, subagent rows and workflow cards. A thread with none saved shows the model's default, as the composer does. A model without effort levels shows none.
- **Queued next model:** when a thread's composer has an explicit different model selected (manually or via [Response Usage](../response-usage)), working threads show `CURRENT → NEXT` (with the next provider icon when the provider changes) and idle threads show the queued model directly.

Run `./install.sh visible-thread-model` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** upstream shows each thread's model name in sidebar cards and tab hover previews.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/visible-thread-model)
