# Rendered File Links

Clicking a link to a line in a Markdown file, such as `notes.md:42` in a reply, opens the file rendered instead of switching to source. The linked line is tinted in the rendered text and scrolled a third of the way down the panel. A click in the text clears the tint.

- **Markdown:** the line is found in the rendered text, also far down a long file. A blank line or a fence marker moves on to the next line that shows text. If the line can't be found, the source opens at it as before.
- **CSV and TSV:** the table opens at the linked row and tints it. The header is line 1.
- **Everything else** is unchanged. HTML, Mermaid, Markdown over 1 MB and Markdown you have set to always show as source open the source at the line. PDFs and documents open as before.

Only the first line of a range (`notes.md:10-20`) is tinted, as in source view.

Run `./install.sh rendered-file-links` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** upstream opens line links to Markdown files in the rendered view with the line marked.
