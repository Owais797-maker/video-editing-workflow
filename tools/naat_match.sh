#!/usr/bin/env bash
# Owner's REFERENCE naat sound (2026-12-20, "next audio isi tarah ho"), measured from his studio-grade
# "Mere Aqa ki jin par nazar hai" export (Raw/naat-status-4):
#   -13.5 LUFS, true peak -3.7 dBFS, LRA 3.1 LU (heavily, smoothly compressed: every word at the same level)
#   nearly MONO (L/R correlation 0.99, side -23 dB): no wide ping-pong
#   one soft MONO echo at ~500 ms (both channels equal), light room/hall
#   WARM, DARK tone: energy in 150-1000 Hz, 1-2.5 kHz -11 dB, 2.5-5 kHz -15 dB, 5-8 kHz -22 dB (no harsh air)
# Usage: bash tools/naat_match.sh <in audio> <out base path>  -> .wav + .m4a
set -e
IN="$1"; OUT="$2"; T=$(mktemp -d)
command -v deep-filter >/dev/null || bash "$(dirname "$0")/setup_extras.sh" >/dev/null
ffmpeg -v error -y -i "$IN" -vn -ar 48000 -ac 1 "$T/in.wav"
deep-filter -a 40 -o "$T/df" "$T/in.wav" >/dev/null 2>&1
ffmpeg -v error -y -i "$T/df/in.wav" -filter_complex "[0:a]highpass=f=90,agate=threshold=0.012:ratio=2:attack=5:release=250:range=0.25,deesser=i=0.55,equalizer=f=250:t=q:w=1:g=2,equalizer=f=600:t=q:w=1.2:g=1.5,equalizer=f=3500:t=q:w=1.4:g=-2,equalizer=f=7000:t=h:w=0.7:g=-4,lowpass=f=15000,acompressor=threshold=-14dB:ratio=6:attack=3:release=80:makeup=1,acompressor=threshold=-26dB:ratio=3.5:attack=15:release=220:makeup=5:knee=6,apad=pad_dur=2.5,asplit=3[d][e][r];[e]aecho=0.001:1:500|1000|1500:0.24|0.08|0.027,highpass=f=300,lowpass=f=5000[ec];[r]adelay=20,aecho=0.8:0.8:29|43|61|83|109|139:0.3|0.27|0.23|0.19|0.15|0.11,highpass=f=250,lowpass=f=6000,volume=0.3[rv];[d][ec][rv]amix=inputs=3:normalize=0,alimiter=limit=0.66:attack=5:release=80,loudnorm=I=-13.5:TP=-3.5:LRA=4" -ar 44100 -ac 2 "$OUT.wav"
ffmpeg -v error -y -i "$OUT.wav" -c:a aac -b:a 256k "$OUT.m4a"
rm -rf "$T"; echo "$OUT.wav"
