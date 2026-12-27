# Composer UI Context

Attaches a compact log of what happened in T3 Code while you were composing or dictating a prompt, so you can reference UI elements, sidebar threads, buttons, popovers, hover cards, or tabs without taking screenshots.

- Recording starts on the first keystroke in the composer or when dictation starts — never before.
- While composing or dictating, it logs the mouse hover trail across T3 Code (filtering brief pass-through jitter while keeping what is hovered at send time), clicks, opened hover cards/popovers/tooltips/dialogs/toasts, text selections, route changes, and dictation intervals.
- It also records pointer gestures, so pointing at something while you talk is understood even when nothing labeled is under the mouse. See [Pointer gestures](#pointer-gestures).
- Inside `html_render` preview cards and fullscreen dialogs, a lightweight pointer bridge forwards pointer movement and clicks from the sandboxed iframe over `postMessage` (preserving the opaque-origin sandbox, with no screen recording). Gestures and clicks inside the preview include frame-relative coordinates, hovered element labels/context, natural image pixel coordinates (accounting for `object-fit`) for `<img>` elements, and `viewBox` coordinates for `<svg>` elements.
- Starting a side chat with `/side` or `/btw` captures the recorded UI context before clearing the draft and saves it under the new side chat's thread ID; follow-up messages inside a side chat continue recording normally.
- On send, nothing is added to the message. The context goes to the [UI Context service](../../../services/ui-context), which keeps it in `~/.t3/ui-context/<thread id>.txt`, newest prompt first, with the opening of each prompt so an agent can tell which entry is its own. Slash commands like `/compact` or `/clear` and prompts with nothing recorded write nothing. The session then resets. Clearing the draft while not dictating also resets it.
- Agents open that file only when they need it, for example when you say "this" or "the one I'm hovering" without naming it. Tell your agent where it is and when to read it in its instructions. Every provider can read it the same way, because it is an ordinary file.
- Sending never waits for the service. If it isn't running, the context is dropped and the message goes as usual.
- Messages sent before 0004 carried the context as a `t3-ui-context.txt` attachment, shown as a **UI context** attachment, and messages sent before 0002 carried it inline in a `<t3_ui_context>` block, kept behind a collapsible **UI context** button and stripped from copy text, prompt links and Up-arrow prompt history.

Run `./install.sh composer-ui-context` from the repository root, then [activate the frontend](../../../README.md#activate-once) and run `services/ui-context/install.sh`.

## Pointer gestures

While recording, the pointer position is sampled about 30 times a second. Sampling pauses while the window is out of view or after 30 minutes without typing or dictation. On send, plain geometry with no AI turns those samples into a short list, newest kept:

- **circled** or **scribbled** over an area: its box, the region it is centered in, what was under the pointer and the labeled elements inside the box at send.
- **waved** back and forth between two spots, with what is under each end.
- **dwelled** for at least 0.7 s within 12 px, or **rested until send**, on an element or on empty space.
- **swept** in a straight line, or **dragged** with a button held, from one spot to another.
- **moved** for any other path, dropped first when the list gets long.

Each spot is given in pixels and as a percentage of the window, plus the layout region and where in it by thirds, like `timeline bottom-right`. A `Layout` line lists the window size and the rectangles of the sidebar, header, timeline, composer, right panel, terminal and toast stack, so an agent can resolve "here" in a gap or a corner. A region seen during the recording but gone at send, like dismissed toasts, stays listed as `gone at send`. The big containers (conversation, header, composer box) count as empty space, so only real controls and messages are named.

```text
Layout (window 1600x900, x,y px from top-left): toasts 1240-1584,600-884 (bottom-right) · composer 520-1380,760-880 · header 300-1600,0-48 · sidebar 0-300,0-900 · timeline 300-1600,0-900
Pointer gestures (x,y px and % of window):
- +3.1s-4.6s circled 2x clockwise over 1350-1470,700-820 (84-92%,78-91%), centered in toasts center; regions toasts; under pointer: empty space; inside at send: [toast] toast-popup "Thread completed"
- +5.0s dwelled 1.5s at 1500,24 (94%,3%) header right, empty space
- +7.2s-8.4s waved 3x between 400,500 (25%,56%) timeline left, on [timeline] Message "Old answer" and 1000,500 (63%,56%) timeline center, empty space
- +9.0s rested until send 2.1s at 900,600 (56%,67%) timeline bottom, empty space
```

## Failure handling

The recorder uses the live draft map and releases its listeners on the first failure. Editing and sending can continue without the context. Reload to start recording again. A warning identifies the operation. The latest incident is stored locally under `t3-patches:last-ui-context-incident` with a stable feature/build/operation ID, time and stack positions. It omits error messages, file names, URLs, prompts and captured activity. Browser storage is separate from the updater’s inbox file.

The updater checks the mounted coordinator against the real store, including starting and clearing a draft. It injects failures during draft updates and outgoing formatting and checks the exact text dispatched to the fake connection. A headless check moves the pointer in circles over the real conversation area and expects the circle, the resting spot and the layout regions in the saved context. For a negative control in a disposable patched checkout, replace `draftsByThreadKey` with `draftsByThreadId` in the coordinator only. The TypeScript check must reject it and the browser case named `patch gate observes real draft updates and clearing` must fail. Restore the coordinator before rebuilding.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/composer-ui-context)
