# Link Hints

Click anything from the keyboard, as with Vimium:

- **Alt+F** puts a yellow mark, one or two letters, on everything clickable in view.
- **Type the mark** to click it. After the first letter only the marks still possible stay; **Backspace** takes a letter back.
- **Escape** or **Alt+F** again cancels. So do a mouse click, the wheel, resizing and switching windows.

It works in the main window, in pop-out windows and inside open menus and dialogs, where only what a mouse could reach is marked. Fields get focus, so a mark on the composer lets you start writing.

Not covered:

- What only shows on mouse hover, such as the buttons of a sidebar row.
- The inside of embedded frames, such as the Browser preview and rendered HTML. While one of them has focus, Alt+F does not reach the app.
- A focused terminal keeps Alt+F (forward one word in the shell).

The key is fixed: it does not show in **Settings → Keybindings**.

Run `./install.sh link-hints` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly can mark clickable elements for the keyboard.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/link-hints)
