# Tidy Collapsed Groups

Collapsing a thread group in the sidebar now closes all of it. The official sidebar keeps the open thread's row below the closed heading. Here the row is hidden too, and the heading gets a faint accent background to say the open thread is inside.

Traversal shortcuts and settling still move from the open thread's place in the list. Numbered jumps (Mod+1…) count only the rows on screen.

Leaving a group also collapses it: open a thread outside the group and its heading closes. Moving between threads of the same group keeps it open, and so does a utility page such as Pull Requests. A new chat keeps every group as it was: the group you came from closes only once the first message is sent and the new thread is listed, or when you open another listed thread outside it. There is no switch in the sidebar. To turn it off, install without `tidy-collapsed-groups/0002-close-a-group-when-you-leave-it.patch`.

Run `./install.sh tidy-collapsed-groups` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly hides the open thread's row in a collapsed group. Every rebuild for a new version compares the official code listed in [upstream.json](upstream.json), and notifies when it changes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/tidy-collapsed-groups)
