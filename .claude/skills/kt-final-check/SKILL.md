---
name: kt-final-check
description: Final quality check before delivering a video: loudness, black/frozen frames, HDR, safe zone, spelling of names and numbers, file size, then deliver the 4K iPhone file and the WhatsApp file. Use at the end of every video before sending it to the owner.
---

# Final check + delivery

1. Frames: grab 4-6 frames of the FINAL file (hook frame 0.1 s, every new scene, last frame) and look at them:
   overlays present (HDR drops them), no text cut off, no empty first frame, names/numbers spelled right.
2. Sound: `bash tools/fx.sh loud final.mp4` -> -14 to -16 LUFS; listen to the first 3 s and the end.
3. Rules: no Khyber Traders branding/number in videos, no prices, no religious words in sales text (farm praise line
   allowed), farm credits present.
4. Deliver: master 4K (scale 2160x3840 lanczos, crf 16) -> `python3 tools/deliver.py master.mp4` -> `<name>-iphone.mp4`
   (<=55 MB); 1080p crf 18 faststart -> `bash tools/whatsapp.sh` -> `<name>-1080p-whatsapp.mp4`.
   Send the WhatsApp file first, then the 4K (SendUserFile, display attach). Delete scratch renders after.
5. Commit and push project files (never media).
