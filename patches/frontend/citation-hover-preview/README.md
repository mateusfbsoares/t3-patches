# Citation Hover Preview

Hover a citation chip in the composer to see which passage it quotes, without scrolling:

- If the passage is on screen, it is highlighted in the reply, and your comment on it, if any, appears in a small bubble right below it (above it when the composer leaves no room). Moving the pointer from the chip to the bubble keeps both; moving it anywhere else clears them.
- If it is above or below what the chat shows, including behind the composer, a small card at the top or bottom edge of the chat shows just the quoted text and, below a divider, your comment on it, with an arrow pointing to where it is. Scrolling while hovering updates it, and the card gives way to the highlight and bubble once the passage comes into view.

In both previews, **YOU:** appears to the left of your comment, aligned with its first line. Comments show in full: a long one reaches down to just above the composer (or the chat's edge) and scrolls under the pointer. The quoted text in the edge card still stops at three lines.

Clicking the chip still jumps to the source.

Related upstream idea: [Highlight quoted passages and cite faster](https://github.com/pingdotgg/t3code/discussions/53876), whose first part is the on-screen highlight. The edge card for passages out of view is this patch's addition.

Run `./install.sh citation-hover-preview` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly highlights a hovered citation's source and shows where an off-screen one is.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/citation-hover-preview)
