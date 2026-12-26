# Waiting Group in Inbox

A thread group named **Waiting trigger to continue** lists its threads under its heading in **Inbox** even while they are waiting, as well as in **Working**. Every other group keeps its working threads in Working only.

- The group's heading count includes them. The **Inbox** tab count does not, so a thread is still counted once, in Working.
- It covers every member listed in Working, whatever it is doing: waiting on a background task, a subagent or a watched pull request, or running.
- The group is matched by its exact name. To use another name, change `INBOX_WAITING_GROUP_NAME` in the patch.

Requires [Sidebar Tabs](../sidebar-tabs), [Working Side Chats](../working-side-chats) and [Thread Subgroups](../workspace-thread-subgroups).

Run `./install.sh sidebar-tabs tidy-collapsed-groups working-side-chats workspace-thread-subgroups workspace-waiting-group-in-inbox` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** official T3 Code can show a group's waiting threads in the inbox.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-waiting-group-in-inbox)
