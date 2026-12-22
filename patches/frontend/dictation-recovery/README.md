# Dictation Recovery

A dictation no longer disappears when T3 Code closes, reloads, crashes or loses its connection while you are still talking. The composer offers it back with **Recover** and **Discard**.

- **Recover** transcribes the saved audio into the draft, next to what is already there. Nothing is sent. With **Raw audio** on and a model that accepts it, the recording is attached instead.
- T3 Code opens on a new thread, so that composer also points to an unfinished dictation in another thread, with **Open**. If the original draft no longer exists, you can recover the dictation right there.
- Audio is saved about twice a second while you record, in this app's own storage on your device. A crash loses at most the last half second or so. It leaves the device only when you press **Recover**, for the transcription destination you chose in Settings.
- The saved audio is deleted when its text reaches the draft, when you cancel the recording or press **Discard**, and after 7 days. Dictations under a second are not kept.
- Another window never offers a dictation that is still being recorded.
- If live transcription fails at the end, **Retry transcription** now reuses the saved audio instead of recording again.
- **Settings → Voice → Keep unfinished dictations** turns it off and deletes what is saved.

It covers the message composer and answers to an agent's questions, on desktop and web. Comment fields and the mobile apps are unchanged. The new labels are in English only.

Run `./install.sh dictation-recovery` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly keeps an unfinished dictation by itself. Every rebuild for a new version compares the official code, voice settings and docs listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/32654) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/dictation-recovery)
