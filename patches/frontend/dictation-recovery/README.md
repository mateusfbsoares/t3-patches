# Dictation Recovery

A dictation no longer disappears when T3 Code closes, reloads, crashes or loses its connection while you are still talking. T3 Code goes back to it, adds the transcript to the draft and starts recording again, so you can keep talking without clicking anything.

**Settings → Voice → Continue unfinished dictations automatically** switches between the two ways, and is on by default:

- **On:** T3 Code opens the thread or draft you were dictating into, transcribes what was saved and turns the microphone back on. Nothing is sent. The microphone only opens by itself within 10 minutes of the interruption. For an older dictation, the transcript is added when you open its draft and the microphone stays off.
- **Off:** the composer asks first, with **Recover** and **Discard**.

It also asks first when you start typing or clicking before it gets back to the draft, when the automatic attempt fails, and when you already dictated something newer. Cancelling or sending while it transcribes leaves the microphone off.

- **Recover** transcribes the saved audio into the draft, next to what is already there. Nothing is sent. With **Raw audio** on and a model that accepts it, the recording is attached instead.
- When asking first, T3 Code opens on a new thread, so that composer points to an unfinished dictation in another thread, with **Open**. If the original draft no longer exists, you can recover the dictation right there.
- Audio is saved about twice a second while you record, in this app's own storage on your device. A crash loses at most the last half second or so. It leaves the device only to be transcribed, automatically or when you press **Recover**, by the transcription destination you chose in Settings.
- The saved audio is deleted when its text reaches the draft, when you cancel the recording or press **Discard**, and after 7 days. Dictations under a second are not kept.
- Another window never offers a dictation that is still being recorded.
- If live transcription fails at the end, **Retry transcription** now reuses the saved audio instead of recording again.
- **Settings → Voice → Keep unfinished dictations** turns all of this off and deletes what is saved.

It covers the message composer and answers to an agent's questions, on desktop and web. Comment fields and the mobile apps are unchanged. The new labels are in English only.

The second patch adds the automatic way and its setting. To always be asked, install only the first: `./install.sh dictation-recovery/0001-recover-unfinished-dictations.patch`.

Run `./install.sh dictation-recovery` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly keeps an unfinished dictation by itself. Every rebuild for a new version compares the official code, voice settings and docs listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/32654) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/dictation-recovery)
