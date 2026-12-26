# Notification History

A clock button at the right of the chat header lists your 10 latest notifications when you hover it, whether or not a notice is showing. The list is wide, shows each title in full, starts with the notice the header is showing and stays open while the mouse is on it.

- It keeps thread notices (completed, approval or input needed, failed, usage limit), including ones shown as a toast or a system notification, and the header's model-switch messages.
- Notices you have opened or dismissed stay in the list, newest first, with their time.
- Click a thread's entry to open it.
- The list is kept on this device, survives restarts and is the same in every window.
- Completions you watched happen or had already read are not notifications, so they are not listed.

Requires [Thread Notices in Header](../thread-notices-in-header) and [Response Usage](../response-usage).

Run `./install.sh thread-notices-in-header response-usage z-notification-history` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/z-notification-history)
