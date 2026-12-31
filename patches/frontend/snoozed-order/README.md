# Snoozed Order

Keeps snoozed threads with finite wake times at the top (soonest to wake first), indefinitely snoozed threads at the bottom, and orders ties — including all indefinitely snoozed threads — by most recently snoozed first (`snoozedAt` descending).

Officially, `sortSnoozedThreads` only compares `snoozedUntil`. Because every indefinitely snoozed thread shares the same `INDEFINITE_SNOOZE_UNTIL` timestamp (`9999-12-31T23:59:59.000Z`), ties stay in raw input order, putting the oldest snoozed threads on top and the most recent ones at the bottom.

Run `./install.sh snoozed-order` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Official since `0.1.19-nightly.20261231.7071`:** the app now sorts snoozed threads this way itself. The patch only adds a test of that order, until the decision to retire it.

**Retire when** upstream tie-breaks `sortSnoozedThreads` by `snoozedAt` descending (most recently snoozed first). Upstream request: [Discussion #63586](https://github.com/pingdotgg/t3code/discussions/63586).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/snoozed-order)
