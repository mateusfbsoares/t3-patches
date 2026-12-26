# Pause Media While Dictating

Music or a video playing on Linux pauses the moment dictation starts and resumes when it stops, so the microphone doesn't pick it up. Only players that were playing are resumed, and only if they are still paused: if you press play or stop yourself in between, yours wins.

It works through the [Media Pause service](../../../services/media-pause), which reaches Spotify, Firefox, Chromium, VLC and other players over MPRIS. Without the service, dictation works as before and nothing pauses.

Run `./install.sh pause-media-while-dictating` and `services/media-pause/install.sh` from the repository root, then [activate the frontend](../../../README.md#activate-once).

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/pause-media-while-dictating)
