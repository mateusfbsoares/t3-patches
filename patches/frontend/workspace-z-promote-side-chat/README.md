# Promote Side Chat

The arrow in a side chat's header, **Move to its own thread**, turns it into a normal thread: it lists in the sidebar, settles, snoozes and pins like any other, and opens in the main view. The sidebar switches to its tab, opens its group and scrolls to it. It works while the side chat and its main thread are running. The button needs a first message in the side chat.

**This lives only on this device.** The server still has the thread as a side chat:

- Deleting the original thread also deletes it. Archiving the original archives it, unless it is working. Both ask first and name the threads, but only in this app: the phone app, the CLI and agents do not ask.
- Other devices, `t3 thread list` and agent tools still see a side chat.
- It cannot move to another project, start side chats of its own, or show up in message search.
- There is no way back to a side chat.

A real promotion needs a server change, which this frontend patch cannot make. It is built on the [promote-side-chat branch](https://github.com/mateusfbsoares/t3code/tree/feat/promote-side-chat) of the fork.

Requires [Locate Thread in Sidebar](../workspace-z-locate-thread).

Run `./install.sh workspace-z-locate-thread workspace-z-promote-side-chat` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly can move a side chat into its own thread.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-promote-side-chat)
