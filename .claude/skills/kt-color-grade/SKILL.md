---
name: kt-color-grade
description: Colour correct and grade footage: bright/cinematic/warm/punchy looks plus sharpening, denoise for low-light phone clips, and iPhone HDR to SDR conversion. Use for every clip before it goes into a video (owner rule: never raw footage), or when footage looks dark, dull, flat or washed out.
---

# Colour grade

`bash tools/fx.sh grade <in> <out.mp4> <look> [hd]`
- `bright` = house grade (contrast 1.1, saturation 1.28) for products, shop and farm daylight. Default.
- `cinematic` = slightly teal-warm, rolled-off highlights, for story/emotional pieces.
- `warm` = golden, for evening/feeding clips and people.
- `punchy` = strong contrast + colour for hooks and fast promos.
- add `hd` for dark / low-light / old phone clips (light denoise before sharpening).

iPhone HDR (HLG/bt2020, check `ffprobe -show_streams | grep color_transfer`): FIRST `bash tools/fx.sh sdr in.mov out.mp4`,
then grade, and render HyperFrames with `--sdr` (HDR makes HyperFrames drop all overlays).
Always compare one frame before/after (`ffmpeg -ss 1 -i x -frames:v 1 f.jpg`); skin must stay natural, never orange.
For HyperFrames projects, grade clips with ffmpeg before copying them into `assets/video` (scale/crop 1080x1920, `-g 15`, `-an`).
