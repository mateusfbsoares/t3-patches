# Keep Citation Comment Open

A reload no longer loses what you were writing in a citation's comment. If the comment box was open when T3 Code reloaded, restarted or crashed, it opens again with the same text and the cursor at its end. Nothing is saved or sent for you.

- Save, Send, Cancel and Escape work as before. A comment on a citation you had just added still removes the citation on **Cancel**.
- A comment you closed stays closed. Switching threads still saves and closes it, as before.
- The unsaved text is kept in this app's own storage on your device, only while the box is open.

Run `./install.sh zzz-keep-citation-comment-open` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly keeps an open citation comment through a reload.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzz-keep-citation-comment-open)
