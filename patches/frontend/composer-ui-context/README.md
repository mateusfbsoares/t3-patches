# Composer UI Context

Attaches a compact log of what happened in T3 Code while you were composing or dictating a prompt, so you can reference UI elements, sidebar threads, buttons, popovers, hover cards, or tabs without taking screenshots.

- Recording starts on the first keystroke in the composer or when dictation starts — never before.
- While composing or dictating, it logs the mouse hover trail across T3 Code (filtering brief pass-through jitter while keeping what is hovered at send time), clicks, opened hover cards/popovers/tooltips/dialogs/toasts, text selections, route changes, and dictation intervals.
- On send, nothing is added to the message. The context goes to the [UI Context service](../../../services/ui-context), which keeps it in `~/.t3/ui-context/<thread id>.txt`, newest prompt first, with the opening of each prompt so an agent can tell which entry is its own. Slash commands like `/compact` or `/clear` and prompts with nothing recorded write nothing. The session then resets. Clearing the draft while not dictating also resets it.
- Agents open that file only when they need it, for example when you say "this" or "the one I'm hovering" without naming it. Tell your agent where it is and when to read it in its instructions. Every provider can read it the same way, because it is an ordinary file.
- Sending never waits for the service. If it isn't running, the context is dropped and the message goes as usual.
- Messages sent before 0004 carried the context as a `t3-ui-context.txt` attachment, shown as a **UI context** attachment, and messages sent before 0002 carried it inline in a `<t3_ui_context>` block, kept behind a collapsible **UI context** button and stripped from copy text, prompt links and Up-arrow prompt history.

Run `./install.sh composer-ui-context` from the repository root, then [activate the frontend](../../../README.md#activate-once) and run `services/ui-context/install.sh`.

## Failure handling

The recorder uses the live draft map and releases its listeners on the first failure. Editing and sending can continue without the context. Reload to start recording again. A warning identifies the operation. The latest incident is stored locally under `t3-patches:last-ui-context-incident` with a stable feature/build/operation ID, time and stack positions. It omits error messages, file names, URLs, prompts and captured activity. Browser storage is separate from the updater’s inbox file.

The updater checks the mounted coordinator against the real store, including starting and clearing a draft. It injects failures during draft updates and outgoing formatting and checks the exact text dispatched to the fake connection. For a negative control in a disposable patched checkout, replace `draftsByThreadKey` with `draftsByThreadId` in the coordinator only. The TypeScript check must reject it and the browser case named `patch gate observes real draft updates and clearing` must fail. Restore the coordinator before rebuilding.
