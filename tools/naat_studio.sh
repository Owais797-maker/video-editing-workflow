#!/usr/bin/env bash
# Owner's naat studio sound (2026-12-20, v2 "soft, no noise"): DeepFilterNet clean (-a 40) + gentle gate, warm soft EQ, smooth compressor,
# his Lexis echo settings (level 22%, delay 728 ms, feedback 42%) as ping-pong L/R, small hall, -12 LUFS.
# Usage: bash tools/naat_studio.sh <in audio> <out base path without extension>  -> .wav + .m4a
set -e
IN="$1"; OUT="$2"; T=$(mktemp -d)
command -v deep-filter >/dev/null || bash "$(dirname "$0")/setup_extras.sh" >/dev/null
ffmpeg -v error -y -i "$IN" -vn -ar 48000 -ac 1 "$T/in.wav"
deep-filter -a 40 -o "$T/df" "$T/in.wav" >/dev/null 2>&1
ffmpeg -v error -y -i "$T/df/in.wav" -filter_complex "[0:a]highpass=f=80,agate=threshold=0.012:ratio=2:attack=5:release=250:range=0.25,deesser=i=0.5,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=2800:t=q:w=1.2:g=1.2,equalizer=f=5500:t=q:w=1.5:g=-2.5,equalizer=f=12000:t=h:w=0.7:g=1,acompressor=threshold=-22dB:ratio=2.5:attack=12:release=180:makeup=2.5:knee=6,apad=pad_dur=3.5,asplit=4[d][a][b][r];[a]aecho=0.001:1:728|2184|3640:0.22|0.0388|0.0068[l];[b]aecho=0.001:1:1456|2912:0.0924|0.0163[rr];[r]aecho=0.8:0.75:41|59|83|113|151:0.3|0.26|0.22|0.18|0.14,highpass=f=220,lowpass=f=7500,volume=0.35[rv];[d]pan=stereo|c0=c0|c1=c0[ds];[l]pan=stereo|c0=c0|c1=0.2*c0[ls];[rr]pan=stereo|c0=0.2*c0|c1=c0[rs];[rv]pan=stereo|c0=c0|c1=c0[rvs];[ds][ls][rs][rvs]amix=inputs=4:normalize=0,acompressor=threshold=-14dB:ratio=2:attack=20:release=200,loudnorm=I=-13:TP=-1.5:LRA=10" -ar 48000 "$OUT.wav"
ffmpeg -v error -y -i "$OUT.wav" -c:a aac -b:a 256k "$OUT.m4a"
rm -rf "$T"; echo "$OUT.wav"
