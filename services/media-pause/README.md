# Media Pause

A small local service that pauses Linux media players while [Pause Media While Dictating](../../patches/frontend/pause-media-while-dictating) records, and resumes them afterwards.

**No AI is involved.** The patched frontend calls the service when dictation starts and stops, and the service talks to the players over MPRIS on the session bus.

## Use

Needs Linux with systemd, Python 3 and its D-Bus bindings (`sudo apt install python3-dbus`, already there on Ubuntu Desktop).

```bash
./install.sh     # start it, now and at every login
./uninstall.sh   # stop and remove it
```

To see it working, run `journalctl --user -fu t3code-media-pause.service`. It logs each player it pauses or resumes.

## How it works

- `POST /pause?client=<id>` pauses every player whose status is Playing and remembers which ones. `POST /resume?client=<id>` plays those again, but only ones still Paused, once no T3 Code window is dictating.
- While recording, each window sends `POST /hold` every 15 seconds. If a window goes quiet for 45 seconds (crash, kill), its players are resumed anyway.
- It listens on `127.0.0.1:47614` only and accepts requests that send no browser origin, which is what the desktop frontend at `t3code://app` does, and from a local Vite dev server. Web pages always send their origin, so they can't pause your music.
