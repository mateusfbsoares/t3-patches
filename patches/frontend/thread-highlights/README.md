# Thread Highlights

Highlight any text in a thread with pastel yellow and attach comments or standalone thread notes to pick up context quickly when you come back:

- **Shift+Alt select & comment/highlight** (like Shift select/cite, using Shift+Alt, held in either order):
  - Hold **Shift+Alt** and move the mouse over text in any message, then release to highlight that passage and open the comment box.
  - Tap **Shift+Alt** over a paragraph or bullet to highlight that block and open the comment box.
  - Leave the comment box empty and press **OK** (or `Enter`) to keep it as a plain pastel-yellow highlight; type a note and press **OK** to attach a comment.
- The comment field is focused as soon as the box opens. If focus has moved elsewhere while it is open, **Esc** brings it back; **Esc** inside the field cancels.
- **Alt** alone is not used, so it still opens the desktop app's menu.
- You can also select text normally and click **Highlight** (`Ctrl+Alt+H`) or **Comment** (`Ctrl+Alt+M`).
- Click any existing highlight to add, edit, or remove its comment or delete the highlight.
- When the window has room to the right of the message column, comments appear inline in the thread margin with a faint connecting line back to the highlighted text. In narrower viewports, a compact icon sits beside the highlight and shows the comment on hover.
- Keep standalone thread notes behind the comment tab under the header, centred in the gap between the chat column and the right edge. While the thread details card is open, the tab moves below it. It shows only how many there are; the list appears while the pointer is over it and folds away when you leave or save. `Ctrl+Alt+M` with no text selected adds one.

Comment boxes and notes use the native citation box style, so they follow the theme.

Highlights and notes are stored locally in `localStorage` (`t3code:thread-highlights:v1`) per thread.

Run `./install.sh thread-highlights` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly supports persistent pastel highlights and inline thread comments/notes.
