---
name: kt-silence-cut
description: Tighten AI voice-overs and recorded VO: cut every pause to ~0.08 s, trim the start, normalise loudness so the video feels fast. Use whenever the owner sends a wav/voice-over for a video.
---

# Silence cut for voice-overs

- AI VO (owner rule 2026-11-28): `bash tools/tighten_voice.sh in.wav out.wav` (pauses -> 0.08 s, 48 kHz) and print the duration.
- Slightly faster + louder variant used in recent videos:
  `ffmpeg -i in.wav -af "silenceremove=start_periods=1:start_threshold=-40dB:stop_periods=-1:stop_threshold=-30dB:stop_duration=0.1:stop_silence=0.07,atempo=1.05,loudnorm=I=-15:TP=-1.5" out.wav`
- Then transcribe the tightened file (word times drive scene changes) and change the scene on each new sentence with a soft whoosh.
- Never use atempo above 1.08 (voice starts to sound chipmunk).
