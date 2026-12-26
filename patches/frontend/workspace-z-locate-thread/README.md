# Locate Thread in Sidebar

A target icon in the chat header, right after the thread title and to the left of the Snooze button, shows where the open thread is in the sidebar.

It switches to the tab that holds the thread (Inbox, Working, Snoozed, Settled or Archived), opens whatever hides it (the sidebar itself, a thread group, a subgroup or a project folder), widens the project or environment filter, and clears the search. A brief ring then marks the thread and its group, and fades after 1.5 seconds. Clicking the button a second time restores the sidebar to its previous state (same tab, scroll position, collapsed groups/subgroups/folders, filters, search, and sidebar open state). The open chat never changes.

The list scrolls only when the thread is out of view: smoothly for short distances, in one jump for long ones, so long lists do not fly past. With reduced motion turned on it always jumps and the ring does not fade gradually. The button is not shown on a new thread, which has no sidebar row yet, or in popped-out thread windows, which have no sidebar.

The folder name sorts last on purpose: the patch builds on Sidebar Tabs, Thread Subgroups and Thread Title Actions.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-locate-thread)
