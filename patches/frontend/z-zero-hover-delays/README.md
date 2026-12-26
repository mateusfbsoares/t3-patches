# No Hover Delays

Everything that appears on hover appears and vanishes at once.

- Tooltips, hover cards and hover popovers have no open or close delay, whatever a component asks for, and no fade. Menus and submenus that open on hover do too.
- Buttons and rows that reveal themselves on hover do not fade.
- The browser's own `title` tooltips are drawn by the app, since their delay cannot be set.
- The sidebar thread preview closes as soon as the pointer stops heading toward it, instead of after a timer.

Popups you can point into still stay open while the pointer travels to them. Delays that are not hover, such as holding a key to list history, are unchanged.

It applies last, on top of the full set.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/z-zero-hover-delays)
