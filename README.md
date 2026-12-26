# t3-patches

Unofficial patches for the T3 Code desktop app. This project is independent of T3 Tools, Inc. and has no affiliation or endorsement. It distributes source patches only.

Each entry links its folder and its branch in the [fork](https://github.com/mateusfbsoares/t3code).

| Desktop frontend | What changes |
| --- | --- |
| [Alternate Send Modifiers](patches/frontend/alternate-send-modifiers) · [branch](https://github.com/mateusfbsoares/t3code/tree/alternate-send-modifiers) | Only show and trigger the alternate send action (Queue/Steer) when the held modifiers match your `composer.sendAlternate` shortcut (e.g. Ctrl+Shift instead of Ctrl alone). |
| [Anchor Prompt on Reply](patches/frontend/anchor-prompt-on-reply) · [branch](https://github.com/mateusfbsoares/t3code/tree/anchor-prompt-on-reply) | Keep your latest prompt near the top while a response streams and after it finishes, without following the tail to the bottom. |
| [Composer No Spellcheck](patches/frontend/composer-no-spellcheck) · [branch](https://github.com/mateusfbsoares/t3code/tree/composer-no-spellcheck) | Turns off the red spelling underlines in the composer. |
| [Citation Hover Preview](patches/frontend/citation-hover-preview) · [branch](https://github.com/mateusfbsoares/t3code/tree/citation-hover-preview) | Hover a citation in the composer to highlight its passage with your comment beside it, or see both in a card at the top or bottom of the chat when it is out of view. |
| [Composer UI Context](patches/frontend/composer-ui-context) · [branch](https://github.com/mateusfbsoares/t3code/tree/composer-ui-context) | Record the mouse hover trail, pointer gestures (circling, waving, pausing on a spot) and T3 Code UI events from the first keystroke or dictation start until send, and save them per thread in `~/.t3/ui-context` through the [UI Context service](services/ui-context), outside the message, for agents to read when a prompt says "this". |
| [Dictation Cites Selection](patches/frontend/dictation-cites-selection) · [branch](https://github.com/mateusfbsoares/t3code/tree/dictation-cites-selection) | Select text in a reply and press the dictation shortcut. Its citation comment opens and records what you say. |
| [Dictation Recovery](patches/frontend/dictation-recovery) · [branch](https://github.com/mateusfbsoares/t3code/tree/dictation-recovery) | Continue a dictation after closing, reloading or crashing mid-recording: the text comes back and recording resumes by itself, or only when you ask. |
| [Enter Finishes Dictation](patches/frontend/enter-finishes-dictation) · [branch](https://github.com/mateusfbsoares/t3code/tree/enter-finishes-dictation) | Press Enter while dictating to write the text without sending. Ctrl+Enter sends it, and Ctrl+Shift+Enter queues it. |
| [Escape Leaves Thread](patches/frontend/escape-leaves-thread) · [branch](https://github.com/mateusfbsoares/t3code/tree/escape-leaves-thread) | Press Esc in a thread to leave it for a new thread with No project. It never stops a working thread; the Stop button still does. |
| [Exact Scroll Position](patches/frontend/exact-scroll-position) · [branch](https://github.com/mateusfbsoares/t3code/tree/exact-scroll-position) | Reopens threads exactly where you left them after a reload or restart, and stops replaying a quote when you come back to its thread. |
| [Keep Citation Comment Open](patches/frontend/zzz-keep-citation-comment-open) · [branch](https://github.com/mateusfbsoares/t3code/tree/zzz-keep-citation-comment-open) | A citation comment that was open when T3 Code reloaded opens again with the text you were writing. |
| [Last Turn Button](patches/frontend/last-turn-button) · [branch](https://github.com/mateusfbsoares/t3code/tree/last-turn-button) | The up arrow above the minimap pins your latest prompt, then steps back one prompt per click. Requires Anchor Prompt on Reply. |
| [Link Hints](patches/frontend/link-hints) | Press Alt+F for Vimium-style yellow letter marks on everything clickable, type a mark to click it, or cancel with Escape. |
| [Linux Swipe Navigation](patches/frontend/linux-swipe-navigation) · [branch](https://github.com/mateusfbsoares/t3code/tree/linux-swipe-navigation) | Swipe two fingers on the touchpad to go back or forward, like in Firefox, with an arrow that follows your fingers and turns blue when letting go will navigate. |
| [Message Timestamps](patches/frontend/message-timestamps) · [branch](https://github.com/mateusfbsoares/t3code/tree/message-timestamps) | Show the time on prompts and completed replies without hovering. Reveal actions on hover or keyboard focus. |
| [Model Picker Motions](patches/frontend/model-picker-motions) · [branch](https://github.com/mateusfbsoares/t3code/tree/model-picker-motions) | Move through the model picker's list (Favorites or the chosen provider) with Ctrl+Shift+J and Ctrl+Shift+K while typing in its search box, then pick with Enter. |
| [New Thread Button](patches/frontend/z-new-thread-button) · [branch](https://github.com/mateusfbsoares/t3code/tree/z-new-thread-button) | Projects and New thread (Ctrl+N, no project) sit in the sidebar header beside the history arrows, replacing its second row of buttons. Applies on top of all patches. |
| [Note With Answer](patches/frontend/note-with-answer) · [branch](https://github.com/mateusfbsoares/t3code/tree/note-with-answer) | Write a note that is sent along with the option you choose when an agent asks a question. Picking an option waits for Enter or Submit. |
| [Notification History](patches/frontend/z-notification-history) · [branch](https://github.com/mateusfbsoares/t3code/tree/z-notification-history) | Hover the clock button in the header to see your 10 latest notifications and open their threads, even with no notice showing. Requires Thread Notices in Header. |
| [Panel Focus Shortcuts](patches/frontend/panel-focus-shortcuts) · [branch](https://github.com/mateusfbsoares/t3code/tree/panel-focus-shortcuts) | Jump to the main chat (Ctrl+Shift+H) or side panel (Ctrl+Shift+L). Ctrl+Tab cycles right-panel tabs while focus is in that panel, and switches threads from the main chat while the thread list shows. |
| [Pause Media While Dictating](patches/frontend/pause-media-while-dictating) · [branch](https://github.com/mateusfbsoares/t3code/tree/pause-media-while-dictating) | Music or video playing on Linux pauses while you dictate and resumes when you stop, through the [Media Pause service](services/media-pause). Players you changed in between are left alone. |
| [Persistent Navigation History](patches/frontend/persistent-navigation-history) · [branch](https://github.com/mateusfbsoares/t3code/tree/persistent-navigation-history) | Keep up to 15 thread visits and resume Back and Forward where you left off after a restart. |
| [Now Threads](patches/frontend/zzzz-now-threads) · [branch](https://github.com/mateusfbsoares/t3code/tree/zzzz-now-threads) | Time-sensitive threads show as tinted countdown tabs beside the provider usage rows, added by agents through the [Now Threads service](services/now-threads) or by right-click. Also shows urgent items from the local Desk Inbox with an inbox icon. Requires Pinned Thread Tabs and Response Usage. |
| [Pinned Thread Tabs](patches/frontend/pinned-thread-tabs) · [branch](https://github.com/mateusfbsoares/t3code/tree/pinned-thread-tabs) | Right-click any thread to pin it as a quick-access tab beside the back and forward arrows. Settling the thread unpins it automatically. |
| [Pop-out Window List](patches/frontend/popout-window-list) · [branch](https://github.com/mateusfbsoares/t3code/tree/popout-window-list) | See which threads are open in their own windows at the top of the sidebar, and click one to bring it forward. |
| [Quiet Details](patches/frontend/quiet-details) · [branch](https://github.com/mateusfbsoares/t3code/tree/quiet-details) | Start new threads with details closed. Keep typing in the composer when opening details. |
| [Quote File Previews](patches/frontend/quote-file-previews) · [branch](https://github.com/mateusfbsoares/t3code/tree/quote-file-previews) | Quote selected text from rendered sidebar previews, including page numbers for PDFs. |
| [Read Aloud Language Voices](patches/frontend/read-aloud-language-voices) · [branch](https://github.com/mateusfbsoares/t3code/tree/read-aloud-language-voices) | Replies are read with the Kokoro voice for their language: pf_dora for Portuguese, af_heart for English. |
| [Read From Here Shortcut](patches/frontend/read-from-here-shortcut) · [branch](https://github.com/mateusfbsoares/t3code/tree/read-from-here-shortcut) | Press Ctrl+Shift+R to read a reply aloud from the selection, or from the word closest to the mouse. Esc stops, and F5 reloads the app instead. |
| [Rendered File Links](patches/frontend/rendered-file-links) · [branch](https://github.com/mateusfbsoares/t3code/tree/rendered-file-links) | Clicking a link to a line, or a file quote in a sent message, opens the file rendered with that part tinted, instead of in source. Works for Markdown, CSV and TSV tables, and PDFs. |
| [Response Usage](patches/frontend/response-usage) · [branch](https://github.com/mateusfbsoares/t3code/tree/response-usage) | Show what Codex, Claude and Antigravity have left right now, when it resets and whether you are on pace, also before starting a chat, and which responses used a lot. Click a provider to move every active thread to it, except the ones you locked. |
| [Restore Thread Windows](patches/frontend/restore-thread-windows) · [branch](https://github.com/mateusfbsoares/t3code/tree/restore-thread-windows) | Threads you had open in their own windows open again, maximized or at the same size, when the app restarts. |
| [Scroll Keys](patches/frontend/scroll-keys) · [branch](https://github.com/mateusfbsoares/t3code/tree/scroll-keys) | Scroll the focused chat, main or side, with Ctrl+Shift+J and Ctrl+Shift+K instead of the touchpad or mouse wheel. |
| [Selection Actions in Header](patches/frontend/selection-actions-in-header) · [branch](https://github.com/mateusfbsoares/t3code/tree/selection-actions-in-header) | Selecting text no longer opens a toolbar over it. Cite, Ask in side chat and Read from here appear beside the thread title. |
| [Settle Only Key](patches/frontend/settle-only-key) · [branch](https://github.com/mateusfbsoares/t3code/tree/settle-only-key) | The settle key never un-settles. On a settled thread it opens an active one. |
| [Undo Settle Opens Thread](patches/frontend/undo-settle-opens-thread) · [branch](https://github.com/mateusfbsoares/t3code/tree/undo-settle-opens-thread) | Ctrl+Z undoes settle, snooze, unpin, archive and discard at any time until reload, reopening only what was open. |
| [Shift Hover Select](patches/frontend/shift-hover-select) · [branch](https://github.com/mateusfbsoares/t3code/tree/shift-hover-select) | Highlight text by moving the mouse with Shift held, without clicking. |
| [Shift to Cite](patches/frontend/shift-to-cite) · [branch](https://github.com/mateusfbsoares/t3code/tree/shift-to-cite) | Start citing immediately when releasing Shift after Shift Hover Select or Shift Tap Select, or cite in a side chat if Ctrl is held or tapped together (even delayed). |
| [Close Side Chat After Add](patches/frontend/close-side-chat-after-add) · [branch](https://github.com/mateusfbsoares/t3code/tree/close-side-chat-after-add) | **Add to chat** adds the side chat to the main thread’s draft and closes it. |
| [Side Chat Focus](patches/frontend/side-chat-focus) · [branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-focus) | Show with a line whether the main thread or the side chat gets your shortcuts. |
| [Side Chats in Pop-outs](patches/frontend/side-chat-popouts) · [branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-popouts) | Start and use side chats in a thread's pop-out window instead of only in the main window. |
| [Side Chat Return](patches/frontend/side-chat-return) · [branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-return) | Come back to a thread with focus still in its side chat, also after a restart or if you were only reading it. |
| [Side Chat Settle](patches/frontend/side-chat-settle) · [branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-settle) | Settle a side chat with the same key that settles threads. |
| [Side Chat Shortcut](patches/frontend/side-chat-shortcut) · [branch](https://github.com/mateusfbsoares/t3code/tree/side-chat-shortcut) | Press Ctrl+Alt+C to ask about the selected text in a side chat. |
| [Side Chats from Side Chats](patches/frontend/side-chats-from-side-chats) · [branch](https://github.com/mateusfbsoares/t3code/tree/side-chats-from-side-chats) | Type `/side` or `/btw` inside a side chat to start another side chat of the same main thread. Requires Side Chats in Pop-outs. |
| [Sidebar Tabs](patches/frontend/sidebar-tabs) · [branch](https://github.com/mateusfbsoares/t3code/tree/sidebar-tabs) | Inbox, Working, Snoozed, Archived and Settled as tabs above the thread list, with live counts. |
| [Group Hover Preview](patches/frontend/zz-group-hover-preview) · [branch](https://github.com/mateusfbsoares/t3code/tree/zz-group-hover-preview) | Hover a thread group heading to see its threads beside it. Requires Thread Subgroups and the sidebar preview patches. |
| [No Preview Under Pickers](patches/frontend/zz-close-preview-under-picker) · [branch](https://github.com/mateusfbsoares/t3code/tree/zz-close-preview-under-picker) | The thread preview no longer overlaps the snooze or model picker in sidebar popups. |
| [Snoozed Order](patches/frontend/snoozed-order) · [branch](https://github.com/mateusfbsoares/t3code/tree/snoozed-order) | Order snoozed threads closest-wake on top, indefinite on the bottom, with ties sorted most recently snoozed first. |
| [Thread Highlights](patches/frontend/thread-highlights) · [branch](https://github.com/mateusfbsoares/t3code/tree/thread-highlights) | Highlight any text in a thread with pastel yellow (hold or tap Shift+Alt), attach inline margin comments with faint connecting lines (or a compact hover icon in narrow views), and list every highlight and standalone thread note behind a tab under the header. |
| [Thread Notices in Header](patches/frontend/thread-notices-in-header) · [branch](https://github.com/mateusfbsoares/t3code/tree/thread-notices-in-header) | "Thread completed" and other thread notices show as a pill that fills the empty part of the header beside the thread title, instead of a toast over the window. A **Settled** label marks threads that are already settled. Click it to open the thread. |
| [Thread Placeholders](patches/frontend/thread-placeholders) · [branch](https://github.com/mateusfbsoares/t3code/tree/thread-placeholders) | Hide threads titled only `pin` or `📌` and exclude them from sidebar counts while keeping their group headings. |
| [Thread Snippet](patches/frontend/thread-snippet) · [branch](https://github.com/mateusfbsoares/t3code/tree/thread-snippet) | Replace each thread title with a live generated title and show its description below, or fall back to T3 Code's title and the latest message without the [service that writes them](services/thread-summaries). Hovers show previous titles and how long a thread has been working, snoozed or settled. |
| [Thread Snooze Hover](patches/frontend/thread-snooze-hover) · [branch](https://github.com/mateusfbsoares/t3code/tree/thread-snooze-hover) | Hover a snoozed thread's remaining time in the sidebar or tab hover preview to open a right-side picker and change its snooze duration in one click. |
| [Thread Stash](patches/frontend/thread-stash) · [branch](https://github.com/mateusfbsoares/t3code/tree/thread-stash) | Splits the prompt stash into a thread-specific private stash (`Ctrl+S`) and a global stash (`Ctrl+Shift+S`), always opens the stash on an empty composer, navigates entries with `Ctrl+Shift+J`/`K`, shows a top modal with clickable source thread names and `Ctrl+Shift+M` comments, and uses `Ctrl+Shift+M` outside the stash to add a thread note. |
| [Usage Limit Failover](patches/frontend/usage-limit-failover) · [branch](https://github.com/mateusfbsoares/t3code/tree/usage-limit-failover) | When a thread stops at a usage limit, it continues on your Default Model if that one still has limit left, except in threads you locked. Requires Response Usage. |
| [Visible Thread Model](patches/frontend/visible-thread-model) · [branch](https://github.com/mateusfbsoares/t3code/tree/visible-thread-model) | Show each thread's provider icon, model name and effort (Light, Medium, High…) in sidebar thread cards and in the Sidebar Tabs hover previews (current or last used), and the effort wherever else a thread's model is named. |
| [Thread Notes Count](patches/frontend/visible-thread-notes) · [branch](https://github.com/mateusfbsoares/t3code/tree/visible-thread-notes) | Thread cards show a comment icon and count beside the model name when the thread has highlights or notes, and hovering it lists them beside the card. Requires Thread Highlights and Visible Thread Model. |
| [Sidebar Thread Model Picker](patches/frontend/workspace-thread-model-picker) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-thread-model-picker) | Left-click a thread's model label in sidebar rows or tab hover previews (all tabs) to open the composer model and effort picker with the same keybinds without opening the thread, and toggle the thread's provider lock from the lock icon beside it. |
| [Working Side Chats](patches/frontend/working-side-chats) · [branch](https://github.com/mateusfbsoares/t3code/tree/working-side-chats) | A thread stays in the Working tab while its side chats run, with each running side chat listed under it by title. Click one to open it. Requires Sidebar Tabs. |
| [Working Time Without Idle](patches/frontend/working-time-without-idle) · [branch](https://github.com/mateusfbsoares/t3code/tree/working-time-without-idle) | Working and Waiting times in the sidebar count only time the computer was awake, with sleep and closed-app time shown beside them as idle. |
| [Thread Subgroups](patches/frontend/workspace-thread-subgroups) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-thread-subgroups) | Split a thread group into collapsible subgroups. Other devices, mobile included, still see one flat group. Requires Tidy Collapsed Groups and Working Side Chats. |
| [Finished Threads Hover & Acknowledgement](patches/frontend/workspace-unread-done-ack) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-unread-done-ack) | Hover a collapsed group or subgroup's green check to see its finished threads and acknowledge them individually or all at once without opening them, and acknowledge individual finished thread rows directly. |
| [Waiting Group in Inbox](patches/frontend/workspace-waiting-group-in-inbox) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-waiting-group-in-inbox) | Threads in a group named Waiting trigger to continue show under it in Inbox while they wait, not only in the Working tab. Requires Sidebar Tabs, Working Side Chats and Thread Subgroups. |
| [Locate Thread in Sidebar](patches/frontend/workspace-z-locate-thread) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-locate-thread) | A header button to the left of Snooze shows where the open thread is in the sidebar, opening groups and subgroups and scrolling only if needed; clicking it again restores the previous sidebar state. Requires Sidebar Tabs, Thread Subgroups and Thread Title Actions. |
| [Navigation History List](patches/frontend/workspace-z-navigation-history-list) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-navigation-history-list) | Pick a place in the navigation history with Shift shortcuts: keep holding Shift to see it in a wide panel, and release to open the highlighted thread. Requires Thread Snippet and Visible Thread Model. |
| [Promote Side Chat](patches/frontend/workspace-z-promote-side-chat) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-promote-side-chat) | Move a side chat into its own thread, also while it and its main thread are working. Kept on this device, and deleting or archiving the original thread asks first. |
| [Thread Path](patches/frontend/workspace-z-thread-path) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-thread-path) | See a thread's group and subgroup above its title in the chat header, in its sidebar hover card, and below the sidebar tabs for the hovered or open thread. Requires Sidebar Tabs, Thread Subgroups and Locate Thread in Sidebar. |
| [Title Without Arrow](patches/frontend/z-title-without-chevron) · [branch](https://github.com/mateusfbsoares/t3code/tree/z-title-without-chevron) | No arrow or empty gap beside the open thread's title, whose card closes as soon as you leave it. |
| [No Hover Delays](patches/frontend/z-zero-hover-delays) · [branch](https://github.com/mateusfbsoares/t3code/tree/z-zero-hover-delays) | Everything shown on hover appears and vanishes at once. |
| [Patch Watch](patches/frontend/patch-watch) · [branch](https://github.com/mateusfbsoares/t3code/tree/patch-watch) | Send the app's errors to a local log so the [Patch Watch service](services/patch-watch) notices a broken patch. Nothing changes on screen. |
| [Shift Tap Select](patches/frontend/shift-tap-select) · [branch](https://github.com/mateusfbsoares/t3code/tree/shift-tap-select) | Tap Shift to select the line or block closest to the mouse. |
| [Thread Title Actions](patches/frontend/thread-title-actions) · [branch](https://github.com/mateusfbsoares/t3code/tree/thread-title-actions) | Snooze, Archive and Settle beside the open thread's title. |
| [Tidy Collapsed Groups](patches/frontend/tidy-collapsed-groups) · [branch](https://github.com/mateusfbsoares/t3code/tree/tidy-collapsed-groups) | Collapsing a sidebar group hides the open thread too and tints the heading. |
| [Usage Row Threads](patches/frontend/workspace-z-usage-row-threads) · [branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-usage-row-threads) | Each usage row counts its working and inbox threads. Requires Response Usage and Sidebar Tabs. |
| [Sidebar Thread Hover Preview](patches/frontend/z-sidebar-thread-hover-preview) · [branch](https://github.com/mateusfbsoares/t3code/tree/z-sidebar-thread-hover-preview) | Hover a thread in the sidebar or a tab popup to see its details and conversation beside it. |
| [Thread Preview Layout](patches/frontend/zzz-thread-preview-layout) · [branch](https://github.com/mateusfbsoares/t3code/tree/zzz-thread-preview-layout) | The hover preview uses the open thread's timeline and composer with smaller type. Previous titles sit beside the current title. |

| Server (the installer does not apply these) | What changes |
| --- | --- |
| [Promote Side Chat](patches/server/promote-side-chat) · [branch](https://github.com/mateusfbsoares/t3code/tree/feat/promote-side-chat) | Move a side chat into its own thread on the server, so every device sees it. Runs only from a build of the branch. |

The Linux patcher builds a custom frontend from the [upstream source](https://github.com/pingdotgg/t3code) at the installed desktop version. It reapplies your selection after desktop updates. It leaves the bundled app intact. [Patch catalog and maintenance](PATCHES.md) · [MIT license](LICENSE)

**Review before installing.** A custom frontend has access to your conversations, connected environments and command execution. Read the [scripts](bin), patches and [custom frontend documentation](https://github.com/pingdotgg/t3code/blob/main/docs/user/custom-frontends.md). Git and pnpm download source and dependencies. Package installation can execute code. No prebuilt frontend is supplied.

## Install on Linux

Use Bash, Git, Node.js, pnpm (or Corepack), Python 3, flock and sha256sum (or shasum). Automatic rebuilds require systemd user services. The deployment filesystem must support Linux renameat2 directory exchange. Browser tests need the Chromium version pinned by the upstream lockfile. After dependencies are installed, run `pnpm exec playwright install chromium` in the disposable checkout’s `apps/web` if the browser is missing. Use the Node and pnpm versions pinned by the installed upstream tag. The [tested nightly](https://github.com/pingdotgg/t3code/tree/v0.1.17-nightly.20261217.6347) specifies Node 26.14.0 and pnpm 12.26.0. Other versions may need patch updates.

Keep this checkout in place. Start the desktop app once so the patcher can detect its version. Pick one install command.

```bash
git clone https://github.com/mateusfbsoares/t3-patches.git
cd t3-patches
./install.sh                     # all patches
```

To change the selection, rerun the installer with one or more feature names or individual paths. Each invocation replaces the previous selection.

```bash
./install.sh quiet-details
./install.sh quote-file-previews
./install.sh quiet-details/0001-thread-details-closed-by-default.patch
```

For a one-time build without installing services, put `--manual` first. This leaves existing services alone. Run `bin/t3code-custom-ui-update` after each desktop update in manual mode.

## Activate once

In the desktop app, choose **View → Use Custom Frontend…** and select the folder printed by the installer (normally `~/.local/share/t3code-custom-ui/frontend`). Subsequent rebuilds update that same folder and the app reloads it.

**Optional Linux AppImage shortcut** (requires jq and pgrep). Run this while the app is open, then fully quit T3 Code.

```bash
systemd-run --user --collect "$PWD/bin/t3code-custom-ui-activate"
```

The helper waits for exit, backs up `~/.t3/userdata/desktop-settings.json` to a sibling `.bak`, sets the frontend directory and reopens the detected AppImage. If detection fails, reopen it yourself. Append `--off` to restore the bundled frontend. The installer never quits the app.

## Updates and troubleshooting

- User units under `$XDG_CONFIG_HOME/systemd/user` (default `~/.config/systemd/user`) watch the desktop runtime file and retry two minutes after startup and hourly. They reuse the local patches. Review and pull patch updates yourself, then run `systemctl --user start t3code-custom-ui.service`.
- Under `$XDG_DATA_HOME/t3code-custom-ui` (default `~/.local/share/t3code-custom-ui`), see `selection`, `status`, `install.log` and `build.log`. The updater resets the disposable `src` checkout and replaces files in `frontend`. Keep your edits elsewhere.
- A second hourly unit builds and tests the patches for the next T3 Code version in `next`, before you install it with T3 Code's own update button. Right after the app updates, that prepared build goes live, so the patches are there from the first launch. If they do not pass, the unit says so and you can wait to update. It waits while `patches`, `bin` or `tests` have uncommitted changes. Patches updated for that version may stop fitting the installed one. Then `status` says `waiting` and the last working frontend stays until you update.
- The updater requires every selected patch to apply. It installs with the frozen lockfile, checks the web TypeScript project, runs every official test file the patches touch and the added composer checks, headless and with the fake connection, then builds. A failure leaves the served files alone. See `status`, `semantic.log`, `tests.log`, `tests-unit.json`, `tests-browser.json` and `build.log`. Retry with `bin/t3code-custom-ui-update --force`.
- `deployment.json` identifies the active and previous validated releases, including the upstream revision, patch and validation fingerprint, results and activation time. A failed attempt in `status` does not certify the running build. Pre-validation installations have no certified rollback until two successful deployments.
- The updater logs retries and automatic repairs silently. Linked pull request outcomes and unresolved blockers go to `events.jsonl` for an inbox. Without optional thread integration, inspect that file and `upstream.json` for changes. No desktop alerts are sent by the updater.
- For T3 threads, create `autofix` in the state directory with `project=<T3 project id or path>` and optionally `model=<provider instance id>/<model slug>`. Automatic repair handles changed official code in the same thread as a failed build (up to two repair attempts per version). Successful builds batch changed features for review. Routine reviews should settle silently. Decisions and meaningful acknowledgements stay open in T3. Failed thread delivery retries on subsequent runs. The build checks themselves require no AI.
- If version detection fails, open the desktop app or check `t3 --version`. Reinstall after moving the checkout or changing Node locations.

## Rollback and migration

Run `bin/t3code-custom-ui-update --rollback` to restore the preceding validated build for the installed version. This holds automatic replacement for that version until a successful `--force` build. If the versions differ or no valid backup exists, choose **View → Restore Bundled Frontend**. The updater never restarts the desktop or changes your frontend preference.

The updater stages a complete directory, retains the previous page’s lazy assets for one switch and exchanges directories atomically. The desktop watches the parent and checks the new index timestamp. Keep `validated/` and the deployment record together. Run `python3 tests/release.py` to exercise switching, failed candidates, old chunk access, incompatible versions and rollback without touching your installation. Run `node tests/reload.mjs <path-to-apps-web>` to exercise lazy imports and reloads in headless Chromium with the upstream Playwright dependency.

Choose **View → Restore Bundled Frontend** first. Run `./uninstall.sh` to remove the user units or `./uninstall.sh --purge` to also remove the dedicated build directory. For a manual-only install use `./uninstall.sh --manual --purge`.

Moving from [quiet-details](https://github.com/mateusfbsoares/quiet-details)? Restore the bundled frontend, run the **old checkout's** uninstall script, then install here with `./install.sh quiet-details` and activate the new folder.

---

> Written by GPT-6.3 Astra (Codex, in T3 Code) on behalf of mateusfbsoares.
