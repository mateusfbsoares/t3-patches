# UI Context

A small local service that saves what [Composer UI Context](../../patches/frontend/composer-ui-context) records for each prompt, so any agent can read it from one place when it needs to:

```
~/.t3/ui-context/<thread id>.txt
```

Each file holds the last 5 prompts of one thread, newest first. Every entry has the time it was sent, the first 200 characters of the prompt, and the recorded hovers, pointer gestures, clicks, opened popovers and dictation. An agent matches the prompt opening to find its own entry. If none matches, nothing was recorded for that prompt. Files of threads untouched for 14 days are deleted.

**No AI is involved.** The patched frontend sends the context to this service when you press send, and the service writes the file. Nothing is added to the message itself.

## Use

Needs Linux with systemd and Python 3.

```bash
./install.sh     # start it, now and at every login
./uninstall.sh   # stop it and delete the saved files
```

To see it working, run `journalctl --user -fu t3code-ui-context.service`. The log has thread ids, never the context.

Agents only read the file if their instructions say so. For example: "The UI context of each prompt is in `~/.t3/ui-context/<thread id>.txt`. Read it only when the prompt refers to something on screen without naming it."

## How it works

- It listens on `127.0.0.1:47613` only. It accepts writes that send no browser origin, which is what the desktop frontend at `t3code://app` and local programs do, and from a local Vite dev server. Web pages always send their origin, so they can't write to it.
- Files are readable only by you. Writes replace the file in one step, so a reader never sees half a file.
- If the service is down, the frontend drops the context after at most 2 seconds without holding up the message. Only this computer's desktop app writes here; the phone and other connected machines don't.
- Set `T3_UI_CONTEXT_DIR` in the unit to save somewhere else.
