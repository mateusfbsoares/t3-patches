# Quote File Previews

Select text in a rendered sidebar file preview and click **Quote** to cite the passage in the composer. PDF quotes include page numbers. Source view retains its line-based Quote and Comment actions.

In a new no-project draft, quoting a file under the shared scratch folder keeps its original absolute path in both the tab and the quote. Sending the first message creates a separate working directory for the thread. Project files keep their relative paths. The viewer keeps the current PDF canvas and scroll position while access renews for the same file. A new file revision triggers a redraw.

The preview must expose selectable text to the surrounding document. Scanned images without a text layer and selections inside isolated frames are outside its reach.

Run `./install.sh quote-file-previews` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/12086) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/quote-file-previews)
