#!/usr/bin/env python3
"""Deeni (religious) post in the owner's chosen mizaaj (styles/deeni-posts/style.md).

    python3 tools/posts/deeni_post.py tools/posts/deeni/<name>.json [out.jpg]

JSON fields:
  banner_num  "3"                      big number in the olive ribbon (optional)
  banner      ["رجب المرجب", "یومِ وصال"]   1-2 lines next to the number
  pre         "حضرت سیّدنا"            small line above the title
  title       "اُویس قرنی"             huge navy Aslam title
  title_sub   "بن عامر"               small word tucked into the title (optional)
  honor       "علیہ الرحمہ"            small honorific under the title end (optional)
  body        ["line", ...]            Nastaleeq lines in olive gold, centred
  art         "dome" | "none"          faded line illustration bottom-left (default dome)
  photo       "path.jpg"               optional real photo instead of the line art (fades into white)
Output: 1080x1350 at scale 3 (3240x4050) JPG, KT logo + name in the footer (posts may carry KT branding).
"""
import json, os, subprocess, sys, tempfile, pathlib, base64

ROOT = pathlib.Path(__file__).resolve().parents[2]
F = ROOT / "fonts"


def b64(p):
    return base64.b64encode(open(p, "rb").read()).decode()


def font(name, path):
    return f'@font-face{{font-family:"{name}";src:url(data:font/ttf;base64,{b64(path)});}}'


DOME = """<svg viewBox="0 0 600 520" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="#8a7a3a" stroke-width="3" stroke-linecap="round">
<path d="M150 250 Q150 110 300 80 Q450 110 450 250"/><path d="M300 80 V40"/><circle cx="300" cy="32" r="8"/>
<path d="M120 250 H480 V500 H120 Z"/><path d="M250 500 V380 Q250 330 300 320 Q350 330 350 380 V500"/>
<path d="M160 330 Q160 300 185 295 Q210 300 210 330 V400 H160 Z"/><path d="M390 330 Q390 300 415 295 Q440 300 440 330 V400 H390 Z"/>
<path d="M40 500 V200 M25 200 H55 M40 200 Q40 160 40 150 M40 150 L32 170 H48 Z"/><path d="M560 500 V200 M545 200 H575 M560 150 L552 170 H568 Z M560 170 V200"/>
<path d="M0 500 H600"/></svg>"""


def html(d):
    fonts = (font("Aslam", F / "Urdu Fonts/Aslam-400.ttf") + font("Noori", F / "Urdu Fonts/JameelNooriNastaleeq-400.ttf")
             + font("Amiri", F / "Arabic Fonts/Amiri-700.ttf") + font("MB", ROOT / "fonts/Subtitle Fonts/Montserrat-800.ttf"))
    strip = b64(ROOT / "assets/logos/kt-strip-en-hd.png")
    art = ""
    if d.get("photo"):
        art = f'<div class="photo" style="background-image:url(data:image/jpeg;base64,{b64(d["photo"])})"></div>'
    elif d.get("art", "dome") == "dome":
        art = f'<div class="art">{DOME}</div>'
    banner = ""
    if d.get("banner"):
        num = f'<span class="bn">{d["banner_num"]}</span>' if d.get("banner_num") else ""
        lines = "".join(f"<div>{l}</div>" for l in d["banner"])
        banner = f'<div class="rib"><div class="rin">{num}<span class="bl">{lines}</span></div></div>'
    sub = f'<span class="tsub">{d["title_sub"]}</span>' if d.get("title_sub") else ""
    honor = f'<div class="honor">{d["honor"]}</div>' if d.get("honor") else ""
    body = "".join(f'<div class="ln">{l}</div>' for l in d.get("body", []))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{fonts}
*{{margin:0;padding:0;box-sizing:border-box}}
html{{width:1080px;height:1350px;overflow:hidden}}
body{{width:1080px;height:1350px;direction:rtl;background:#f4f3ef;overflow:hidden;position:relative;font-family:Noori}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#ffffff 0%,#f1f0eb 60%,#e4e2da 100%)}}
.wm{{position:absolute;font-family:Amiri;color:#000;opacity:.045;white-space:nowrap}}
.rib{{position:absolute;top:92px;left:50%;transform:translateX(-50%);filter:drop-shadow(0 10px 18px rgba(60,50,10,.35))}}
.rin{{display:flex;align-items:center;gap:26px;padding:10px 90px 4px;color:#fff;background:linear-gradient(180deg,#8f8233 0%,#5f5418 55%,#4a410f 100%);
 clip-path:polygon(0 50%,7% 0,93% 0,100% 50%,93% 100%,7% 100%);border-top:3px solid #c9b860}}
.bn{{font-family:MB;font-size:118px;line-height:1;direction:ltr;padding-bottom:8px}}
.bl{{font-family:Aslam;font-size:52px;line-height:1.2;text-align:right;white-space:nowrap}}
.tt{{position:absolute;top:300px;left:0;right:0;text-align:center}}
.pre{{font-family:Aslam;font-size:44px;color:#1c2f45;opacity:.9}}
.title{{font-family:Aslam;font-size:170px;line-height:1.05;color:#1c2f45;text-shadow:0 6px 0 #fff,0 14px 30px rgba(28,47,69,.25);white-space:nowrap}}
.tsub{{font-family:Aslam;font-size:62px;vertical-align:top;margin:0 6px;color:#1c2f45}}
.honor{{font-family:Amiri;font-size:40px;color:#1c2f45;margin-top:-6px}}
.body{{position:absolute;top:620px;left:70px;right:70px;text-align:center}}
.ln{{font-family:Noori;font-size:57px;line-height:1.72;background:linear-gradient(180deg,#7d6f22,#4b4210);-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(0 2px 0 rgba(255,255,255,.9))}}
.art{{position:absolute;left:-30px;bottom:110px;width:520px;opacity:.28;-webkit-mask-image:linear-gradient(90deg,#000 40%,transparent 100%)}}
.photo{{position:absolute;left:-40px;bottom:100px;width:600px;height:560px;background-size:cover;background-position:center;
 -webkit-mask-image:radial-gradient(ellipse at 30% 60%,#000 35%,transparent 72%);opacity:.9}}
.ft2{{position:absolute;left:150px;right:150px;bottom:34px;height:190px;background:#000;border-radius:28px;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.3);border-bottom:6px solid #e10600}}
.ft2 img{{width:100%;height:100%;object-fit:cover}}
.ft{{position:absolute;left:60px;right:60px;bottom:34px;height:96px;border-radius:60px;display:flex;align-items:center;gap:22px;padding:0 14px 0 40px;
 background:linear-gradient(90deg,#1c2f45 0%,#2c4a66 50%,#5f5418 100%);box-shadow:0 12px 30px rgba(28,47,69,.3)}}
.ft img{{width:118px;height:118px;border-radius:50%;background:#fff;border:5px solid #fff;margin-top:-26px;box-shadow:0 8px 20px rgba(0,0,0,.25)}}
.ft span{{white-space:nowrap}}
.ft .n{{font-family:Aslam;font-size:50px;color:#fff;line-height:1.2;padding-top:8px}}
.ft .s{{font-family:MB;font-size:20px;letter-spacing:.22em;color:#e8d98a;direction:ltr;margin-right:auto}}
.ft .u{{font-family:Noori;font-size:36px;padding-top:6px;color:#fff;opacity:.9}}
</style></head><body><div class="bg"></div>
<div class="wm" style="font-size:300px;top:120px;left:-120px;transform:rotate(-12deg)">بسم الله الرحمن الرحيم</div>
<div class="wm" style="font-size:240px;top:820px;left:300px;transform:rotate(8deg)">سبحان الله</div>
{art}{banner}
<div class="tt"><div class="pre">{d.get("pre","")}</div><div class="title">{d["title"]}{sub}</div>{honor}</div>
<div class="body">{body}</div>
<div class="ft2"><img src="data:image/png;base64,{strip}"></div>
</body></html>"""


def main():
    src = sys.argv[1]
    d = json.load(open(src))
    out = sys.argv[2] if len(sys.argv) > 2 else str(pathlib.Path(src).with_suffix(".jpg"))
    tmp = tempfile.mkdtemp()
    h = os.path.join(tmp, "p.html"); open(h, "w").write(html(d))
    scale = int(os.environ.get("POST_SCALE", "3"))
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:1080,height:1350}},deviceScaleFactor:{scale}}});
await p.goto('file://{h}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({{path:'{tmp}/o.png'}});await b.close();}})();"""
    open(os.path.join(tmp, "r.js"), "w").write(js)
    subprocess.run(["node", os.path.join(tmp, "r.js")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/o.png", "-q:v", "2", out], check=True)
    print(out)


if __name__ == "__main__":
    main()
