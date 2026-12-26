# Read Aloud Language Voices

Read aloud picks the Kokoro voice by the language of each reply: **pf_dora** for Portuguese and **af_heart** for English. You no longer switch the voice in Settings when a reply changes language.

- It looks at the reply's common words (such as "que", "não", "para" against "the", "and", "with") and at ç, ã and õ, without AI. Code blocks and inline code are ignored, so a Portuguese reply full of English terms is still read in Portuguese.
- The whole reply uses one voice. When the language is unclear, such as a reply that is only code, the voice chosen in Settings reads it.
- It only applies to the local Kokoro model. Other models and providers, and **Play preview** in Settings, keep the chosen voice.
- To use other voices, change `KOKORO_LANGUAGE_VOICES` in the patch.

Run `./install.sh read-aloud-language-voices` from the repository root, then [activate the frontend](../../../README.md#activate-once).

**Retire when** an official nightly picks the read-aloud voice by the reply's language.

[Fork branch](https://github.com/mateusfbsoares/t3code/tree/read-aloud-language-voices)
