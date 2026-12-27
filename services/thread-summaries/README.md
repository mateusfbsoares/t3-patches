# Thread Summaries

A small local service that writes a fresh title and description for [Thread Snippet](../../patches/frontend/thread-snippet) to show on every thread:

- **Title:** the thread's main topic, followed by `>` and the current focus when it adds useful context. At least three subsequent user prompts are needed before the model can move the title to a sustained new topic.
- **Description:** one sentence on what is being done, was just done, or how the thread ended.
- **Title history:** reads earlier native titles from T3 Code's local event log and keeps each generated title change on disk. Older versions saved only the latest generated title. Backfilling native titles and saving generated titles require no extra model calls.

It never edits T3 Code's database. Without this service, rows keep T3 Code's own title and show the start of the latest message underneath instead.

**This one uses AI.** Each time you send a prompt, an answer ends or a thread is settled, it sends the thread's title, the previous generated topic and focus, its last four prompts and the latest answer, all shortened, to the provider you choose, through that provider's own command-line tool and your existing login. That applies to every thread, including ones that ran on another provider. Nothing else in this repository calls a model.

## Ctrl+K search

While the service runs, a separate read-only loop checks the database version every second and queries recent messages when it changes, including streamed text. Search works locally during model calls and retries. It uses the latest two human prompts and the final replies from the two most recent answered runs, plus visible text from the active run. It also keeps each distinct description starting with the one already on disk. Earlier overwritten descriptions are unavailable.

The desktop reads two owner-only files in the custom frontend folder while the palette is open. `thread-search-base.json` contains the searchable titles, descriptions and recent message text. `thread-search.json` contains changed rows so a streaming update only rewrites a small file. Removing a thread from search rebuilds the base. Uninstalling removes both files. Search queries and indexing require no model calls.

## Use

Needs Linux with systemd, Python 3 and a signed-in `claude` or `codex` command.

```bash
./thread-summaries --dry-run   # list the threads it would write, without calling a model
./install.sh                   # start it, now and at every login
./uninstall.sh                 # stop it and delete what it wrote
```

The first run fills in existing threads, open ones first. To see it working, run `journalctl --user -fu t3code-thread-summaries.service`. The log has thread ids and costs, never their text.

## Choose the model

The default is Claude Haiku 5.5 at low effort. In a first run of 24 threads it averaged about $0.0008 per update at API prices; on a subscription it counts toward your plan's limits instead. To change it, create `~/.config/t3code-thread-summaries/config.json`:

```json
{ "provider": "claude", "model": "claude-opus-5-5", "effort": "low" }
```

```json
{ "provider": "codex", "model": "gpt-6.2-sol", "effort": "low" }
```

All options go in the same file, and changes apply from the next update. In one small test, Opus 5.5 cost about 30 times as much as Haiku 5.5, and Codex read about 22,000 tokens per update, most of it its own and your global instructions. To help it recognize names that dictation gets wrong, list them in `names`, which replaces the default list:

```json
{ "names": ["T3 Code", "Claude", "Codex", "My Project"] }
```

`settledBackfill` (default 300) is how many of the latest settled threads get their first summary.

## How it works

1. Every two seconds it checks T3 Code's local database through a reused read-only connection, updating only threads touched by new events and falling back to a full scan on projection rewrites, database replacements or cross-thread changes. After the queue is drained, it skips scans until the database or configuration changes.
2. When a thread's last prompt, last finished answer or settled state changed, it closes the read transaction before asking the model for both lines. The model gets no tools, and its session is not saved.
3. It writes `thread-summaries.json` and a tiny content-hash `thread-summaries.version` file into the custom frontend folder, readable only by you, skipping unchanged writes and updating the version file only after the JSON file is in place. No port is opened.

If a call fails, for example at a usage limit, the old lines stay and it tries again after 1, 5, 15 and then 60 minutes. Only threads of this computer's T3 Code get summaries, and only in the desktop app; other connected machines and the phone do not show them. A T3 Code update that changes its database can stop the service from working until it is adapted.
