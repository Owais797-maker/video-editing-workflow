#!/usr/bin/env bash
# Owner's favourite "crisp" naat vocal (2026-12-20, sher-8436 "maa" verse): DeepFilterNet clean,
# soft-warm EQ, 3-stage compression (bold), Lexis-style ping-pong echo (default 14% / 762 ms / 60%
# feedback, split L/R evenly), light hall reverb, -13 LUFS.
# Usage: naat_crisp.sh <in> <out-base> [delay_ms=762] [level=0.14] [feedback=0.6] [pingpong=1]
# pingpong=0 -> voice only (talking clips: no echo, no reverb, -14 LUFS).
set -e
IN="$1"; OUT="$2"; D=${3:-762}; G=${4:-0.14}; F=${5:-0.6}; PP=${6:-1}; T=$(mktemp -d)
command -v deep-filter >/dev/null || bash "$(dirname "$0")/setup_extras.sh" >/dev/null
ffmpeg -nostdin -v error -y -i "$IN" -vn -ar 48000 -ac 1 "$T/in.wav"
deep-filter -a 45 -o "$T/df" "$T/in.wav" >/dev/null 2>&1
V="highpass=f=90,agate=threshold=0.01:ratio=2:attack=5:release=300:range=0.2,deesser=i=0.6,equalizer=f=200:t=q:w=1:g=2.5,equalizer=f=450:t=q:w=1.2:g=-1,equalizer=f=3000:t=q:w=1.4:g=-1.5,equalizer=f=6500:t=h:w=0.7:g=-4,lowpass=f=13000,acompressor=threshold=-18dB:ratio=4:attack=5:release=120:makeup=2:knee=6,acompressor=threshold=-30dB:ratio=3:attack=20:release=250:makeup=5:knee=8"
if [ "$PP" = 0 ]; then
  ffmpeg -nostdin -v error -y -i "$T/df/in.wav" -af "$V,equalizer=f=3000:t=q:w=1.4:g=1.5,alimiter=limit=0.8,loudnorm=I=-14:TP=-1.5:LRA=5" -ar 44100 -ac 2 "$OUT.wav"
else
  g() { python3 -c "print('|'.join(f'{$G*$F**(2*i+$1):.4f}' for i in range(4)))"; }
  LT="$D|$((D*3))|$((D*5))|$((D*7))"; RT="$((D*2))|$((D*4))|$((D*6))|$((D*8))"; GA=$(g 0)
  ffmpeg -nostdin -v error -y -i "$T/df/in.wav" -filter_complex "[0:a]$V,apad=pad_dur=4,asplit=4[d][el][er][r];[el]aecho=0.001:1:$LT:$GA[L0];[er]aecho=0.001:1:$RT:$GA[R0];[L0][R0]join=inputs=2:channel_layout=stereo,highpass=f=200,lowpass=f=7000[pp];[r]adelay=30,aecho=0.8:0.85:41|67|97|131|173|223|281|347|421|503:0.32|0.3|0.27|0.24|0.21|0.18|0.15|0.12|0.09|0.07,aecho=0.8:0.8:53|89|127:0.35|0.25|0.18,highpass=f=250,lowpass=f=5000,volume=0.2,aformat=channel_layouts=stereo[rv];[d]aformat=channel_layouts=stereo[ds];[ds][pp][rv]amix=inputs=3:normalize=0,acompressor=threshold=-12dB:ratio=2:attack=10:release=150:makeup=1,alimiter=limit=0.7:attack=5:release=80,loudnorm=I=-13:TP=-2.5:LRA=3" -ar 44100 "$OUT.wav"
fi
ffmpeg -nostdin -v error -y -i "$OUT.wav" -c:a aac -b:a 256k "$OUT.m4a"
rm -rf "$T"; echo "$OUT.wav"
