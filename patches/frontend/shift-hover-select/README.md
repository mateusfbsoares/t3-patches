# Shift Hover Select

Highlight text without clicking: point at the start, hold **Shift**, move the mouse, and let go of Shift. The highlight stays, and **Cite** appears as after a drag.

- Tap **Shift** on its own to clear any selection. In a text field, the caret stays after the text.
- Scroll the wheel while holding Shift to reach more text.
- **Esc** before letting go puts back what was selected before.
- Typing a capital letter while the mouse moves undoes the highlight and keeps the letter in your message.
- Adding Ctrl, Alt or Cmd for a shortcut keeps the highlight.
- If you start away from text, it begins at the first text the pointer reaches.

It works on text you could select by dragging, in chats, side chats, file previews and thread pop-outs. It leaves out buttons, text fields (your draft included) and the terminal, plus embedded pages such as HTML previews and the browser, which don't report the mouse to T3 Code.

Run `./install.sh shift-hover-select` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly can highlight without a mouse button. Every rebuild for a new version compares the official selection handling with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/63510) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/shift-hover-select)
