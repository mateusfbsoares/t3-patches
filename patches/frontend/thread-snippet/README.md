# Thread Snippet

Replaces each thread's stale title with a live generated title and description, in **Inbox**, **Working**, **Snoozed**, **Archived**, **Settled**, thread groups, every hover, the chat header, the composer's `@` picker, thread chips and the command palette:

```text
Thread hovers > Time labels
Showing how long each thread has been working, snoozed or settled.
```

- **Title and description (shown in full):** regenerated when you send a prompt, an answer ends or the thread is settled. The title keeps the main topic and adds a distinct current focus after `>` when useful. The labels come from the optional [Thread Summaries](../../../services/thread-summaries) service, which uses a low-usage AI model. The title wraps onto as many lines as it needs; only a card set to one fixed height, or with the title on its top or bottom line, still cuts it. On hover, a row that shares the title's line with its buttons (grouped, settled and snoozed rows) cuts the title at the lines it already had, so nothing below it moves.
- **Previous titles:** the sidebar and chat header hover cards wrap every title in full. Long histories scroll within the available window height. The history includes local T3 Code titles from the event log and each generated title saved by the service from this patch onward.
- **Ctrl+K search** uses the local service to match current and earlier titles and descriptions, the two latest prompts, the two latest completed replies and the reply being written. Matching threads appear once, newest conversation activity first, including older settled threads. Type words in any order, even across fields, or quote a phrase to keep its words together. A matching excerpt appears when the title alone does not explain the hit. Enter on a message match opens the thread at that message. Moving through results pauses live updates until the query changes. The usual deeper message search is still available below.
- **Ctrl+K status:** each thread row shows its status (**Working**, unread **Completed**, **Awaiting Input**, **Settled**, **Snoozed**) on the trailing side beside the timestamp. A row with no shelf label is in the inbox or pinned. Archived threads are not part of Ctrl+K search.
- **Ctrl+K side chats:** side chats show up independently in Ctrl+K search results (including history search) with a double-bubble icon and open in their parent thread's right panel.
- **Ctrl+K unified recency & preview:** merges thread and message matches into one recency-ordered list, expands the palette with a live right-hand thread preview scrolled to the matched prompt + reply, shows the user prompt above a pale `Agent:` excerpt, and supports `Ctrl+Shift+J`/`K` navigation.
- **Side chat generated titles & parent context:** uses generated titles across sidebar working side chats, right-panel tabs, side chat panes, and relationships popovers, with inline rename and anchor controls, and displays the main thread title alongside side chat titles unless popped out.
- **Manual rename lock:** renaming a thread manually—or clicking the discreet anchor button right after its title in the sidebar—keeps that title permanently everywhere (sidebar, hovers, chat header, pop-out window list, `@` picker, thread chips and command palette) while still keeping its generated description live. Click the anchor again, or right-click the thread (or open the header title menu) and choose **Resume generated title** (or **Regenerate title**), to return to live generated titles.
- **Details line:** the row layout's bottom line comes last, after the description, with the device name in a smaller font.
- **Without that service**, or before it reaches a thread, rows keep T3 Code's own title, and the description is the start of the latest message (`You:` marks a prompt). That needs no AI.
- **Time in the hovers**, right after the title in the tab previews: how long the thread has been working or waiting, how long it has been snoozed and how much is left, or how long ago it was settled.

New text appears in English in every language. The second patch covers [Sidebar Tabs](../sidebar-tabs)'s hover previews and is skipped if Sidebar Tabs is not installed. The third only adapts the official sidebar tests. The fourth covers [Pop-out Window List](../popout-window-list) and is skipped if that is not installed. The fifth uses the generated lines in the Sidebar Tabs **Archived** list. The sixth cuts a row's title on hover instead of letting it wrap again. The seventh gives the `@` picker and thread chips the same generated title, updated as it changes, so a thread is referenced by the name the sidebar shows. The eighth does the same in the command palette. The ninth keeps manually renamed thread titles locked until you choose **Resume generated title** (or **Regenerate title**), while keeping the generated description live. The tenth adds a discreet anchor button right after each sidebar thread title (even when truncated) to lock or unlock its title in one click.

Run `./install.sh thread-snippet` from the repository root, then [activate the frontend](../../../README.md#activate-once). For the generated lines, also run `services/thread-summaries/install.sh`.

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/63356) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/thread-snippet)

**Retire when** an official nightly replaces the thread title with a live generated title and description. Every rebuild checks `SidebarThreadRow.tsx` against [upstream.json](upstream.json).
