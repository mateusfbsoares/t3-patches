# Now Threads

Threads whose window of opportunity is closing stay in sight as tinted tabs with a countdown, so they are not lost among the others.

- The provider usage rows sit at the left edge of the sidebar. **Now** threads and pinned tabs fill the room beside them, instead of the top of the sidebar.
- Desk tasks with a deadline within 2 days, and urgent Inbox items, appear in the same space with an inbox icon, styled like the tabs below. Click to follow the item's link. See the [Desk integration](../../../services/now-threads#optional-desk-integration) for removal when migrating away from Desk.
- A **Now** tab shows how close its window is, always at its right edge ("now" for an urgent Desk item with no date). The window that closes first comes first.

  | Tab | When | Looks like |
  | --- | --- | --- |
  | Late | past its time | solid red, warning icon |
  | Now | less than 1 hour, or no time set | red, thick left bar, pulsing dot |
  | Soon | 1 hour or more, under 3 days | fainter red, thin border, bolt icon |
  | Later | 3 days or more | not shown until it gets closer |

  The time reads "2d" from two days, "1d 5h" between one and two, "5h" under a day and "now" under an hour. A late tab says how late, down to minutes. A Desk date counts down to the end of that day.
- Right-click any thread in the sidebar (or open its header menu) and choose **Mark as Now** or **Remove from Now**. Right-click a **Now** tab to remove it.
- A thread stays in **Now** until you or an agent remove it, or until it is settled or deleted (no automatic time expiry).
- Agents can add and remove their own threads with the `t3-now` command of the [Now Threads service](../../../services/now-threads), which also keeps the list. A thread you removed is not added again by an agent.
- New text appears in English in every language.

Requires [Pinned Thread Tabs](../pinned-thread-tabs) and [Response Usage](../response-usage), and applies after every other patch, hence the folder's name. Install the service too:

```bash
services/now-threads/install.sh
./install.sh
```

Then [activate the frontend](../../../README.md#activate-once). Without the service, nothing is marked.

**Retire when** upstream keeps time-sensitive threads in view.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/zzzz-now-threads)
