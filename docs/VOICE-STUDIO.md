# HAMAi Voice Studio
Local-first, consented owner voice only. Never commit recordings, voice embeddings or checkpoints to the public repository.
## Runtime
Python 3.11 isolated environment; install requirements-voice.txt; FFmpeg for decoding unsupported codecs. Run python -m tools.voice_profile_cli input.wav profile.json locally.
## Integration gates
- pYIN/librosa: monophonic F0 and confidence; validate on synthetic tones and real clean takes.
- Basic Pitch: note events and pitch bends; compare against F0 and hand labels.
- WORLD (pyworld): offline F0 modification preserving spectral envelope approximately; evaluate diction and artifacts.
- DiffSinger: candidate score-to-singing backend; verify upstream license, Arabic phoneme support, GPU and training requirements before installing weights.
- RVC: candidate singing voice conversion, requires guide vocal; not text-to-singing. Verify code/weight licenses and consent.
- FluidSynth and licensed SoundFonts: instrumental rendering, no bundled unverified samples.
- FFmpeg: stems, sample rate normalization and mix export.
## Learning protocol
Record clean dry speech, sustained vowels, low-register scales, sung Qassimi phrases and repeated takes. Keep held-out songs and sessions separate. Label lyrics, phonemes, pitch, timing, microphone and consent. Train locally on supported GPU only after checking hardware. Evaluate intelligibility, pitch error, timing, singer similarity by owner listening, and leakage. No claim of cloning until held-out audio is heard.
## Product gates
1. Record/import and export locally.
2. Profile reliable F0, derive notes, preserve sample-time contours.
3. Generate wheel variants constrained to measured comfortable range.
4. Render guide and align recorded voice.
5. Train/validate optional voice conversion and score-to-singing independently.
6. Browser/iOS acceptance, project persistence, multitrack export.
Status: prototype; no trained HAMAD model or verified singing backend.
