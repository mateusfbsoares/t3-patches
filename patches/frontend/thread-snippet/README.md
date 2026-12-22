# Thread Snippet

Shows two lines under each thread title, in **Inbox**, **Working**, **Snoozed**, **Settled**, thread groups and every hover:

```text
Live active thread count
Adding time labels to hovers
Showing how long each thread has been working, snoozed or settled.
```

- **Title:** T3 Code's own, shown in full on as many lines as it needs. This patch never rewords it. Only a card set to one fixed height, or with the title on its top or bottom line, still cuts it.
- **Details line:** the row layout's bottom line comes last, after the description, with the device name in a smaller font.
- **Subtitle (italic) and description (shown in full):** regenerated when you send a prompt, an answer ends or the thread is settled. They come from the optional [Thread Summaries](../../../services/thread-summaries) service, which uses a low-usage AI model.
- **Without that service**, or before it reaches a thread, there is no subtitle, and the description is the start of the latest message (`You:` marks a prompt). That needs no AI.
- **Time in the hovers**, right after the title in the tab previews: how long the thread has been working or waiting, how long it has been snoozed and how much is left, or how long ago it was settled.

New text appears in English in every language. The second patch covers [Sidebar Tabs](../sidebar-tabs)'s hover previews and is skipped if Sidebar Tabs is not installed. The third only adapts the official sidebar tests.

Run `./install.sh thread-snippet` from the repository root, then [activate the frontend](../../../README.md#activate-once). For the generated lines, also run `services/thread-summaries/install.sh`.

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/63356) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/thread-snippet)

**Retire when** an official nightly shows a generated subtitle or description below the thread title. Every rebuild checks `SidebarThreadRow.tsx` against [upstream.json](upstream.json).
