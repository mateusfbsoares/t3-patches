# Patch Stack Performance

Applies on top of the complete frontend patch stack. The patches are ordered after the features they tune.

- Sidebar thread previews show the frame and thread details immediately. The conversation and composer mount after 125 ms on the same thread. Switching threads or closing the preview cancels the pending mount.
- Provider previews show up to ten threads per section initially. The remaining count is a button that reveals ten more. Command Palette previews start with up to ten messages around the match and can show earlier or later messages.
- Thread highlights resolve text anchors when the timeline changes and reuse them on scroll. Each window has its own highlight registry, shared by the timelines within that window.
- Older usage rows skip draft edits. Sidebar grouping, promoted side chats, and title measurements reuse work between updates.
- UI context tracking attaches its pointer listeners while recording, including in thread pop-outs. Background polling follows window visibility. Scroll positions and citation edits batch storage writes and flush when the page closes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzzz-performance)
