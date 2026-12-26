# Rendered File Links

Clicking a reference to part of a file opens the file rendered, scrolled to that part and tinted, instead of switching to source. This covers links to a line, such as `notes.md:42` in a reply, and the file quotes in your sent messages. A click in the text clears the tint.

- **Markdown:** the line or range (`notes.md:10-20`) is found in the rendered text, also far down a long file. A blank line or a fence marker moves on to the next line that shows text. If the line can't be found, the source opens at it as before.
- **CSV and TSV:** the table opens at the linked or quoted row and tints it. The header is line 1.
- **PDF:** `paper.pdf#page=3` opens at page 3. A quote opens at its page with the quoted text tinted.
- **File quotes:** clicking one opens the file and looks for the quoted text. Hovering still previews the quote. Quotes in other formats that render as text in the panel use the same search, but only Markdown, tables and PDF are tested. Text that isn't found within 15 seconds is left unmarked.

HTML, Mermaid, Markdown over 1 MB and Markdown you have set to always show as source still open the source at the line. Scanned PDFs without a text layer open at the page without a tint.

Whether files open in a dialog or in the side panel is T3 Code's own setting: **Settings → File links**.

Run `./install.sh rendered-file-links` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** upstream opens line links and file quotes in the rendered view with the referenced part marked.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/rendered-file-links)
