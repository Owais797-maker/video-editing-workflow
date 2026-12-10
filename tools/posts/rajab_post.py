#!/usr/bin/env python3
"""Rajab ul Murajjab 1448 AH moon greeting post, locked white series (Noori + Aslam + Mehr + Montserrat/Poppins), emerald + gold.
NO_KT=1 -> version without the Khyber Traders bar."""
import json,os,re,subprocess
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[2]
F=lambda g: str(next(R.joinpath('fonts').rglob(g)))
fonts=[{"family":"Noori","path":F("JameelNooriNastaleeq-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Aslam","path":F("Aslam-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Mehr","path":F("MehrNastaliq-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Montserrat","path":F("Montserrat-900.ttf"),"weight":900,"style":"normal"},
 {"family":"Montserrat","path":F("Montserrat-500.ttf"),"weight":500,"style":"normal"},
 {"family":"Poppins","path":F("Poppins-600.ttf"),"weight":600,"style":"normal"},
 {"family":"Poppins","path":F("Poppins-800.ttf"),"weight":800,"style":"normal"}]
d=R/"Video Edits/Export/rajab-1448"; d.mkdir(parents=True,exist_ok=True)
EM="#0E6B4F"; ED="#073B2B"; GO="#C99A2E"; GL="#F2C94C"; INK="#1B1B1F"; RED="#D4203A"
# faint 8-point star pattern tile
star='<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120"><g fill="none" stroke="%23C99A2E" stroke-opacity=".16" stroke-width="1.4"><rect x="35" y="35" width="50" height="50"/><rect x="35" y="35" width="50" height="50" transform="rotate(45 60 60)"/><circle cx="60" cy="60" r="12"/></g></svg>'
css=f"""*{{margin:0;padding:0;box-sizing:border-box}}
#p{{position:absolute;inset:0;overflow:hidden;font-family:Poppins;color:{INK};background:radial-gradient(ellipse 85% 48% at 50% 40%,#FFFFFF 0%,#F6F4EC 55%,#E9E4D3 100%)}}
.pat{{position:absolute;inset:0;background:url('data:image/svg+xml;utf8,{star}');-webkit-mask:radial-gradient(ellipse 70% 60% at 50% 40%,transparent 30%,#000 80%)}}
.sheen{{position:absolute;inset:0;background:linear-gradient(115deg,transparent 42%,rgba(255,255,255,.55) 50%,transparent 58%)}}
.arch{{position:absolute;left:150px;right:150px;top:250px;height:850px;border-radius:390px 390px 40px 40px;border:4px solid {GO};opacity:.55}}
.arch2{{position:absolute;left:172px;right:172px;top:272px;height:806px;border-radius:370px 370px 30px 30px;border:1.5px solid {GO};opacity:.45}}
.top{{position:absolute;top:104px;left:0;right:0;text-align:center;font:500 21px Montserrat;letter-spacing:8px;color:#77777d}} .top b{{font-weight:900;color:{EM};letter-spacing:6px}}
.l1{{position:absolute;top:150px;left:30px;right:30px;text-align:center;direction:rtl;font:52px/1.6 Noori;color:#2a2a2e}} .l1 span{{color:{EM}}}
.moon{{position:absolute;left:290px;top:330px;width:500px;height:500px}}
.hero{{position:absolute;top:850px;left:0;right:0;text-align:center;direction:rtl;font:150px/1.35 Aslam;background:linear-gradient(180deg,{EM},{ED});-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 14px 18px rgba(14,107,79,.25))}}
.sub{{direction:rtl;font:70px/1.6 Noori;color:#2a2a2e;padding-top:14px}} .sub b{{font-weight:400;color:{GO}}}
.yr{{position:absolute;top:1160px;left:0;right:0;display:flex;flex-direction:row-reverse;justify-content:center;gap:24px;align-items:center}}
.yr .pill{{background:linear-gradient(180deg,{EM},{ED});color:#fff;border-radius:60px;padding:16px 40px 14px;display:flex;align-items:center;gap:20px;box-shadow:0 16px 30px rgba(7,59,43,.28);border:3px solid {GL}}}
.yr .n{{font:900 64px/1 Montserrat;letter-spacing:2px;color:{GL}}} .yr .h{{direction:rtl;font:52px/1.3 Noori}}
.mb{{position:absolute;top:1300px;left:0;right:0;text-align:center;direction:rtl;font:100px/1.6 Mehr;color:{RED};filter:drop-shadow(0 10px 14px rgba(212,32,58,.18))}}
.en{{position:absolute;top:1560px;left:0;right:0;text-align:center;font:800 40px Poppins;letter-spacing:3px;color:{INK}}} .en i{{font-style:normal;color:{GO}}}
.dv{{position:absolute;top:1530px;left:50%;width:180px;margin-left:-90px;height:4px;border-radius:2px;background:linear-gradient(90deg,transparent,{GO},transparent)}}
.kt{{position:absolute;left:44px;right:44px;top:1700px;height:118px;border-radius:60px;background:#1B1B1F;display:flex;align-items:center;padding:0 26px 0 22px;gap:20px;box-shadow:0 14px 30px rgba(0,0,0,.18)}}
.kt img{{height:74px;margin-left:20px}} .kt .ph{{margin-left:auto;display:flex;align-items:center;gap:10px;background:#FFD400;color:#1B1B1F;border-radius:40px;padding:14px 24px;font:900 32px Montserrat;letter-spacing:.5px}}
.ft{{position:absolute;bottom:22px;left:0;right:0;text-align:center;font:500 14px Montserrat;letter-spacing:5px;color:#8a8a90}}"""
moon=f'''<svg class="moon" viewBox="0 0 500 500"><defs>
<radialGradient id="g" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#FFE9A3"/><stop offset=".55" stop-color="{GL}"/><stop offset="1" stop-color="{GO}"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#F2C94C" stop-opacity=".45"/><stop offset="1" stop-color="#F2C94C" stop-opacity="0"/></radialGradient>
<mask id="cm"><rect width="500" height="500" fill="#fff"/><circle cx="300" cy="215" r="160" fill="#000"/></mask></defs>
<circle cx="250" cy="250" r="245" fill="url(#glow)"/>
<circle cx="230" cy="260" r="185" fill="url(#g)" mask="url(#cm)"/>
<g fill="{GO}"><path d="M372 300 l9 22 24 2 -18 15 6 23 -21 -13 -21 13 6 -23 -18 -15 24 -2z"/><path d="M405 200 l5 12 13 1 -10 8 3 13 -11 -7 -11 7 3 -13 -10 -8 13 -1z" opacity=".8"/><path d="M330 395 l4 9 10 1 -8 6 3 10 -9 -6 -9 6 3 -10 -8 -6 10 -1z" opacity=".7"/></g>
<g stroke="{GO}" stroke-width="2"><line x1="120" y1="0" x2="120" y2="70"/><line x1="395" y1="0" x2="395" y2="40"/></g>
<g fill="{EM}"><path d="M104 70 h32 l6 14 v40 l-6 12 h-32 l-6 -12 v-40z"/><path d="M381 40 h28 l5 12 v34 l-5 10 h-28 l-5 -10 v-34z"/></g>
<g fill="{GL}" opacity=".9"><rect x="110" y="86" width="20" height="36" rx="10"/><rect x="386" y="54" width="18" height="30" rx="9"/></g></svg>'''
html=f'''<div id="p"><div class="pat"></div><div class="sheen"></div><div class="arch"></div><div class="arch2"></div>
<div class="top"><b>RAJAB UL MURAJJAB</b> · 1448 AH</div>
<div class="l1">آپ سب کو <span>ہماری جانب سے</span></div>
{moon}
<div class="hero">رجب المرجب</div>
<div class="yr"><div class="pill"><span class="h">ہجری</span><span class="n">1448</span></div><div class="sub">کا <b>چاند</b></div></div>
<div class="mb">بہت بہت مبارک ہو!</div>
<div class="dv"></div>
<div class="en">RAJAB <i>MUBARAK</i> · 1448 AH</div>
<div class="kt"><img src="file://{R}/assets/logos/khyber-traders-wordmark-white-red.png"><div class="ph">0310-2999262</div></div>
<div class="ft">RAJAB 1448 · DECEMBER 2026</div></div>'''
NOKT=bool(os.environ.get("NO_KT"))
if NOKT: html=re.sub(r'<div class="kt">.*?</div></div>\n','',html,flags=re.S)
name="rajab-1448-nokt" if NOKT else "rajab-1448"
out=d/f"{name}.png"; job=d/"job.json"
job.write_text(json.dumps({"width":1080,"height":1920,"scale":float(os.environ.get("POST_SCALE",3)),"css":css,"fonts":fonts,"states":[{"file":str(out),"html":html}]}))
subprocess.run(["node",str(R/"tools/htmlcaps/render.js"),str(job)],check=True,capture_output=True)
job.unlink(); (d/"page.html").unlink(missing_ok=True)
Image.open(out).convert("RGB").save(d/f"{name}.jpg",quality=95); out.unlink(); print(d/f"{name}.jpg")
