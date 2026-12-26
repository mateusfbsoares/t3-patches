# Thread Stash

Splits the prompt stash into a thread-specific private stash (`Ctrl+S`) and a global stash (`Ctrl+Shift+S`), always opens the stash drawer on an empty composer instead of auto-pasting a single entry, adds `Ctrl+Shift+J`/`K` navigation and `Ctrl+Shift+Backspace` deletion inside the stash, shows a top inspector modal with clickable source thread names (both original and current name when renamed, or just one when unchanged) and per-entry comments editable with `Ctrl+Shift+M`, and binds `Ctrl+Shift+M` outside the stash to create a new thread note (requires [Thread Highlights](../thread-highlights) and [Thread Snippet](../thread-snippet)).

An open stash takes priority over thread scrolling on `Ctrl+Shift+J`/`K` and thread settling on `Ctrl+Shift+Backspace`.

Each entry in the stash shows up to three lines of its prompt before it is truncated.

While closed, the stash tab counts the two stashes apart: the thread’s number alone, the global one after a small globe (`Stash 1 🌐3`). An empty stash shows no number, and the tab hides when both are empty.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/thread-stash)
