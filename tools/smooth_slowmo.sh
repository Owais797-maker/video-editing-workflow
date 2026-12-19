#!/usr/bin/env bash
# Smooth slow motion with RIFE frame interpolation (CPU, ~8 s per 1080p frame: use on short shots only).
# Usage: bash tools/smooth_slowmo.sh <in.mp4> <out.mp4> [factor 2|4] [start] [duration]
# factor 2 = 2x slower at 30 fps with real in-between frames. Output is silent, graded input recommended.
set -e
IN="$1"; OUT="$2"; F="${3:-2}"; SS="${4:-0}"; DUR="${5:-3}"; T=$(mktemp -d)
command -v rife-ncnn-vulkan >/dev/null || bash "$(dirname "$0")/setup_extras.sh"
mkdir -p "$T/in" "$T/out"
ffmpeg -v error -ss "$SS" -t "$DUR" -i "$IN" -vf fps=30 "$T/in/%06d.png"
N=$(ls "$T/in" | wc -l)
R=$(dirname "$(readlink -f "$(command -v rife-ncnn-vulkan)")")
(cd "$R" && ./rife-ncnn-vulkan -i "$T/in" -o "$T/out" -m rife-v4.6 -n $((N * F)) -j 1:4:2 >/dev/null 2>&1)
ffmpeg -v error -y -framerate 30 -i "$T/out/%08d.png" -c:v libx264 -crf 15 -pix_fmt yuv420p -r 30 "$OUT"
rm -rf "$T"; echo "$OUT"
