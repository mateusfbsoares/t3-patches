# Disable Alt Menu

On Linux, tapping Alt alone in T3 Code opens the application menu. This patch turns that off. Alt shortcuts keep working.

The menu is opened by the desktop app's main process, so a custom frontend cannot stop it. This patch edits one line inside the AppImage.

Upstream: [the change that added the Alt tap](https://github.com/pingdotgg/t3code/pull/51422), and [an open change that skips it in text fields](https://github.com/pingdotgg/t3code/pull/52662).

## Install

Needs `squashfs-tools` and Python 3.

```bash
./install-desktop.sh                 # finds the app through ~/.t3/bin/t3
./install-desktop.sh --uninstall     # removes the watcher and restores the official app
```

Restart T3 Code once. After that there is nothing to do: an update is patched as soon as the app downloads it, so the new version starts patched.

## How it works

[`bin/desktop-patch`](../../../bin/desktop-patch) unpacks the AppImage, replaces one string with another of the same length, repacks it and swaps it in atomically. A systemd user path unit runs it when the app or a downloaded update changes. A downloaded update is patched only after it matches the updater's checksum. No AI and no network.

- The official copy of the last patched file is kept in `~/.local/share/t3code-desktop-patch/original.AppImage`.
- If the official code changes and the string no longer matches, the app is left untouched and the event is recorded in that folder's `events.jsonl`.
- The patched file has no differential update data, so the app downloads each update in full.
