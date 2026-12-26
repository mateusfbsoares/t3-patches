# Thread Notices in Header

"Thread completed", "Approval needed", "Input needed" and the other thread notices show as a pill that fills the empty part of the chat header, between the thread title and the header buttons, instead of a toast floating over the window.

- A completed thread that is settled, by itself or by you, also carries a **Settled** label, added even if it is settled after the notice appears. The fallback toast and system notification say "Thread completed and settled" if it is already settled by then.
- With [Thread Snippet](../thread-snippet) installed, hover a completion notice to read the full thread title and description. The preview refreshes as later answers update the description.
- Click the pill to open that thread. The **×** dismisses it.
- Notices stay until you open, dismiss or visit their thread, so you don't miss one that finished while you were away.
- Only news is announced. There is no completion notice for a thread you watched finish, already read, settled in the app, or had open when it was settled. A thread that settles itself in the background is still announced. Reading or settling a thread also closes its notice.
- With more than one, the newest shows and hovering **N more** lists the others, with **Dismiss all**.
- Where no chat header is on screen (Settings, for example), notices fall back to the official toasts.
- When [Response Usage](../response-usage) switches models across threads, its confirmation appears in the same header with **Undo** for ten seconds.
- Sounds and system notifications are unchanged.

Run `./install.sh thread-notices-in-header thread-snippet` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/thread-notices-in-header)
