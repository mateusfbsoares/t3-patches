# Patch Stack Performance

Applies on top of the complete frontend patch stack. The patches are ordered after the features they tune.

- Sidebar thread previews show the frame immediately. The conversation and composer mount after 125 ms on the same thread. Switching threads or closing the preview cancels the pending mount.
- Provider previews show up to ten threads per section initially. The remaining count is a button that reveals ten more. [Hover Previews on Ctrl](../zzzzzzz-hover-previews-on-ctrl) replaces this feature's shortened Command Palette preview with the sidebar's.
- Thread highlights resolve text anchors when the timeline changes and reuse them on scroll. Each window has its own highlight registry, shared by the timelines within that window.
- Older usage rows skip draft edits. Sidebar grouping, promoted side chats, and title measurements reuse work between updates.
- Typing leaves the usage grids alone: they follow the model picked in each draft, not its text. The sidebar keeps its thread sections until a thread or filter changes.
- While a reply streams, only highlights in messages that changed are located again. The note-card observer ignores the timeline.
- Shell updates that change one thread keep that hint through batches and derived lists, so later steps update one row.
- The command palette is fully compiled by React Compiler, and its coverage test now fails if it stops being so. Unchanged search snapshots are not parsed again.
- Summary rows are notified only when their own thread changes. The sidebar checks a tiny version file before reading all summaries.
- UI context tracking attaches its pointer listeners while recording, including in thread pop-outs. Sampling pauses while the window is out of view and after 30 minutes without typing or dictation, then resumes with the next edit. Typing in another thread's draft starts a new recording there. Background polling follows window visibility. Scroll positions and citation edits batch storage writes and flush when the page closes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzzz-performance)
