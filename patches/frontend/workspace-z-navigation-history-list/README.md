# Navigation History List

With a **Back** or **Forward** shortcut that uses Shift (for example `Shift+J`/`Shift+H` and `Shift+K`/`Shift+L`), a quick tap that releases both keys goes one step. Nothing navigates while Shift is still held.

Release the letter and keep holding Shift to see a wide panel over the sidebar listing the navigation history, newest at the top, with each thread's title, latest description, project and model. That first press moves nothing: the highlight starts on the open page, marked **Current**. Each further press moves the highlight, and `⇧J` and `⇧K` mark the rows below and above. Release Shift to open the highlighted row, or press `Esc` to stay. Clicking a row opens it at once. Releasing Shift within 200 ms of the first letter still counts as a tap, so the panel may flash during one.

Back and Forward through other shortcuts, the header buttons, mouse buttons and the swipe gesture navigate immediately, without the list.

The hints name `Shift+J` and `Shift+K`. Those are not defaults: bind them to **Navigation: Back** and **Navigation: Forward** in **Settings → Keybindings**. Like any Shift shortcut there, they also fire while you type, so that capital letter cannot be typed.

The list is the history of the current window. With [Persistent Navigation History](../persistent-navigation-history), up to 15 visits survive a restart.

Requires [Thread Snippet](../thread-snippet) and [Visible Thread Model](../visible-thread-model). Run `./install.sh` with all patches, then [activate the frontend once](../../../README.md#activate-once). The patcher rebuilds the frontend after app updates.

**Retire when** T3 Code shows the navigation history while a Back or Forward shortcut's modifier is held.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/workspace-z-navigation-history-list)
