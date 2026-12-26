# Usage Limit Failover

When a thread stops because its provider hit a usage limit, the run continues by itself on the **Default Model**, as long as that model is different and still has limit left. A notice beside the thread title says which thread continued and on what model. Click it to open that thread.

```text
Continued on Claude Opus 5.5
Hide working threads from inbox stopped at the Codex usage limit.
```

- It is the same as pressing **Resume** on the stopped run with the Default Model picked: the provider gets the conversation so far, and no message is added.
- A thread locked to its provider (the lock beside the model in the message box, from [Response Usage](../response-usage)) is left alone, and so are settled and archived threads.
- Nothing happens when the Default Model is the model that stopped, when its provider is unavailable for that project, or when its last reading shows it out of limit too. If the continuation also hits a limit, the thread is then on the Default Model already, so it stops there instead of bouncing between providers.
- Each stopped run continues once, even with several windows open or after a restart. Threads that stopped while the app was closed continue when it opens.
- To choose the model it continues on, set **Default Model** in Settings, or click a provider in the usage rows.

Requires [Response Usage](../response-usage). Run `./install.sh response-usage usage-limit-failover` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/usage-limit-failover)
