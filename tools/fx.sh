#!/usr/bin/env bash
# Small ffmpeg helpers used by the editing skills (.claude/skills/kt-*). Usage:
#   tools/fx.sh clean  in.(wav|mp4) out.wav            # voice clean-up: rumble/hiss/noise out, de-ess, -15 LUFS
#   tools/fx.sh grade  in.mp4 out.mp4 [bright|cinematic|warm|punchy] [hd]   # colour grade + sharpen (hd = also denoise)
#   tools/fx.sh sdr    in.mov out.mp4                  # iPhone HDR (HLG/PQ) -> SDR bt709, same size
#   tools/fx.sh duck   voice.wav music.wav out.wav [music_db]   # music under the voice, ducks while speaking
#   tools/fx.sh loud   in.mp4                          # print integrated loudness (target -14..-16 LUFS)
set -euo pipefail
cmd=${1:?}; shift
case "$cmd" in
  clean)
    ffmpeg -v error -y -i "$1" -vn -af "highpass=f=80,lowpass=f=14000,afftdn=nf=-25:tn=1,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000" "$2" ;;
  grade)
    case "${3:-bright}" in
      bright)    g="eq=contrast=1.1:saturation=1.28:brightness=0.03:gamma=0.97" ;;
      cinematic) g="eq=contrast=1.12:saturation=1.12:gamma=0.95,colorbalance=rs=.04:bs=-.04:rh=.03:bh=-.03,curves=all='0/0.03 0.5/0.48 1/0.97'" ;;
      warm)      g="eq=contrast=1.08:saturation=1.2:brightness=0.02,colorbalance=rs=.06:gs=.01:bs=-.05:rm=.03:bm=-.03" ;;
      punchy)    g="eq=contrast=1.18:saturation=1.38:gamma=0.95,curves=all='0/0 0.25/0.21 0.75/0.8 1/1'" ;;
      *) echo "look: bright|cinematic|warm|punchy"; exit 1 ;;
    esac
    dn=""; [ "${4:-}" = hd ] && dn="hqdn3d=2:1.5:3:3,"
    ffmpeg -v error -y -i "$1" -vf "${dn}${g},unsharp=5:5:0.8" -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p -c:a copy "$2" ;;
  sdr)
    ffmpeg -v error -y -i "$1" -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" -c:v libx264 -crf 15 -preset medium -c:a copy "$2" ;;
  duck)
    db=${4:--20}
    ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "[1:a]volume=${db}dB,aloop=loop=-1:size=2e9[m];[0:a]asplit[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5" -ar 48000 "$3" ;;
  loud)
    ffmpeg -v info -i "$1" -af ebur128 -f null - 2>&1 | grep -A3 "Integrated loudness" | grep " I:" ;;
  *) echo "unknown: $cmd"; exit 1 ;;
esac
