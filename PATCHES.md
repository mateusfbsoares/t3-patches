# Patch catalog

All current changes target the desktop frontend. The updater reads only [patches/frontend](patches/frontend), in folder and filename order. Companion programs with their own installer live in [services](services). Reserve separate directories and installers for future native desktop or server changes.

| Feature | Patch | Effect |
| --- | --- | --- |
| [Anchor Prompt on Reply](patches/frontend/anchor-prompt-on-reply) | [0001](patches/frontend/anchor-prompt-on-reply/0001-anchor-latest-prompt-without-following-tail.patch) | Anchors your latest prompt near the top on every turn and stops auto-scrolling to the bottom during and after responses. |
| [Dictation Cites Selection](patches/frontend/dictation-cites-selection) | [0001](patches/frontend/dictation-cites-selection/0001-dictation-cites-highlighted-text.patch) | The dictation shortcut opens a citation comment on the selected reply text and records in it. |
| [Dictation Recovery](patches/frontend/dictation-recovery) | [0001](patches/frontend/dictation-recovery/0001-recover-unfinished-dictations.patch) | Saves a dictation while it records and offers to recover it if it never reached the draft. |
| [Dictation Recovery](patches/frontend/dictation-recovery) | [0002](patches/frontend/dictation-recovery/0002-continue-dictation-automatically.patch) | Recovers a recent one and resumes recording without a click, also in citation comments. Asks in a small tab for older ones, or always with a setting. |
| [Enter Finishes Dictation](patches/frontend/enter-finishes-dictation) | [0001](patches/frontend/enter-finishes-dictation/0001-enter-finishes-dictation.patch) | Enter while dictating writes the transcript without sending. From an open upstream PR. |
| [Enter Finishes Dictation](patches/frontend/enter-finishes-dictation) | [0002](patches/frontend/enter-finishes-dictation/0002-ctrl-enter-sends-dictation.patch) | Ctrl+Enter while dictating sends in the open thread. |
| [Enter Finishes Dictation](patches/frontend/enter-finishes-dictation) | [0003](patches/frontend/enter-finishes-dictation/0003-ctrl-shift-enter-queues-dictation.patch) | Ctrl+Shift+Enter while dictating queues instead of steering. |
| [Exact Scroll Position](patches/frontend/exact-scroll-position) | [0001](patches/frontend/exact-scroll-position/0001-restore-exact-scroll-position.patch) | Reopens threads exactly where you left them after a reload or restart, and stops replaying a quote when you come back to its thread. |
| [Last Turn Button](patches/frontend/last-turn-button) | [0001](patches/frontend/last-turn-button/0001-last-turn-button.patch) | The up arrow above the minimap pins your latest prompt, then steps back one prompt per click. Requires Anchor Prompt on Reply. |
| [Panel Focus Shortcuts](patches/frontend/panel-focus-shortcuts) | [0001](patches/frontend/panel-focus-shortcuts/0001-focus-main-side-chat-and-cycle-panel-tabs.patch) | Adds shortcuts to focus the main chat, focus the right panel, and cycle right-panel tabs. |
| [Quiet Details](patches/frontend/quiet-details) | [0001](patches/frontend/quiet-details/0001-thread-details-closed-by-default.patch) | Details starts closed and remembers when opened. |
| [Quiet Details](patches/frontend/quiet-details) | [0002](patches/frontend/quiet-details/0002-thread-details-open-keeps-focus.patch) | Opening details leaves focus in the composer. |
| [Quote File Previews](patches/frontend/quote-file-previews) | [0001](patches/frontend/quote-file-previews/0001-quote-text-selection-in-all-file-previews.patch) | Quote a rendered selection and keep the original file and PDF canvas through the first send. |
| [Read From Here Shortcut](patches/frontend/read-from-here-shortcut) | [0001](patches/frontend/read-from-here-shortcut/0001-read-from-the-nearest-word.patch) | Adds the read-aloud shortcut, stops reading on Esc, and moves reloading from Ctrl+Shift+R to F5. |
| [Response Usage](patches/frontend/response-usage) | [0001](patches/frontend/response-usage/0001-tokens-and-plan-limits-under-each-response.patch), [0002](patches/frontend/response-usage/0002-switch-every-thread-from-the-usage-rows.patch) | Every provider's live remaining limits, reset times and unused resets under the newest response, in a new chat, and in the sidebar, plus heavy plan use under any response. Clicking a provider switches every active thread that is not locked. |
| [Restore Thread Windows](patches/frontend/restore-thread-windows) | [0001](patches/frontend/restore-thread-windows/0001-reopen-thread-windows-after-restart.patch) | Reopens the thread pop-out windows that were open when the app closed, reloaded or crashed, at the size they had. |
| [Selection Actions in Header](patches/frontend/selection-actions-in-header) | [0001](patches/frontend/selection-actions-in-header/0001-selection-actions-beside-the-title.patch) | Shows the selection actions beside the thread title instead of over the text. |
| [Settle Only Key](patches/frontend/settle-only-key) | [0001](patches/frontend/settle-only-key/0001-settle-key-never-reopens.patch) | On a settled thread, the settle key opens an active thread, or a new one without a project. |
| [Shift Tap Select](patches/frontend/shift-tap-select) | [0001](patches/frontend/shift-tap-select/0001-shift-tap-select-closest-block.patch) | Tap Shift alone to select the line, paragraph, or bullet point closest to the mouse; tap Alt alone to unselect. |
| [Shift Hover Select](patches/frontend/shift-hover-select) | [0001](patches/frontend/shift-hover-select/0001-highlight-text-by-moving-the-mouse-with-shift-held.patch) | Holding Shift while moving the mouse highlights text. Letting go offers Cite at the pointer. |
| [Side Chat Focus](patches/frontend/side-chat-focus) | [0001](patches/frontend/side-chat-focus/0001-mark-the-focused-chat.patch) | Marks the chat that keyboard shortcuts go to while a side chat is open. |
| [Side Chats in Pop-outs](patches/frontend/side-chat-popouts) | [0001](patches/frontend/side-chat-popouts/0001-side-chats-in-thread-popouts.patch) | Side chats, subagents and linked threads open as tabs in a thread's pop-out window, as in the main window. |
| [Side Chat Return](patches/frontend/side-chat-return) | [0001](patches/frontend/side-chat-return/0001-return-to-the-focused-side-chat.patch) | Returning to a thread focuses its side chat if that had focus when you left. |
| [Side Chat Settle](patches/frontend/side-chat-settle) | [0001](patches/frontend/side-chat-settle/0001-settle-focused-side-chat.patch) | The settle key works inside a side chat, and settled side chats fold away in the thread details. |
| [Side Chat Shortcut](patches/frontend/side-chat-shortcut) | [0001](patches/frontend/side-chat-shortcut/0001-ask-in-side-chat-shortcut.patch) | Adds a key command that opens a side chat citing the selection. |
| [Sidebar Tabs](patches/frontend/sidebar-tabs) | [0001](patches/frontend/sidebar-tabs/0001-inbox-working-snoozed-settled-tabs.patch) | Shows the thread list's sections as tabs with live counts instead of shelves. |
| [Sidebar Tabs](patches/frontend/sidebar-tabs) | [0002](patches/frontend/sidebar-tabs/0002-existing-sidebar-tests-use-tabs.patch) | Moves the official sidebar tests to the tabs. |
| [Thread Snippet](patches/frontend/thread-snippet) | [0001](patches/frontend/thread-snippet/0001-latest-message-snippet-below-title.patch) | Shows a subtitle and description below each thread title in all rows and hover cards, from the optional [Thread Summaries](services/thread-summaries) service, or else the latest message. Hover cards add the time working, snoozed or settled. |
| [Thread Snippet](patches/frontend/thread-snippet) | [0002](patches/frontend/thread-snippet/0002-snippet-in-sidebar-tab-hover.patch) | Also shows those lines and times in the Sidebar Tabs hover previews. |
| [Thread Snippet](patches/frontend/thread-snippet) | [0003](patches/frontend/thread-snippet/0003-existing-sidebar-tests-expect-full-titles.patch) | Updates the official sidebar tests for full titles. |

## Maintaining a feature

1. Check upstream Ideas and link the relevant discussion in the feature README. Once a nightly ships the change, retire the feature: delete its folder, its rows here and in the README, and its fork branch.
2. To hear when upstream changes the code a patch replaces, whichever pull request does it, add an `upstream.json` like [this one](patches/frontend/enter-finishes-dictation/upstream.json). Each rebuild for a new version compares it with the official source. If its `link` is a pull request, the updater also checks hourly whether it was merged or closed. Each event is announced once and kept in `events.jsonl` ([format](README.md#updates-and-troubleshooting)). After reviewing a change that does not replace the patch, run `bin/upstream-check --accept <clone> <tag> <feature>`.
3. Work from a clean upstream tag. Save only the relevant diff in a numbered patch, add the feature README and update this table. The patch files are authoritative. No submodules are needed.
4. Run `bin/selected-patches` to list the available paths. Build the feature alone and with the full set using the [installer](README.md). Check the status for skipped patches.
5. To reproduce a feature in a separate upstream clone with the tag fetched, run the example below. The helper creates a local branch using a temporary index. It refuses to overwrite existing branches and never pushes. Review the diff before publishing it to your fork.

```bash
bin/feature-branch /path/to/clone v0.1.17-nightly.20261217.6347 quiet-details
```
