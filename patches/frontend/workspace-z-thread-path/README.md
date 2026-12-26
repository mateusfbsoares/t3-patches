# Thread Path

The chat header shows the open thread's group above its title, or **Group › Subgroup** when it has one. Ungrouped threads look as before. The line is a slightly brighter gray than the project name.

The same line appears in two places in the sidebar:

- **Below the tabs**, for the open thread. Hovering another thread in the list shows that one's group instead, and moving away brings the open thread's back. An ungrouped thread says **No group**. The line keeps its height, so the list never moves, and it is hidden while searching.
- **In a thread's hover card**, above the title. Ungrouped threads show nothing there.

Threads without a project also lose the **No project** label in the header, along with its new-thread button. Threads in a real project keep theirs.

The folder name sorts last on purpose: the patch builds on Sidebar Tabs, Thread Subgroups and Locate Thread in Sidebar.

Run `./install.sh` from the repository root to apply all patches, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly shows the thread's group in the header.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-thread-path)
