# Now Threads

The list behind the [Now Threads](../../patches/frontend/zzzz-now-threads) tabs lives in `~/.t3/now-threads.json`. A small local service shows it to the patched frontend.

**No AI in here.** Who is added is the judgment of whoever calls `t3-now`: you, or the agent working in that thread. Countdowns and expiry are plain clock rules.

## Use

Needs Linux with systemd and Python 3.

```bash
./install.sh     # start it, now and at every login, and add t3-now to ~/.local/bin
./uninstall.sh   # stop it and delete the list
```

| Command | What it does |
| --- | --- |
| `t3-now add --until 17:55 --reason "…"` | Add this thread (`$T3CODE_THREAD_ID`), or update its time. `--until` also takes `+15m`, `+2h` or an ISO time. |
| `t3-now remove` | The goal is done or the window is over. |
| `t3-now add --user` | You asked for it. No time needed; also undoes an earlier removal. |
| `t3-now remove --user` | You asked. Agents cannot add it again for 30 days. |
| `t3-now list` | Show the list. |

Right-clicking in T3 Code does the same as the `--user` commands.

To make it automatic, tell your agents in their global instructions, for example: "When a thread's window of opportunity closes within hours, run `t3-now add --until <time> --reason <why>`. Run `t3-now remove` once it is done or over. Use `--user` only when I ask."

## When an entry leaves by itself

- An hour after its time.
- After 24 hours, if it has no time.
- When its thread is settled or deleted (the frontend reports it).

## How it works

- It listens on loopback port 47618. The thread endpoint allows the desktop and local development origins. The Desk endpoint allows the desktop origin and local tools without a browser origin.
- The file is readable only by you, and writes replace it in one step under a lock.
- Only this computer's desktop app reads it; the phone and other connected machines don't.

## Optional Desk integration

The desktop polls for open Inbox items Desk has flagged as high urgency. The service reads Desk's loopback Inbox API, and the desktop shows those items as red tabs with an inbox icon. A click follows the item's Desk link in the system browser. Complete the item in Desk to remove its tab on the next refresh. If Desk is offline, its tabs disappear until it returns.

When migrating away from Desk, set `Environment=T3_NOW_DESK=0` under `[Service]` in a user service override for `t3code-now-threads.service`, then restart that service.
