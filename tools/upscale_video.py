#!/usr/bin/env python3
"""AI-upscale a low-res clip (e.g. a WhatsApp video) to 1080x1920 with Real-ESRGAN general-x4v3 (BSD-3).

    python3 tools/upscale_video.py in.mp4 out.mp4 --ss 2 --t 3      # one segment, silent, 30 fps

CPU speed is ~5 s per frame at 474x850, so upscale only the seconds you will use.
Model (5 MB): assets/models/realesr-general-x4v3.pth (downloaded on first use, git-ignored).
"""
import argparse
import subprocess
import urllib.request
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parent.parent
MODEL = R / "assets/models/realesr-general-x4v3.pth"
URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth"

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out")
ap.add_argument("--ss", type=float, default=0)
ap.add_argument("--t", type=float, default=None)
ap.add_argument("--w", type=int, default=1080)
ap.add_argument("--h", type=int, default=1920)
a = ap.parse_args()

import torch
from spandrel import ModelLoader

if not MODEL.exists():
    MODEL.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(URL, MODEL)
m = ModelLoader().load_from_file(str(MODEL)).model.eval()
torch.set_num_threads(max(1, __import__("os").cpu_count() or 1))

probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", a.src], capture_output=True, text=True).stdout.strip().split(",")
w, h = int(probe[0]), int(probe[1])
cut = ["-ss", str(a.ss)] + (["-t", str(a.t)] if a.t else [])
dec = subprocess.Popen(["ffmpeg", "-v", "error", *cut, "-i", a.src, "-r", "30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w*4}x{h*4}", "-r", "30",
                        "-i", "-", "-vf", f"scale={a.w}:{a.h}:flags=lanczos:force_original_aspect_ratio=increase,crop={a.w}:{a.h}",
                        "-an", "-c:v", "libx264", "-crf", "14", "-g", "15", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
n = 0
while True:
    buf = dec.stdout.read(w * h * 3)
    if len(buf) < w * h * 3:
        break
    x = torch.from_numpy(np.frombuffer(buf, np.uint8).reshape(h, w, 3).astype(np.float32) / 255).permute(2, 0, 1)[None]
    with torch.no_grad():
        y = m(x)[0].permute(1, 2, 0).clamp(0, 1).numpy()
    enc.stdin.write((y * 255 + 0.5).astype(np.uint8).tobytes())
    n += 1
    if n % 30 == 0:
        print("frames", n, flush=True)
enc.stdin.close()
enc.wait()
print("done", n, "frames ->", a.out)
