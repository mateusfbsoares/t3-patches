# Working Time Without Idle

The sidebar's **Working** and **Waiting** times count only the time this computer was awake with T3 Code open. Time spent asleep, switched off or with the app closed shows separately as idle:

```text
Working 1h 8m · 8h 28m idle
```

The hover cards spell it out: "Working for 1h 8m, plus 8h 28m idle (computer asleep or app closed)". The idle part is left out while it is under a minute.

- **How it knows, without AI:** every T3 Code window writes an "awake" mark to its local storage every 15 seconds. A gap of more than a minute between two marks is saved as idle, and a gap still open when the computer wakes counts at once. Spans older than 14 days are dropped. If the storage can't be read or written, nothing is subtracted.
- **Only the local environment.** A remote environment keeps working while this computer sleeps, so its times stay as they are.
- **Starts counting when installed.** Sleep before that is not known, so it is not subtracted.

The first patch changes the times in the thread rows. The second covers the hovers from [Thread Snippet](../thread-snippet) and [Sidebar Tabs](../sidebar-tabs), and needs both. Without them, install only the first: `./install.sh working-time-without-idle/0001-subtract-sleep-and-closed-app-from-local-durations.patch`.

Run `./install.sh working-time-without-idle` from the repository root, then [activate the frontend](../../../README.md#activate-once).

No upstream idea yet.

**Retire when** an official nightly leaves sleep out of these durations. Every rebuild checks the duration label in `SidebarThreadRow.tsx` against [upstream.json](upstream.json).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/working-time-without-idle)
