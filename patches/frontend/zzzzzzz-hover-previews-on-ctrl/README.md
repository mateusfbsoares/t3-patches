# Hover Previews on Ctrl

Sidebar previews appear only while you hold Ctrl, so moving the pointer across the sidebar opens nothing.

- **Hold Ctrl** over a sidebar thread, a thread group, a sidebar tab (Inbox, Working and the others) or a provider usage row to see its preview. Hovering first or pressing Ctrl first both work. After you release Ctrl, a preview stays open only while the pointer is inside it, so you can scroll and reply.
- **Ctrl shortcuts open nothing:** pressing another key with Ctrl, such as Ctrl+C, hides the preview until you press Ctrl again. Ctrl pressed while typing, with the pointer resting over the sidebar, is ignored too.
- **Setting:** Settings → Patches → **Hold Ctrl for hover previews**, on by default. Turn it off to open previews on hover alone.
- **Escape closes every hover card and preview at once**, and does nothing else on that press.
- **No card on the open thread's title.** Clicking it still opens the thread actions and double-clicking still renames.
- **Ctrl+K preview looks like the sidebar preview:** the same timeline, composer and type. The thread's title appears at once and the conversation 125 ms after you stop on a result. A message match is scrolled to and highlighted.

Tooltips, the snooze time picker and the notes count still open on hover alone.

Applies on top of the complete frontend patch stack.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzzzzz-hover-previews-on-ctrl)
