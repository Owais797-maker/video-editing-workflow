#!/usr/bin/env python3
"""Builds index.html for the Gissah / Imperial Valley talking-head edit."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(HERE, "../../Video Edits/Export/v1211/work")
words = json.load(open(os.path.join(W, "words.json")))
KEEP = json.load(open(os.path.join(W, "keep.json")))
DUR = round(sum(b - a for a, b in KEEP), 2)
seg_starts, o = [], 0
for a, b in KEEP:
    seg_starts.append(round(o, 2)); o += b - a

# Roman lines, token count = whisper words in that group; *word* = hero
LINES = [
    "To *2021* mein", "Kuwaiti brand *GISSAH* ne", "ek aisa perfume launch kiya",
    "jis ne *OUD* ki poori", "*meaning* hi badal di!", "And *why* is that so?",
    "Because *OUD* aisa perfume hai", "jo har koi use nahi kar sakta", "because it's very *hot*",
    "aur logon bohat *STRONG* lagta hai", "aur woh kehte hain sirf ise", "*WINTER* mein use kar sakte hain",
    "Lekin phir *GISSAH* ne", "ek aisa perfume launch kiya", "jo ke hai *IMPERIAL* *VALLEY*",
    "And it was one of their", "*BEST* *SELLING* article from 2021", "that means ab tak",
    "le ke woh perfume *SALE* ho raha hai", "un ke paas", "aur bohat hi *acha* sale ho raha hai!",
]
groups, i = [], 0
for ln in LINES:
    toks = ln.split()
    g = []
    for t in toks:
        w = words[i]; i += 1
        g.append((t.strip("*"), t.startswith("*"), w[1]))
    groups.append(g)
assert i == len(words), (i, len(words))

cap_html, cap_js = [], []
for k, g in enumerate(groups):
    start = g[0][2]
    end = groups[k + 1][0][2] if k + 1 < len(groups) else DUR
    spans = "".join(
        f'<span class="cw{" hero" if h else ""}" data-t="{t:.2f}">{w}</span> ' for w, h, t in g)
    cap_html.append(f'<div class="cg" id="c{k}">{spans}</div>')
    cap_js.append([k, round(start, 2), round(end, 2)])

html = open(os.path.join(HERE, "template.html")).read()
html = html.replace("{{DUR}}", str(DUR)).replace("{{CAPS}}", "\n        ".join(cap_html))
html = html.replace("{{CAPJS}}", json.dumps(cap_js)).replace("{{SEGS}}", json.dumps(seg_starts))
open(os.path.join(HERE, "index.html"), "w").write(html)
print("ok", DUR, len(groups))
