# Response Usage

Shows what each plan has left right now under the newest response, in a new chat, and in the sidebar above the thread list. Click a provider there to move every active thread to it.

```text
  Codex        100%                  88% 4d 2h ↘     2🎟 (9d 4h)
> Claude       64% (-12%) 3h 12m ↗   95% 5d 6h ◔     🎟 (2d 16h)
  Antigravity  98% 41m ↘             100% 6d 1h ↘
```

Each provider has its logo and color. The arrow and bold text mark the one that answered. The first column is the session limit and the second the weekly limit: how much is left, then the time until it resets by itself. After the time comes the Usage page's pace icon, in a pastel color: a red rising line means ahead of pace (spending faster than the window elapses), a green gauge means on pace, and a yellow falling line means under pace (headroom left). Hover it for the wording. It is the same calculation as the Usage page, within 5 points of even, and it is missing when the provider does not say how long the window is. What this turn took off follows in red parentheses when it is 10% or more. Smaller amounts are only in the hover. `–` marks a session limit with nothing to show. The marked row has its reasoning level beside the logo. Older responses show only what their own turn used, and nothing if that was under 10%. On the newest response, the ticket means an unused limit reset, with the time until it expires in parentheses. With several, their number comes first and the time is for the earliest. Hover the rows for exact token counts, cache reads and writes, reasoning tokens and subagent work.

A new chat shows the same rows between the headline and the message box, before anything is sent. There the arrow and bold text mark the provider selected in the model picker, with its reasoning level beside the logo, and follow the picker as you change it:

```text
  Codex        71% 3h 20m ◔    82% 4d 8h ↘
> Claude High  64% 3h 34m ↗    86% 3d 11h ↘    🎟 (2d 14h)
  Antigravity  100% 4h 58m ↘   97% 6d 16h ↘
```

A model without reasoning levels shows none, and a very short window hides the rows.

## Switch every thread at once

Click a provider's row — under the newest response, in a new chat, or in the sidebar — and every active thread moves to that provider's model at **Medium** reasoning (when supported), except the locked ones. Threads already on that provider take the same model too. It also updates the **Default Model** setting to that provider (at Medium reasoning) on every connected environment that has it, and marks the default provider with a small star (`★`) beside its logo. A notice says how many switched and offers **Undo** for ten seconds. With [Thread Notices in Header](../thread-notices-in-header) installed, it appears beside the thread title whenever the chat header is visible.

- The switch is the same as picking a model in each thread by hand: it applies from that thread's next message, so nothing that is running stops. The arrow and bold text immediately move to the selected provider in both the chat and the sidebar, while the star marks the global default even inside a locked thread.
- The model is Claude Sonnet 5.6 for Claude, GPT-6.2 Sol for Codex, Gemini Neon for Antigravity (Gemini row), and Claude Opus 5.5 for Antigravity's other-models row (`└`). For Copilot or other providers, or if a preferred model is not available, it is the one you last used there, or the provider's default. To change them, edit `PREFERRED_MODEL_BY_DRIVER` and `PREFERRED_MODEL_BY_ANTIGRAVITY_POOL` in `useSwitchProvider.ts`.
- Active means not settled, snoozed or archived. The open thread always counts, and so do chats you have not sent yet. A new chat with several models selected is left alone.
- To keep a thread on its model, for example Opus 5.6, click the lock to the left of the model in the message box. Its model picker then offers only that provider's models, and its usage rows show a lock beside the provider's logo. Click either lock to unlock.
- Locks are stored in this app, so other devices do not see them.

## How the numbers work

- **Tokens** are only in the hover. To list input (↑) and output (↓) in the rows too, set `SHOW_TOKENS` to `true` in `runUsage.logic.ts`; `NOTABLE_CHANGE` there is the 10%. They come from the per-turn totals T3 Code already stores, so with the switch on, past responses show them too. Input counts every model call in the turn, and each call resends the conversation. Most of it is usually cached.
- **Plan limits** are not stored per turn. The patch reads the provider's limits when a run settles, and when one starts if the last reading no longer holds. It keeps both readings in this app's local storage for the latest 1,500 runs. Responses from before the patch, or from while the app was closed, have only tokens.
- Claude and Codex report whole percentages, so `<1%` means the number did not move and `-1%` can be a small step across a rounding edge. Antigravity reports fractions.
- `≈` marks a turn that overlapped others on the same account. Providers report one number per account, so the patch measures the change from the first overlapping start to the last end and gives each turn its part by token cost. Costs use the model's own prices from T3 Code's usage history, or typical price ratios when every turn ran the same model. It is an estimate: providers do not publish how tokens count toward a plan.
- `≤` appears while an overlapping turn is still running, or when one reported no tokens or started before the app opened. The number then includes the other turns.
- **Resets** are remembered until they expire or the provider reports none. Claude rate limits the request that lists them, and T3 Code drops them when it is refused. After you use one, the ticket can stay until the next successful read.
- Use on another device or in another app is included without a mark.
- **What is left** is live. It follows T3 Code's latest reading, whichever thread caused it, and a window past its reset counts as full, without a time until the next reading. The times count down each minute. Limits are read when a turn settles, and again once the last reading is five minutes old while the app is on screen. A number older than ten minutes is dimmed, and the hover says when each provider was checked. A provider that reports no limits has no row, except an enabled GitHub Copilot provider, which appears below Antigravity so you can switch to it directly. Antigravity lists its **Gemini** pool (logo) and its **other models** pool (indented with a subtle `└` tree connector under the logo) on separate clickable lines whenever those pools report limits. The selection marker and default star follow the active pool, and the figures stay on their respective lines. Older responses show only what their model used. Any other provider gets a row only on its own turns, or when selected in a new chat. To change the list or its order, edit `COMBINED_PROVIDERS` in `runUsage.logic.ts`.
- **Claude is read at most every three minutes**, so its number can trail a turn by that long. Each read also asks Anthropic for unused resets. Asked about once a minute, it starts refusing with HTTP 429, and T3 Code then hides the reset, here and on its Usage page. After a refusal the patch waits five minutes. Turns with no reading between them split their combined change, like overlapping ones.
- A window with no change means there was no usable reading from before the turn, or the window reset during it.

Run `./install.sh response-usage` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/17967) · [Upstream idea for switching and locks](https://github.com/pingdotgg/t3code/discussions/63344) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/response-usage)
