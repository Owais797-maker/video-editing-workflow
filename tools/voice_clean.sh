#!/usr/bin/env bash
# AI noise removal with DeepFilterNet. Usage: bash tools/voice_clean.sh <in audio/video> <out.wav>
# Keeps timing (no cuts), 48 kHz mono, -15 LUFS. Then add studio EQ/comp/reverb as needed.
set -e
IN="$1"; OUT="$2"; T=$(mktemp -d)
command -v deep-filter >/dev/null || bash "$(dirname "$0")/setup_extras.sh"
ffmpeg -v error -y -i "$IN" -vn -ar 48000 -ac 1 "$T/a.wav"
deep-filter -o "$T/o" "$T/a.wav" >/dev/null 2>&1
ffmpeg -v error -y -i "$T/o/a.wav" -af "highpass=f=70,loudnorm=I=-15:TP=-1.5" -ar 48000 -ac 1 "$OUT"
rm -rf "$T"; echo "$OUT"
