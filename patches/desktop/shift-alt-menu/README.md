# Shift+Alt Menu

On Linux, tapping Alt alone in T3 Code opens the application menu. With this patch it opens when you press Shift+Alt, in either order, and Alt alone does nothing. Ctrl or Super held first, and AltGr, do not open it.

The menu is opened by the desktop app's main process, so a custom frontend cannot change it. This patch replaces one small function inside the AppImage.

Upstream: [the change that added the Alt tap](https://github.com/pingdotgg/t3code/pull/51422).

## Install

Needs `squashfs-tools` and Python 3.

```bash
./install-desktop.sh                 # finds the app through ~/.t3/bin/t3
./install-desktop.sh --uninstall     # removes the watcher and restores the official app
```

Restart T3 Code once. A downloaded update is patched before it is installed.

## How it works

[`bin/desktop-patch`](../../../bin/desktop-patch) unpacks the AppImage, replaces the function with code of the same length, repacks it and swaps it in atomically. A systemd user path unit runs it when the app or a downloaded update changes. A downloaded update is patched only after it matches the updater's checksum. No AI and no network.

## Updates stay small

T3 Code's updater downloads only the parts of a new version that the installed file does not already have. So the patched file also carries the untouched official file, and its block map points there. The app file is about twice as large (about 270 MB more).

If the official function changes, the app is left untouched and the event is recorded in `~/.local/share/t3code-desktop-patch/events.jsonl`.
