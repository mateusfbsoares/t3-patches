# Promote Side Chat (server)

A real promotion of a side chat into its own thread: a `thread.promote` server command, plus the web button that calls it. The promoted thread is no longer deleted or archived with its parent and loses the other side chat limits. It works while the side chat and its main thread are running, and reuses an existing event type, so an official build can still read the database.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/feat/promote-side-chat) · [commit](https://github.com/mateusfbsoares/t3code/commit/5ef5d6de3d6725b1e61246f4824501af8f50612b)

**The installer does not apply this.** A server change cannot be loaded into the official desktop app, so it runs only from a build of the branch. For daily use there is the [frontend-only version](../../frontend/workspace-z-promote-side-chat), which lists what it cannot do.

The phone apps and agent tools have no button yet. A promoted thread still shares its parent's folder, so checkpoint file restore stays off where two threads share it.

**Retire when** an official nightly can move a side chat into its own thread.
