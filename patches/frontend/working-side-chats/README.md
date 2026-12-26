# Working Side Chats

While a side chat runs, its thread is listed in the **Working** tab and counts in its number, even if the thread itself is idle, stopped, pinned, in a group, snoozed or settled. Officially a side chat has no row, so its work does not show anywhere in the sidebar.

```text
Working 3

Compare backup options          ⋯ 2 side chats
  ⋯ Side chat  Monthly cost of each one     3m
  ⋯ Side chat  Restore steps                1m

Fix the release script             ◌ Working 5m
  ⋯ Side chat  Check the tests              2m

Rename the settings                ◌ Working 1m
```

- **Which side chats:** each running side chat is listed under its thread by title, with how long it has been working. Click one to open the thread with that side chat in the panel.
- **Who is running:** a thread shows **Working** only for its own run. When only side chats run, it shows **Side chat** or **2 side chats** with a speech-bubble icon, or its own **Done** or **Failed**. When both run, it shows **Working** with the side chats below.
- The Working tab's hover preview lists them too. Pinned Thread Tabs and collapsed groups show the speech-bubble icon.
- When the last side chat finishes, the thread returns to the top of Inbox, or to Snoozed or Settled if it was there.
- **A thread that needs you stays in Inbox**, as officially: an approval, a question or a plan to review, from the thread or from any of its side chats. Side chats still running are listed under it there.
- It does not mark a side chat's unread reply.

New text appears in English in every language. It follows T3 Code's **Settings → General → Working section**; with that off, the side chats are listed under their thread where it is.

Requires [Sidebar Tabs](../sidebar-tabs) and is built on top of the full patch set. Run `./install.sh` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly keeps these threads in Working and names the side chats. The open [upstream pull request](https://github.com/pingdotgg/t3code/pull/28686) does only the first part; if it is merged, reduce this patch to the list. Every rebuild for a new version compares the official rule for working threads with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Upstream report](https://github.com/pingdotgg/t3code/issues/28659) · [Upstream idea](https://github.com/pingdotgg/t3code/discussions/51728)

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/working-side-chats)
