# Thread Snippet

Shows a single-line deterministic snippet of the latest user prompt or assistant reply right below the thread title in sidebar cards.

- **Updates automatically** whenever a thread's activity timestamp changes (when you send a prompt or receive an answer).
- **Deterministic only (no AI):** strips Markdown formatting and collapses whitespace into one truncated line. User prompts are prefixed with `You:`.
- **Lightweight:** caches recent snippets in `localStorage` so they appear immediately on reload, and throttles background reads to two threads at a time for non-settled rows.

New text (`You:`) appears in English in every language.

Run `./install.sh thread-snippet` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly adds a built-in context refresher or latest-message preview below the thread title (tracked in upstream discussion [#63356](https://github.com/pingdotgg/t3code/discussions/63356)). Every rebuild checks `SidebarThreadRow.tsx` against [upstream.json](upstream.json).
