
// Appended to ChatView.browser.test.tsx in the disposable checkout to reuse its fake driver.
it("patch gate retries a rejected prompt with the cursor in the middle", async () => {
  const thread = threadWithHistory("patch-retry", 1);
  let reject = true;
  using _environment = installFakeEnvironment([thread], {
    acceptCommands: true,
    holdCommand: command => command.type === "message.dispatch" && reject,
  });
  // Unused since composer-ui-context 0004 stopped uploading the context; harmless.
  using _uploads = acceptAttachmentUploads();
  await using _app = await openApp(`/${ENVIRONMENT_ID}/${thread.id}`);
  const editor = page.getByTestId("composer-editor");
  await expect.element(page.getByText(`Answer 0 for ${thread.id}.`)).toBeVisible();
  await userEvent.click(editor);
  await userEvent.keyboard("abef{ArrowLeft}{ArrowLeft}cd");
  expect(editor.element().textContent).toBe("abcdef");
  const messages = () => dispatchedCommands().flatMap(command =>
    command.type === "message.dispatch" ? [command.text.split("\n\n<t3_ui_context>")[0]] : []);
  await userEvent.keyboard("{Enter}");
  await vi.waitFor(() => expect(messages()).toEqual(["abcdef"]));
  reject = false;
  await rejectPendingCommand("Test refusal");
  await expect.element(editor).toHaveTextContent("abcdef");
  await userEvent.click(editor);
  await userEvent.keyboard("{Enter}");
  await vi.waitFor(() => expect(messages()).toEqual(["abcdef", "abcdef"]));
  await expect.poll(() => editor.element().textContent).toBe("");
  await userEvent.click(editor);
  await userEvent.keyboard("next{Enter}");
  await vi.waitFor(() => expect(messages()).toEqual(["abcdef", "abcdef", "next"]));
});
