# Linux Swipe Navigation

Swipe two fingers on the touchpad to go **back** (left to right) or **forward** (right to left) between threads, like in Firefox. It does the same as **Navigation: Back** and **Navigation: Forward**.

While you swipe, a round arrow slides in from the edge of the chat and follows your fingers. Nothing happens until you lift your fingers: once the circle is blue, lifting navigates. Pull back until it turns grey again, or lift before it turns blue, to cancel. Resting your fingers mid-swipe just waits.

Official T3 Code already has this gesture on macOS only. This patch turns it on for Linux and restyles the arrow for every platform: centered vertically, sliding fully in, and blue when releasing will navigate.

The desktop app reports when your fingers lift. If that report never comes, the swipe gives up after 3 seconds without navigating. It is off in a web browser on Linux, which has no such report. Mouse wheel tilts move in whole notches and never navigate. Horizontal scrolling inside code blocks, tables, previews and dialogs keeps scrolling instead of navigating, as on macOS.

Run `./install.sh linux-swipe-navigation` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly turns the gesture on for Linux. Every rebuild compares the official swipe component with the one listed in [upstream.json](upstream.json), and notifies when it changes.
