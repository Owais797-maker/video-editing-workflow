---
name: kt-clean-audio
description: Clean and enhance voice audio: remove fan/traffic rumble, hiss and background noise, soften harsh s sounds, even out the level and set -15 LUFS. Use when a clip's voice sounds noisy, low, echoey or uneven (shop, farm, phone recordings, WhatsApp voice notes).
---

# Clean audio

`bash tools/fx.sh clean <in.wav|mp4> <out.wav>` = highpass 80 Hz + lowpass 14 kHz + FFT denoise (-25 dB) + de-esser +
gentle compressor + loudnorm -15 LUFS.

- Very noisy (generator, market): run twice or raise denoise `afftdn=nf=-20`; check it does not sound "underwater".
- WhatsApp voice notes (low bitrate): clean, then keep them in a phone/bubble graphic so the lower quality feels intentional.
- Check the level: `bash tools/fx.sh loud <file>` (aim -14 to -16 LUFS for reels).
- If a clip's own sound is used in HyperFrames, replace it with the cleaned wav as a separate `<audio id>` and keep the `<video muted>`.
