# Tidy Collapsed Groups

Collapsing a thread group in the sidebar now closes all of it. The official sidebar keeps the open thread's row below the closed heading. Here the row is hidden too, and the heading gets a faint accent background to say the open thread is inside.

Traversal shortcuts and settling still move from the open thread's place in the list. Numbered jumps (Mod+1…) count only the rows on screen.

Run `./install.sh tidy-collapsed-groups` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly hides the open thread's row in a collapsed group. Every rebuild for a new version compares the official code listed in [upstream.json](upstream.json), and notifies when it changes.
