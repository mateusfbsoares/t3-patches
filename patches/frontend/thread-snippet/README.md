# Thread Snippet

Shows a single-line deterministic snippet of the latest user prompt or assistant reply right below the thread title across **Inbox**, **Working**, **Snoozed**, and **Settled** (including grouped/outline rows), and in thread hover cards and tab hover previews.

- **Updates automatically** whenever a thread's activity timestamp changes (when you send a prompt, receive an answer, or settle a thread).
- **Deterministic only (no AI):** strips Markdown formatting and collapses whitespace into one truncated line. User prompts are prefixed with `You:`.
- **Lightweight:** caches recent snippets in `localStorage` so they appear immediately on reload, and throttles background reads to two threads at a time.

New text (`You:`) appears in English in every language. The second patch adds snippets to [Sidebar Tabs](../sidebar-tabs)'s hover previews and is safely skipped if Sidebar Tabs is not installed.

Run `./install.sh thread-snippet` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly adds a built-in context refresher or latest-message preview below the thread title (tracked in upstream discussion [#63356](https://github.com/pingdotgg/t3code/discussions/63356)). Every rebuild checks `SidebarThreadRow.tsx` against [upstream.json](upstream.json).
