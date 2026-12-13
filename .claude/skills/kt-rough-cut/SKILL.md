---
name: kt-rough-cut
description: Rough cut a talking clip from its transcript: removes stumbles, filler sounds (umm, aaa), retakes, false starts and every pause, so hours of manual cutting take minutes. Use when the owner sends raw talking footage (customer feedback, shop talk, reseller clips) or says gaps/pauses/retakes kaat do, rough cut, faltu hissa nikal do.
---

# Rough cut (stumbles, retakes, pauses)

1. Transcribe: `python3 tools/transcribe.py <clip> --project <p> --language ur` (use `--model large-v3` for unclear speech).
2. Dry run first and read the list of removed words:
   `python3 tools/rough_cut.py <clip> <transcript.json> --dry` (add `--db -30` in a noisy shop, `--gap 0.15` for a calmer pace).
   - fillers are listed in `FILLERS` inside the script; retakes = the same 2-6 words said twice in a row (first take dropped);
     false start = a sentence that the next sentence repeats and finishes.
3. Render: `python3 tools/rough_cut.py <clip> <transcript.json> -o "Video Edits/Export/<p>/work/<name>-rc.mp4"`.
4. LISTEN to every join (whisper timing can be ~0.1 s off): extract a few joins with ffmpeg or run `earshot describe`.
   If a word got clipped, re-run with a bigger `--pad 0.09`.
5. Re-transcribe the cut file before making captions (timings changed).

Never cut a word that changes the meaning; if a sentence is a real retake with different wording, keep the better take
by hand (trim with ffmpeg `-ss/-to`). For AI voice-overs use `kt-silence-cut` instead.
