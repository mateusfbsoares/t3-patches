# Pop-out Window List

Lists the threads that are open in their own windows beside **T3 Code ← →**, at the top of the sidebar. Click a title to bring its window forward.

- Hover a title to read it in full.
- Titles that don't fit move to a **+N** menu. In a narrow sidebar the whole list becomes one button with the number of windows.
- Nothing shows when no thread has its own window.
- With [Thread Snippet](../thread-snippet) installed, the list uses its generated titles.
- It needs **Settings → Labs → Thread pop-out windows**, the official setting for these windows. New text appears in English in every language.

Run `./install.sh popout-window-list` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly lists the open thread windows in the main window. Every rebuild for a new version compares the official header with the section listed in [upstream.json](upstream.json), and notifies when it changes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/popout-window-list)
