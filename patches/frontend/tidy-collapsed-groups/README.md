# Tidy Collapsed Groups

Collapsing a thread group in the sidebar now closes all of it. The official sidebar keeps the open thread's row below the closed heading. Here the row is hidden too, and the heading gets a faint accent background to say the open thread is inside.

Traversal shortcuts and settling still move from the open thread's place in the list. Numbered jumps (Mod+1…) count only the rows on screen.

Leaving a group also collapses it: open a thread, new thread or draft outside the group and its heading closes. Moving between threads of the same group keeps it open, and so does a utility page such as Pull Requests. The fold button beside Usage, at the bottom of the sidebar, switches this off and on. It starts on and stays as you leave it.

Run `./install.sh tidy-collapsed-groups` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly hides the open thread's row in a collapsed group. Every rebuild for a new version compares the official code listed in [upstream.json](upstream.json), and notifies when it changes.
