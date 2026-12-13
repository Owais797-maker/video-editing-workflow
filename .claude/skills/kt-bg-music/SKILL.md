---
name: kt-bg-music
description: Add background music under a voice: finds royalty-free music, loops it, ducks it automatically while someone speaks and lifts it in gaps, and normalises the mix. Use when the owner asks for music, background track, nasheed-free music bed, or a video feels empty.
---

# Background music

1. Pick music: our files in `assets/audio`/`assets/music` if any, Openverse CC0 tracks (real-sound skill), or a soft bed
   synthesised in code. Never use music from reference videos. Sales videos: no religious nasheeds unless asked.
2. Mix: `bash tools/fx.sh duck voice.wav music.wav out.wav -20` (music -20 dB, sidechain ducking under the voice,
   loudnorm -15). Use -24 for calm talk, -16 for a montage without speech.
3. In HyperFrames: put the final mixed wav as one `<audio id="mix">`, or add the music separately with `data-volume` 0.08-0.15
   and fade it out over the last 0.6 s.
4. Listen to the start, a loud speech part and the end; voice must stay clear at all times.
