# Linux Swipe Navigation

Swipe two fingers on the touchpad to go **back** (left to right) or **forward** (right to left) between threads, like in Firefox. It does the same as **Navigation: Back** and **Navigation: Forward**.

While you swipe, a round arrow slides in from the edge of the chat and follows your fingers. Pull a little and let go to cancel. Once the circle turns blue, letting go navigates.

Official T3 Code already has this gesture on macOS only. This patch turns it on for Linux and restyles the arrow for every platform: centered vertically, sliding fully in, and blue when releasing will navigate.

Linux tells apps nothing when the fingers lift, so a 200 ms pause in the scroll counts as letting go. Holding your fingers still mid-swipe for that long ends the swipe. Mouse wheel tilts move in whole notches and never navigate. Horizontal scrolling inside code blocks, tables, previews and dialogs keeps scrolling instead of navigating, as on macOS.

Run `./install.sh linux-swipe-navigation` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly turns the gesture on for Linux. Every rebuild compares the official swipe component with the one listed in [upstream.json](upstream.json), and notifies when it changes.
