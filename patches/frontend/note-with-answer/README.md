# Note With Answer

Questions from an agent let you send text together with the option you choose, instead of one or the other.

- Type in the composer before or after picking an option (or several). Both are sent: the option, a blank line, then your note.
- Picking a single option no longer jumps to the next question or submits. Press Enter or Submit when you are ready.
- Clicking an option keeps the cursor in the composer.
- Typing without picking anything still answers with your own text.
- Questions that only accept their listed options are unchanged.

The "your typed text was set aside" handling upstream has no use anymore; its unused code is left in place to keep the patch small.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/note-with-answer)
