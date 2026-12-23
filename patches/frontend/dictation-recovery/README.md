# Dictation Recovery

A dictation no longer disappears when T3 Code closes, reloads, crashes or loses its connection while you are still talking. T3 Code goes back to it, adds the transcript to the draft and starts recording again, so you can keep talking without clicking anything.

**Settings → Voice → Continue unfinished dictations automatically** switches between the two ways, and is on by default:

- **On:** within 10 minutes of the interruption, T3 Code opens the thread or draft you were dictating into, transcribes what was saved and turns the microphone back on. Nothing is sent. If you then send (for example with Ctrl+Enter) without saying anything more, it shows **No speech heard** and still sends the recovered draft immediately.
- **Off:** it always asks first.

When it asks, a small tab above the composer, like the one for stashed prompts, says which thread the dictation is from, how long it is and when you recorded it. Nothing is transcribed until you choose:

- **Recover** opens the thread or draft and adds the transcript next to what is already there, with the microphone off. With **Raw audio** on and a model that accepts it, the recording is attached instead.
- **Dismiss** deletes it.

With the setting on, it still asks for dictations older than 10 minutes, when the automatic attempt fails, when you already dictated something newer, and when it belongs to another thread and you click or type before T3 Code has finished opening. Cancelling or sending while it transcribes leaves the microphone off.

- A dictation in a citation's comment comes back in that comment, which opens again by itself. If the citation is gone, the words go to the draft.
- When you are cut off mid-speech, a trailing period added by transcription is stripped so you can keep talking seamlessly; if you had already paused for at least a second before the interruption, the period is kept.
- The tab shows in the draft the dictation belongs to and in new threads. If the original draft no longer exists, you can recover the dictation in a new thread.
- Audio is saved about twice a second while you record, in this app's own storage on your device. A crash loses at most the last half second or so. It leaves the device only to be transcribed, automatically or when you press **Recover**, by the transcription destination you chose in Settings.
- The saved audio is deleted when its text reaches the draft, when you cancel the recording or press **Dismiss**, and after 7 days. Dictations under a second are not kept.
- Another window never offers a dictation that is still being recorded.
- If live transcription fails at the end, **Retry transcription** now reuses the saved audio instead of recording again.
- **Settings → Voice → Keep unfinished dictations** turns all of this off and deletes what is saved.

It covers the message composer, comments on citations and answers to an agent's questions, on desktop and web. Other comment fields and the mobile apps are unchanged. The new labels are in English only.

The second patch adds the automatic way, its setting, the tab and citation comments. The first alone asks with a wider banner.

Run `./install.sh dictation-recovery` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly keeps an unfinished dictation by itself. Every rebuild for a new version compares the official code, voice settings and docs listed in [upstream.json](upstream.json), and notifies when they change.

[Upstream idea](https://github.com/pingdotgg/t3code/discussions/32654) · [Fork branch](https://github.com/mateusfbsoares/t3code/tree/dictation-recovery)
