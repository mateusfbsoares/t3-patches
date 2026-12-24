# Dictation Cites Selection

Select text in a reply and press the dictation shortcut (**Ctrl+Shift+D**, Cmd+Shift+D on Mac). The citation's comment box opens and records there, the same as clicking **Cite** and then pressing the shortcut.

- Press **Enter** to finish and save the comment, or **Ctrl+Enter** to send it too. Holding the shortcut to talk also works.
- **Esc** stops the recording, and a second **Esc** removes the citation.
- It works on whatever **Cite** works on: replies and expanded plans, not your own messages. The selection must be visible on screen. Text selected in an HTML preview is not picked up: use its **Cite** button.
- With text selected in a side chat, the citation goes to that side chat.
- If the selection is too long to cite, a warning says so and recording starts in the composer without it.
- With nothing selected, or when starting from the microphone button, dictation works as before.
- The very first dictation, before a transcription destination is chosen, sets that up instead and leaves the selection alone.

It follows your key if you changed **Composer: Dictation** in **Settings → Keybindings**.

Run `./install.sh dictation-cites-selection` from the repository root, then [activate the frontend](../../../README.md#activate-once).

For maintainers: the whole-app test mocks the socket and the microphone like the older `ChatView` tests, so `t3code/no-mock-soup-in-tests` flags it. An end-to-end scenario would replace it upstream.

**Retire when** an official nightly cites the selection when dictation starts. Every rebuild for a new version compares the official dictation shortcut and citing docs with the ones listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream request](https://github.com/pingdotgg/t3code/discussions/51498) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/dictation-cites-selection)
