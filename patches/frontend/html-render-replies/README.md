# HTML Render Replies

A page an agent shows in a thread can send your answer as a prompt, so choosing an option takes one click.

The page posts a message to the app:

```js
parent.postMessage({ type: "t3-render-reply", text: "B" }, "*");
```

- It is sent only while the page has focus and right after your click or key press, at most once a second and up to 2000 characters.
- It uses the thread's model and modes, and leaves your composer draft as it is.
- A page could send other text than what its button says when you click it. The sent prompt always shows in the thread.

Run `./install.sh html-render-replies` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly lets rendered pages answer the thread.
