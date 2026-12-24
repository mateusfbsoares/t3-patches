# Patch Watch

Watches the logs of every patch and fixes what breaks.

The **central log is the user journal**. Patch services write to it themselves; the patched frontend posts its errors to `t3code-patch-log.service` (the [Patch Watch patch](../../patches/frontend/patch-watch)), which writes them there.

Every five minutes a timer runs `patch-watch`:

1. **Without AI:** reads new entries of the `t3code-*` services, restarts crashed ones, and groups problems by signature. A problem already judged is not looked at again.
2. **With AI:** a new or returning problem starts one headless `claude -p` run that finds the cause, fixes it, verifies it and commits locally. It never pushes.
3. **You approve:** a T3 Code thread shows the fix and asks. Publishing runs `patch-watch push`.

The fix is live on your computer before you approve. Git hooks in `hooks/` mark the agent's commits and refuse to push them without approval, so **other pushes from this checkout are blocked while a fix waits**.

What you see:

| Situation | How it reaches you |
|---|---|
| Looking into something | desktop notification |
| Fixed, or nothing was broken | desktop notification |
| Fixed, waiting to be published | a T3 Code thread |
| Needs your decision, keeps coming back after two fixes, or the agent cannot run | a T3 Code thread (through `ask-mateus`) |

Limits: at most 6 agent runs a day, none while patch files have uncommitted edits. Failed rebuilds are handled by `bin/patch-autofix`, not here. A patch that misbehaves without logging or throwing anything is invisible to it: report that to an agent, and have the fix log the failure.

```bash
./install.sh            # start it
./patch-watch status    # what it has seen and done
./patch-watch push      # publish the held fixes
./uninstall.sh
```

State, the last agent output (`last-run.log`) and an optional `model` file are in `~/.local/state/t3-patch-watch/`. The agent runs without permission prompts, and log text is passed to it as untrusted data.
