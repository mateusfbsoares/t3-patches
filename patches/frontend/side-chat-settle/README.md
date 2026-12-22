# Side Chat Settle

With focus in a side chat, the **Thread: Settle** key (Ctrl+Shift+S by default, or whatever you set) settles that side chat and closes its tab. Officially the key does nothing there. With focus in the main chat it still settles the main thread.

- Settled side chats move under a folded **Settled** heading in the **Side chats** list of the thread details.
- To bring one back, choose **Undo** in the notice, or open it from the list and choose **Un-settle** or send a message. Pressing the key in a settled side chat only closes its tab.
- A side chat you never used is deleted, as when you close its tab.
- One that is still working or waiting for you stays open, with a notice saying why.

Clicking anywhere in the side chat puts focus in it, including its title, which officially does not. Clicking its tab focuses its composer, as in the official app.

Run `./install.sh side-chat-settle` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly can settle side chats. Every rebuild for a new version compares the official side chat keys and settle command with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/42780) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-settle)
