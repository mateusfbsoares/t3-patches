# Linux Swipe Navigation

Swipe two fingers on the touchpad to go **back** (left to right) or **forward** (right to left) between threads, like in Firefox. It does the same as **Navigation: Back** and **Navigation: Forward**.

A small round arrow slides in from the edge of the chat as you swipe. A short pull reveals the arrow, and a longer pull fills the circle with the accent color. Lift your fingers while the circle is filled to navigate. Pull back until the circle is outlined again, or lift early to cancel.

Official T3 Code already has this gesture on macOS only. This patch turns it on for Linux and restyles the arrow on Linux and macOS. On Linux, a longer pull is required to move the arrow the full distance.

The desktop app reports when your fingers lift. If that report never comes, the arrow fades when a fresh scroll begins or after 1.5 seconds without wheel input. The unfinished swipe is canceled. Wheel events that trail the release are ignored so they cannot bring the arrow back on the next thread. It is off in a web browser on Linux, which has no such report. Mouse wheel tilts move in whole notches and never navigate. Horizontal scrolling inside code blocks, tables, previews and dialogs keeps scrolling instead of navigating, as on macOS.

Run `./install.sh linux-swipe-navigation` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly turns the gesture on for Linux. Every rebuild compares the official swipe component with the one listed in [upstream.json](upstream.json), and notifies when it changes.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/linux-swipe-navigation)
