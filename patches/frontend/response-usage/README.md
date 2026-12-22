# Response Usage

Shows what each prompt and its response used, and what each plan has left, in rows under the response.

```text
  Codex        🕒 100%        📅 88%
> Claude       🕒 76% (+1%)   📅 95% (<1%)   ↑ 752k   ↓ 5.1k   🎟 1 · 2d 18h
  Antigravity  🕒 98%         📅 100%
```

Each provider has its logo and color. The arrow and bold text mark the one that answered. The clock is the session limit left and the calendar the weekly limit left, with this turn's use in parentheses. The up and down arrows are input and output tokens. On the newest response, the ticket shows a provider's unused limit resets and the time until the first one expires. Hover the rows for exact token counts, cache reads and writes, reasoning tokens and subagent work.

- **Tokens** come from the per-turn totals T3 Code already stores, so past responses show them too. Input counts every model call in the turn, and each call resends the conversation. Most of it is usually cached.
- **Plan limits** are not stored per turn. The patch reads the provider's limits when a run settles, and when one starts if the last reading no longer holds. It keeps both readings in this app's local storage for the latest 1,500 runs. Responses from before the patch, or from while the app was closed, show tokens only.
- Claude and Codex report whole percentages, so `<1%` means the number did not move and `+1%` can be a small step across a rounding edge. Antigravity reports fractions.
- `≈` marks a turn that overlapped others on the same account. Providers report one number per account, so the patch measures the change from the first overlapping start to the last end and gives each turn its part by token cost. Costs use the model's own prices from T3 Code's usage history, or typical price ratios when every turn ran the same model. It is an estimate: providers do not publish how tokens count toward a plan.
- `≤` appears while an overlapping turn is still running, or when one reported no tokens or started before the app opened. The number then includes the other turns.
- **Resets** are remembered until they expire or the provider reports none. Claude rate limits the request that lists them, and T3 Code drops them when it is refused. After you use one, the ticket can stay until the next successful read.
- Use on another device or in another app is included without a mark.
- **What is left** is saved when the turn settles. Only the turn's own provider is read again then. The others use T3 Code's latest reading, and a window past its reset counts as full. A provider that reports no limits has no row. Antigravity shows its Gemini pool, or its Claude and GPT pool on a turn that used it. Any other provider gets a row only on its own turns. To change the list or its order, edit `COMBINED_PROVIDERS` in `runUsage.logic.ts`.
- Responses without saved limits show only the provider that answered.
- A window with no change means there was no usable reading from before the turn, or the window reset during it.

Run `./install.sh response-usage` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/17967) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/response-usage)
