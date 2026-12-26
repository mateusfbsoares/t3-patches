# Pinned Thread Tabs

Pins threads as quick-access tabs at the top of the sidebar in the main window, to the right of **T3 Code ← →**.

- The search field is gone from the top of the sidebar. The projects and **New thread** buttons sit just below **T3 Code**, next to a search button that opens the field. Tabs fill the space to the right of both rows.

- Right-click any thread in the sidebar (or open its header menu) and choose **Pin as tab** to add it to the top bar, or **Unpin tab** to remove it.
- With [Now Threads](../zzzz-now-threads), the tabs sit beside the provider usage rows instead.
- Click a tab to jump to that thread in the main window. The active thread's tab is highlighted; clicking it again returns to the thread you were on before clicking it.
- Hover a tab to read its full title or click **×** (or middle-click) to unpin it.
- Tabs stack top to bottom first (up to four rows), so each keeps as much of its title as possible, then add columns. Tabs that don't fit move to a **+N** menu. In a narrow sidebar the whole list becomes one button with the number of pinned tabs.
- An icon at the right edge of each tab shows its thread's status: blue spinning while working, faint blue while waiting, indigo when it needs you (input or approval), green for an unread finished reply, red for a failure, and nothing when read and idle. Hovering swaps it for **×**.
- Pinned tabs persist across reloads and restarts, and unpin automatically when their thread is settled or deleted.
- New text appears in English in every language.

Run `./install.sh pinned-thread-tabs` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly supports pinning threads as tabs in the main window header. Every rebuild for a new version compares the official header with the section listed in [upstream.json](upstream.json), and notifies when it changes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/pinned-thread-tabs)
