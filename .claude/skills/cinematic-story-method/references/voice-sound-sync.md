# Voice, sound and sync

## Narration (voice-director)
- Engine: Kokoro (Apache-2.0) through `hyperframes tts` (needs `pip install kokoro-onnx soundfile`).
  Voices tested: `bm_george` (EN, en-gb), `pm_alex` (PT-BR). 82M parameters, CPU, ≈ real time.
- Voice identity lives in `studio/library/voices/<id>.md`: engine, voice id, speed, pronunciation
  table, words-per-second measured, sample file.
- Split narration into lines; generate per line to place silences and fix one line without redoing all.
- Non-English quality is weaker (the PT test was misheard by ASR on one word). Listen to every take;
  for PT/ES consider Qwen3-TTS or Chatterbox multilingual on a free GPU (pending) before a PT/ES launch.
- No voice cloning of real people. No celebrity sound-alikes.

## Timing and captions
1. `python3 studio/scripts/transcribe.py narration.wav words.json --lang en` (faster-whisper small, CPU).
2. `python3 studio/scripts/captions.py narration.txt words.json captions.ass --aspect 9:16`
   The script is the wording source; whisper only gives times.
3. Cuts land on word boundaries from words.json; a cut 2-4 frames before the stressed word feels
   intentional.

## Sound (sound-designer)
Layers, bottom to top: room tone/ambience → music bed → Foley/SFX on visible actions → narration.
- Procedural set (original, no licence issue): `python3 studio/scripts/sfx_synth.py <kind> out.wav`
  kinds: ocean, wind, room_tone, whoosh, riser, hit, chime, heartbeat, drone, clock.
- Recorded SFX from CC0 libraries (Freesound CC0 filter, Sonniss GDC bundles) only with the licence
  noted in 10_audio.md. Freesound API needs a free key (docs/USER-ACTIONS.md); manual download works.
- Music: original procedural drones/pads; ACE-Step (MIT) on a free GPU for scored music (pending);
  YouTube Audio Library tracks downloaded by the person (check each track's attribution rule).
- Mix targets: YouTube -14 LUFS integrated, true peak ≤ -1 dBTP; narration 6-9 dB above the bed;
  duck music under speech. Measure with `ffmpeg -af ebur128`.
