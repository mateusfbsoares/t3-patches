# Response Usage

Shows what each prompt and its response used, in a line under the response.

```text
752k in · 5.1k out · Session +1% (4% used) · Weekly <1% (12% used)
```

Hover the line for exact counts, cache reads and writes, reasoning tokens and subagent work.

- **Tokens** come from the per-turn totals T3 Code already stores, so past responses show them too. Input counts every model call in the turn, and each call resends the conversation. Most of it is usually cached.
- **Plan limits** are not stored per turn. The patch refreshes the provider's limits when a run starts and when it settles, then keeps both readings in this app's local storage for the latest 1,500 runs. Responses from before the patch, or from while the app was closed, show tokens only.
- Claude and Codex report whole percentages, so `<1%` means the number did not move and `+1%` can be a small step across a rounding edge. Antigravity reports fractions.
- `≈` marks a turn that overlapped others on the same account. Providers report one number per account, so the patch measures the change from the first overlapping start to the last end and gives each turn its part by token cost. Costs use the model's own prices from T3 Code's usage history, or typical price ratios when every turn ran the same model. It is an estimate: providers do not publish how tokens count toward a plan.
- `≤` appears while an overlapping turn is still running, or when one reported no tokens or started before the app opened. The number then includes the other turns.
- Use on another device or in another app is included without a mark.
- `4% used` with no change means there was no usable reading from before the turn, or the window reset during it.

Run `./install.sh response-usage` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/17967) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/response-usage)
