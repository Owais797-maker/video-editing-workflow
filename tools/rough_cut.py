#!/usr/bin/env python3
"""Rough cut from a word-level transcript: drops silences, filler sounds and retakes, then joins the keepers.

    python3 tools/rough_cut.py <clip> <transcript.json> [-o out.mp4] [--gap 0.12] [--pad 0.06] [--dry]

transcript.json = tools/transcribe.py output (segments[].words[] with start/end/text).
- silence: any gap between words longer than --gap is closed down to 2*pad.
- fillers: umm/uhh/aaa/ہمم/اں ... are dropped (FILLERS below; extend if needed).
- retakes: when a run of 2-6 words is said again right after (the speaker restarted), the FIRST take is dropped.
  Also a segment that is a prefix of the next segment (false start) is dropped.
--dry prints the cut list (kept ranges + what was removed) without rendering. Always check the result by ear/eye:
whisper word timing can be off by ~0.1 s, so listen to every join before using the cut in an edit.
"""
import argparse, json, re, subprocess, sys

FILLERS = {"um", "umm", "uh", "uhh", "uhm", "aa", "aaa", "hmm", "hm", "ah", "eh", "erm",
           "ام", "اں", "آں", "ہمم", "ہم م", "اوں", "ااا", "آ", "ہاں ہاں"}


def norm(t):
    return re.sub(r"[^\w؀-ۿ]", "", t.lower())


def load_words(path):
    d = json.load(open(path))
    segs = d["segments"] if "segments" in d else [d]
    out = []
    for si, s in enumerate(segs):
        for w in s.get("words", []):
            if w["end"] > w["start"]:
                out.append({"s": w["start"], "e": w["end"], "t": w["text"].strip(), "n": norm(w["text"]), "seg": si})
    return out, segs


def mark(words, segs):
    drop = [None] * len(words)
    for i, w in enumerate(words):
        if w["n"] in FILLERS or not w["n"]:
            drop[i] = "filler"
    # repeated n-gram restarts: words[i:i+k] == words[i+k:i+2k] -> drop first take
    n = len(words)
    for k in range(6, 1, -1):
        for i in range(n - 2 * k + 1):
            a = [words[j]["n"] for j in range(i, i + k)]
            b = [words[j]["n"] for j in range(i + k, i + 2 * k)]
            if a == b and all(x is None for x in drop[i:i + k]):
                for j in range(i, i + k):
                    drop[j] = "retake"
    # false start: a segment whose words are a prefix of the next segment
    by_seg = {}
    for i, w in enumerate(words):
        by_seg.setdefault(w["seg"], []).append(i)
    keys = sorted(by_seg)
    for a, b in zip(keys, keys[1:]):
        A = [words[i]["n"] for i in by_seg[a]]
        B = [words[i]["n"] for i in by_seg[b]]
        if 1 <= len(A) < len(B) and B[:len(A)] == A:
            for i in by_seg[a]:
                drop[i] = drop[i] or "false-start"
    return drop


def ranges(words, drop, gap, pad):
    keep = []
    for w, d in zip(words, drop):
        if d:
            continue
        s, e = max(0.0, w["s"] - pad), w["e"] + pad
        if keep and s - keep[-1][1] <= gap:
            keep[-1][1] = e
        else:
            keep.append([s, e])
    return keep


def silences(clip, gap, db):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", clip, "-vn", "-af", f"silencedetect=n={db}dB:d={gap}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return list(zip(st, en))


def subtract(keep, sil, pad):
    """Whisper stretches words over pauses, so also cut real (audio) silences inside the kept ranges."""
    out = []
    for s, e in keep:
        cur = s
        for a, b in sil:
            a2, b2 = a + pad, b - pad
            if b2 - a2 <= 0 or b2 <= cur or a2 >= e:
                continue
            if a2 > cur:
                out.append([cur, a2])
            cur = max(cur, b2)
        if e - cur > 0.05:
            out.append([cur, e])
    return out


def render(clip, keep, out):
    has_v = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=index",
                            "-of", "csv=p=0", clip], capture_output=True, text=True).stdout.strip() != ""
    parts, labels = [], ""
    for i, (s, e) in enumerate(keep):
        f = 0.012
        if has_v:
            parts.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{i}]")
        parts.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d={f},"
                     f"afade=t=out:st={max(0, e - s - f):.3f}:d={f}[a{i}]")
        labels += (f"[v{i}]" if has_v else "") + f"[a{i}]"
    parts.append(f"{labels}concat=n={len(keep)}:v={1 if has_v else 0}:a=1" + ("[v][a]" if has_v else "[a]"))
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", clip, "-filter_complex", ";".join(parts)]
    cmd += (["-map", "[v]", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p"] if has_v else [])
    cmd += ["-map", "[a]", "-c:a", "aac" if out.endswith(".mp4") else "pcm_s16le", "-ar", "48000", out]
    subprocess.run(cmd, check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip"); ap.add_argument("transcript")
    ap.add_argument("-o", "--out"); ap.add_argument("--gap", type=float, default=0.12)
    ap.add_argument("--pad", type=float, default=0.06); ap.add_argument("--dry", action="store_true")
    ap.add_argument("--db", type=float, default=-35, help="silence threshold (raise to -30 for noisy shops)")
    a = ap.parse_args()
    words, segs = load_words(a.transcript)
    if not words:
        sys.exit("no words in transcript")
    drop = mark(words, segs)
    keep = subtract(ranges(words, drop, a.gap, a.pad), silences(a.clip, a.gap + 2 * a.pad, a.db), a.pad)
    removed = [f"{w['s']:.2f} {d}: {w['t']}" for w, d in zip(words, drop) if d]
    total = words[-1]["e"] - words[0]["s"]
    kept = sum(e - s for s, e in keep)
    print(f"{len(keep)} pieces, {total:.1f}s -> {kept:.1f}s; removed {len(removed)} words")
    for r in removed:
        print("  -", r)
    if a.dry:
        print(json.dumps([[round(s, 3), round(e, 3)] for s, e in keep]))
        return
    out = a.out or re.sub(r"\.\w+$", "", a.clip) + "-roughcut.mp4"
    render(a.clip, keep, out)
    print("->", out)


if __name__ == "__main__":
    main()
