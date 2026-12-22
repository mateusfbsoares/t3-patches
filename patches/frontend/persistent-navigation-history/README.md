# Persistent Navigation History

T3 Code desktop reopens at the last thread you were viewing in the main window and restores Back and Forward around that point. It keeps up to 15 visits on this machine. Going Back and opening a different thread replaces the old Forward entries.

The saved history covers thread and draft routes, including linked threads. It stores route paths and the current position. Adjacent visits to the same thread count once. Settings, right-panel tabs, browser previews and thread pop-outs have their own navigation.

Run `./install.sh persistent-navigation-history` from the repository root, then [activate the frontend once](../../../README.md#activate-once). The patcher rebuilds the frontend after app updates.

**Retire when** the desktop app restores Back and Forward history across restarts.

[Upstream feature request](https://github.com/pingdotgg/t3code/discussions/63534) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/persistent-navigation-history)
