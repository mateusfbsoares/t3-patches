# Sidebar Tabs

Five tabs above the thread list, **Inbox**, **Working**, **Snoozed**, **Archived** and **Settled**, instead of collapsible sections at the bottom. One shows at a time, and the choice is remembered on this device.

```text
Search                            ≡  ✎
[Inbox 12]  Working 3  Snoozed 2  Archived 8  Settled 120
```

- **Hover a tab** to see its first ten threads without switching to it, in a popup wide enough to show full titles along with each thread's device (fainter) and project. Click one to open it. The tab already open has no preview, since its threads are listed below.
- **Counts are live** and always show. **Working** shows the working icon and turns blue while one or more threads are running, and counts running threads plus threads waiting on a subagent, a background task or a watched pull request, across the projects the sidebar is showing.
- **Snoozed** shows the snooze clock icon; **Snoozed**, **Archived** and **Settled** are fainter when inactive.
- **Archived** lists T3 Code's own archived threads, newest first, for threads you want to keep and come back to without them waiting in Snoozed. Archive a thread with the archive button that appears between snooze and settle when you hover its row, or from its row menu. The hover buttons are icons only, without the Settle label. Clicking one opens it and leaves it archived: you can read it, and only the **Unarchive** button above the composer (or on the row) brings it back. Sending is blocked until then. On a hovered row, the first button unarchives it without opening and the check beside it unarchives and settles it. In the Archived tab’s hover preview, the button beside each thread unarchives it without opening it. Archived threads show no snooze, even if they were snoozed when archived. Archived threads are also listed in **Settings → Archived threads**, and T3 Code never deletes them on its own.
- **Inbox** holds unsent drafts, pinned threads and active threads that are not running. A running thread, pinned or grouped too, lists only in **Working** and comes back to Inbox when it finishes, so the two counts never overlap.
- In Inbox, a group with running threads shows the working icon on its heading, and its count includes only the threads listed under it, not the running ones. A group whose threads are all running keeps its heading in Inbox with that icon and a count of 0, so you can still see it. Collapsed groups also keep their thread count visible beside any status icon.
- The open thread shows only in its own tab.
- **Search** still covers every tab, and hides the tabs while you type.
- Thread shortcuts (next, previous, jump to number) follow the tab that is open.
- Every tab shows its icon (Settled uses the double check) and label when there is room, in slightly smaller text. A narrowing sidebar first drops the Inbox and Settled icons and the Archived label, then swaps the Settled, Snoozed and Inbox labels for icons, in that order, and the narrowest one drops the Archived count.
- You can no longer drag a thread to Settled, or out of Snoozed and Settled. Use the buttons or menu on the row. Reordering in the inbox and dragging a thread to the composer still work.

New text appears in English in every language. The second patch only updates official tests, so nothing visible changes if it is skipped. The third adds the Archived tab, the fourth the archive button on hovered rows, the fifth keeps running threads out of Inbox and marks groups that have them, the sixth keeps group counts visible beside status icons, the seventh adds the unarchive and settle button on archived rows, the eighth opens archived threads without unarchiving them, the ninth adds Unarchive to the Archived hover preview and drops snooze from archived threads, and the tenth shows every tab's icon and label at ordinary widths, with smaller, aligned icons and text.

Run `./install.sh sidebar-tabs` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly shows these sections as tabs. Every rebuild for a new version compares the official section headers with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/sidebar-tabs)
