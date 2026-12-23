# Composer UI Context

Attaches a compact log of what happened in T3 Code while you were composing or dictating a prompt, so you can reference UI elements, sidebar threads, buttons, popovers, hover cards, or tabs without taking screenshots.

- Recording starts on the first keystroke in the composer or when dictation starts — never before.
- While composing or dictating, it logs the mouse hover trail across T3 Code (filtering brief pass-through jitter while keeping what is hovered at send time), clicks, opened hover cards/popovers/tooltips/dialogs/toasts, text selections, route changes, and dictation intervals.
- On send, the context is appended inside a `<t3_ui_context>` block (skipped for slash commands like `/compact` or `/clear`) and the session resets. Clearing the draft while not dictating also resets it.
- In the chat timeline, the block stays hidden behind a compact collapsible **UI context** button below your message, and is stripped from copy text, prompt links, and Up-arrow prompt history.

Run `./install.sh composer-ui-context` from the repository root, then [activate the frontend](../../../README.md#activate-once).
