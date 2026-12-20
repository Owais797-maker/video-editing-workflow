#!/usr/bin/env bash
# Owner CONFIRMED (2026-12-20, "yeh confirm hai"): his raw phone vocal kept natural (no denoise), light crisp
# studio EQ + punchy compression (slow attack + 35% parallel), tiny short room, his Lexis ping-pong
# (14% / 762 ms / 60%, even L/R), -12.5 LUFS. Usage: naat_rawpunch.sh <in> <out-base> [delay_ms=762]
set -e
IN="$1"; OUT="$2"; D=${3:-762}
ffmpeg -nostdin -v error -y -i "$IN" -filter_complex "[0:a]aformat=channel_layouts=mono,aresample=48000,highpass=f=80,equalizer=f=350:t=q:w=1.2:g=-2.5,equalizer=f=120:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=2.5,equalizer=f=10000:t=h:w=0.7:g=2,deesser=i=0.45,acompressor=threshold=-20dB:ratio=3.5:attack=18:release=120:makeup=3:knee=4,asplit=2[x][y];[y]acompressor=threshold=-35dB:ratio=8:attack=2:release=80:makeup=8[py];[x][py]amix=inputs=2:weights=1 0.35:normalize=0,apad=pad_dur=4,asplit=4[d][el][er][r];[el]aecho=0.001:1:$D|$((D*3))|$((D*5))|$((D*7)):0.14|0.0504|0.0181|0.0065[L0];[er]aecho=0.001:1:$((D*2))|$((D*4))|$((D*6))|$((D*8)):0.14|0.0504|0.0181|0.0065[R0];[L0][R0]join=inputs=2:channel_layout=stereo[pp];[r]aecho=0.8:0.7:17|29|43|61|83:0.3|0.25|0.2|0.14|0.08,highpass=f=300,lowpass=f=8000,volume=0.12,aformat=channel_layouts=stereo[rv];[d]aformat=channel_layouts=stereo[ds];[ds][pp][rv]amix=inputs=3:normalize=0,alimiter=limit=0.8:attack=3:release=50,loudnorm=I=-12.5:TP=-1.2:LRA=5" -ar 44100 "$OUT.wav"
ffmpeg -nostdin -v error -y -i "$OUT.wav" -c:a aac -b:a 256k "$OUT.m4a"; echo "$OUT.wav"
