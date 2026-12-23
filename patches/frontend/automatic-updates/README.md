# Automatic Updates

T3 Code nightlies install by themselves. In place of the update button, a small icon in the sidebar says where things stand. Nothing to click.

1. Every hour, `bin/prepare-next-version` looks for a newer version on your release track (nightly or stable). It builds and tests your selected patches against it in a separate folder, without touching the running app.
2. When every check passes, the app downloads exactly that version.
3. The app restarts into it after five minutes without keyboard, mouse or dictation input, and only while no thread is working, waiting for your answer or running a task it waits for. A dev server left running does not hold an update back, and stops with the app like on any restart.
4. The frontend prepared in step 1 goes live right after the restart, so patches never disappear for a while.

Hover the icon for details:

| Icon | Means |
| --- | --- |
| Faint check | Up to date. |
| Circling arrow | A new version is out, and your patches are being built and tested for it. |
| Up arrow, or a progress ring while it downloads | The patches passed. It installs the next time you are away. |
| Warning triangle | Your patches do not work with the new version yet, so T3 Code stays on its version. The hover says why. |
| Pause | Uncommitted changes in t3-patches pause the checks. |

`bin/prepare-next-version` writes what it did to `update-status.json` in the custom UI folder after each run, and the app reads it every minute.

If your patches are not ready for a version, the app stays on the one it has. You get one notification that says why, also kept in `events.jsonl`. The next version is tried as soon as it is out.

- Waking the computer counts as activity, so an update never restarts the app as you sit down.
- An update that fails to install twice brings the official button back, so you can see the error.
- Only the desktop app is covered. For provider command-line tools, such as Codex and Claude Code, turn on the official **Settings → Providers** option that updates them automatically. It installs a release while no agent works, once it has been out for a day.
- **Settings** still shows the version and lets you check for updates by hand.
- Linux with systemd user services. With `./install.sh --manual`, run `bin/prepare-next-version` yourself.

Run `./install.sh automatic-updates` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** the official app installs updates without a click on computers that are not always on. Upstream idea: [Discussion #58678](https://github.com/pingdotgg/t3code/discussions/58678). `bin/prepare-next-version` would still be needed to have the patches ready first.
