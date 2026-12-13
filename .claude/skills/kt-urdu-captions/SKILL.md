---
name: kt-urdu-captions
description: Make designed captions for Urdu speech: Urdu-script (Noori/Aslam) or Roman Urdu captions with exact word timing, highlight words in product colours, kept inside the safe zone. Use for every talking video and when the owner asks for captions/subtitles on the video.
---

# Urdu / Roman captions

1. Words: `python3 tools/transcribe.py <clip> --language ur` -> fix names and mistakes by hand; never invent words.
2. Choose by video: Urdu script (Noori lines, Aslam for 1-2 hero words, product colour plates) for business promos
   (owner rule 2026-12-06); Roman Urdu box-pop / glow-stack / plain-captions styles for the edit.json pipeline.
3. 2-4 words per line, line changes on speech beats; hero word gets the accent colour or a white box.
4. Urdu in boxes is vertically centred (line-height 1.3 Noori / 1.15 Aslam, padding `16px 30px 8px`).
5. Safe zone: top 12%, bottom 25%, left 6%, right 14%. Check a full-res frame of the longest line.
6. Font must be real Jameel Noori Nastaleeq (`fonts/Urdu Fonts/JameelNooriNastaleeq-400.ttf`), not a Naskh look-alike.
