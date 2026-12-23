# Composer UI Context

Attaches a compact log of what happened in T3 Code while you were composing or dictating a prompt, so you can reference UI elements, sidebar threads, buttons, popovers, hover cards, or tabs without taking screenshots.

- Recording starts on the first keystroke in the composer or when dictation starts — never before.
- While composing or dictating, it logs the mouse hover trail across T3 Code (filtering brief pass-through jitter while keeping what is hovered at send time), clicks, opened hover cards/popovers/tooltips/dialogs/toasts, text selections, route changes, and dictation intervals.
- On send, the context goes out as a text attachment named `t3-ui-context.txt` (skipped for slash commands like `/compact` or `/clear`) and the session resets. Clearing the draft while not dictating also resets it.
- The prompt itself only carries T3 Code's one-line pointer to the saved file, about 30 tokens, never the context. The agent opens the file only when it needs it, for example when you say "this" or "the one I'm hovering" without naming it. Tell your agent when to read it in its instructions; the file name says what it is.
- It uses T3 Code's own path-only attachment for large pastes, so every provider gets it the same way. If the server can't take uploads, the message is full, or the upload fails or takes over 3 seconds, the message goes without it.
- In the chat timeline, the file shows as a **UI context** attachment under your message. Messages sent before 0002 carried the context inline in a `<t3_ui_context>` block; it stays hidden behind a collapsible **UI context** button and is stripped from copy text, prompt links and Up-arrow prompt history.

Run `./install.sh composer-ui-context` from the repository root, then [activate the frontend](../../../README.md#activate-once).

## Failure handling

The recorder uses the live draft map and releases its listeners on the first failure. Editing and sending can continue without the context block. Reload to start recording again. A warning identifies the operation. The latest incident is stored locally under `t3-patches:last-ui-context-incident` with a stable feature/build/operation ID, time and stack positions. It omits error messages, file names, URLs, prompts and captured activity. Browser storage is separate from the updater’s inbox file.

The updater checks the mounted coordinator against the real store, including starting and clearing a draft. It injects failures during draft updates and outgoing formatting and checks the exact text dispatched to the fake connection. For a negative control in a disposable patched checkout, replace `draftsByThreadKey` with `draftsByThreadId` in the coordinator only. The TypeScript check must reject it and the browser case named `patch gate observes real draft updates and clearing` must fail. Restore the coordinator before rebuilding.
