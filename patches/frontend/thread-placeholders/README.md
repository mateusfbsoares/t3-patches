# Thread Placeholders

A thread titled exactly `pin` (case-insensitive) or `📌` is hidden from the desktop sidebar, sidebar search, the command palette and the recent-thread switcher. The sidebar tab counts and group headings exclude it. A group with only an inbox placeholder still shows its heading with a count of zero. Settling or snoozing the group applies to its visible threads.

The placeholder stays in the group and can still be opened by a direct thread link. The Settled tab can receive a total for older threads without their titles. That total can include an older placeholder until its page is loaded.

This patch is applied with [Sidebar Tabs](../sidebar-tabs) in the full frontend patch set.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/thread-placeholders)
