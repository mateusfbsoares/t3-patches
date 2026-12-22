# Dictation Cites Selection

Select text in a reply and press the dictation shortcut (**Ctrl+Shift+D**, Cmd+Shift+D on Mac). The selection goes into the composer as a citation and recording starts, so what you say lands right after the quote.

- The comment box that **Cite** opens is skipped. To cite with a comment, click **Cite** as before.
- It works on whatever **Cite** works on: replies and expanded plans, not your own messages. The selection must be visible on screen.
- With text selected in a side chat, the citation and the dictation go to that side chat.
- If the selection is too long to cite, a warning says so and recording starts without it.
- With nothing selected, or when starting from the microphone button, dictation works as before.
- Cancelling the dictation keeps the citation in the draft.

It follows your key if you changed **Composer: Dictation** in **Settings → Keybindings**.

Run `./install.sh dictation-cites-selection` from the repository root, then [activate the frontend](../../../README.md#activate-once).

For maintainers: the whole-app test mocks the socket and the microphone like the older `ChatView` tests, so `t3code/no-mock-soup-in-tests` flags it. An end-to-end scenario would replace it upstream.

**Retire when** an official nightly cites the selection when dictation starts. Every rebuild for a new version compares the official dictation shortcut and citing docs with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/51498) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/dictation-cites-selection)
