#!/usr/bin/env python3
"""Rajab 1448 night-sky post (dusk sky, mosque arcade, extruded Urdu month names رجب→شعبان→رمضان with a sparkle trail).
Mood studied from a Dawat-e-Islami Rajab post; own drawing. NO_KT=1 -> without the Khyber Traders bar."""
import json,os,re,subprocess,random
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[2]
F=lambda g: str(next(R.joinpath('fonts').rglob(g)))
fonts=[{"family":"Noori","path":F("JameelNooriNastaleeq-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Aslam","path":F("Aslam-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Lalezar","path":F("Lalezar-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Cinzel","path":F("Cinzel-700.ttf"),"weight":700,"style":"normal"},
 {"family":"Playfair","path":F("PlayfairDisplay-600i.ttf"),"weight":600,"style":"italic"},
 {"family":"Sig","path":F("GreatVibes-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Amiri","path":F("Amiri-700.ttf"),"weight":700,"style":"normal"},
 {"family":"Montserrat","path":F("Montserrat-900.ttf"),"weight":900,"style":"normal"},
 {"family":"Montserrat","path":F("Montserrat-500.ttf"),"weight":500,"style":"normal"}]
d=R/"Video Edits/Export/rajab-1448"; d.mkdir(parents=True,exist_ok=True)
rnd=random.Random(7)
stars="".join(f'<circle cx="{rnd.uniform(0,1080):.0f}" cy="{rnd.uniform(0,1100)**1.0:.0f}" r="{rnd.choice([1,1,1.4,1.8,2.4])}" fill="#fff" opacity="{rnd.uniform(.25,.9):.2f}"/>' for _ in range(170))
spark="".join(f'<circle cx="{540+70*__import__("math").sin(i/7)+rnd.uniform(-26,26):.0f}" cy="{640+i*8:.0f}" r="{rnd.choice([1.4,2,2.6,3.4])}" fill="#FFE3C4" opacity="{rnd.uniform(.35,1):.2f}"/>' for i in range(110))
def ext(c1,c2,dark,n=14):   # extruded 3D text shadow
    sh=",".join(f"0 {i}px 0 {dark}" for i in range(1,n))
    return f"background:linear-gradient(180deg,{c1},{c2});-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 {dark}) drop-shadow(0 2px 0 {dark}) drop-shadow(0 3px 0 {dark}) drop-shadow(0 4px 0 {dark}) drop-shadow(0 6px 0 {dark}) drop-shadow(0 8px 0 {dark}) drop-shadow(0 22px 26px rgba(0,0,0,.55))"
arches='<rect x="0" y="1548" width="1080" height="152" fill="#141019"/><rect x="0" y="1540" width="1080" height="14" fill="#1d1722"/>'+"".join(f'<path d="M{x} 1700 V1625 Q{x} 1582 {x+31} 1578 Q{x+62} 1582 {x+62} 1625 V1700 Z" fill="url(#ag)"/>' for x in range(-10,1100,90))
css=f"""*{{margin:0;padding:0;box-sizing:border-box}}
#p{{position:absolute;inset:0;overflow:hidden;background:linear-gradient(180deg,#07101f 0%,#13213a 30%,#33405e 50%,#8a6f86 66%,#d79a92 76%,#e8b7a2 81%,#2a2230 82%,#16131c 100%)}}
.sky{{position:absolute;inset:0}}
.cl{{position:absolute;left:-100px;right:-100px;top:1060px;height:300px;background:radial-gradient(ellipse 40% 30% at 20% 50%,rgba(255,255,255,.12),transparent 70%),radial-gradient(ellipse 45% 26% at 75% 40%,rgba(255,230,220,.14),transparent 70%);filter:blur(10px)}}
.top{{position:absolute;top:92px;left:0;right:0;text-align:center;font:700 24px Cinzel;letter-spacing:7px;color:#c9b9d8}} .top b{{font-weight:700;color:#FFD9A8}}
.dua{{position:absolute;top:140px;left:40px;right:40px;text-align:center;direction:rtl;font:700 50px/1.9 Amiri;color:#F6D48A;text-shadow:0 0 18px rgba(246,212,138,.35)}}
.tr{{position:absolute;top:262px;left:60px;right:60px;text-align:center;direction:rtl;font:52px/1.65 Noori;color:#f3eef8;text-shadow:0 4px 14px rgba(0,0,0,.5)}} .tr b{{font-weight:400;color:#FFD9A8}}
.en{{position:absolute;top:448px;left:60px;right:60px;text-align:center;font:italic 600 27px/1.4 Playfair;color:#cfc2e0;letter-spacing:.3px}}
.ref{{position:absolute;top:500px;left:0;right:0;text-align:center;direction:rtl;font:28px/1.4 Noori;color:#a99bbd}}
.m{{position:absolute;left:0;right:0;text-align:center;direction:rtl;font-family:Lalezar;line-height:1.3}}
.m1{{top:530px;font-size:270px}} .m1 span{{{ext('#FFE7D6','#F0A98C','#8c4a3c')}}}
.k{{position:absolute;top:630px;left:650px;direction:rtl;font:44px Noori;color:#FFD9A8}}
.mb{{position:absolute;top:845px;left:0;right:0;text-align:center;direction:rtl;font:130px/1.3 Lalezar}} .mb span{{{ext('#FFF4EA','#F4C9A6','#9a6650')}}}
.m2{{top:1020px;font-size:165px}} .m2 span{{{ext('#ffffff','#E5E2EE','#8f8aa6')}}}
.m3{{top:1225px;font-size:135px}} .m3 span{{{ext('#E9F1FA','#B9C8DA','#5d6c86')}}}
.yr{{position:absolute;top:1430px;left:0;right:0;display:flex;justify-content:center}}
.yr div{{direction:rtl;font:44px/1.3 Noori;color:#fff;background:rgba(10,12,24,.55);border:2px solid #FFD9A8;border-radius:50px;padding:10px 34px 4px;backdrop-filter:blur(6px)}} .yr b{{font:900 40px Montserrat;color:#FFD9A8;padding:0 8px}}
.lan{{position:absolute;left:510px;top:1600px;width:60px}}
.kt{{position:absolute;left:44px;right:44px;top:1745px;height:118px;border-radius:60px;background:rgba(18,16,26,.92);border:1.5px solid rgba(255,217,168,.4);display:flex;align-items:center;padding:0 26px 0 22px;gap:20px;box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.kt img{{height:74px;margin-left:20px}} .kt .ph{{margin-left:auto;display:flex;align-items:center;background:#FFD400;color:#1B1B1F;border-radius:40px;padding:14px 24px;font:900 32px Montserrat}}
.im{{position:absolute;left:44px;right:44px;top:1722px;height:160px;border-radius:34px;background:linear-gradient(180deg,rgba(28,22,36,.94),rgba(14,11,20,.96));border:2px solid rgba(255,217,168,.55);box-shadow:0 14px 34px rgba(0,0,0,.45);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}}
.im .r{{display:flex;align-items:center;gap:26px}}
.im .u{{direction:rtl;font:58px/1.3 Noori;color:#FFD9A8;padding-top:8px}} .im .u small{{font-size:34px;color:#cfc2e0}}
.im .bar{{width:2px;height:58px;background:linear-gradient(180deg,transparent,#FFD9A8,transparent)}}
.im .e{{font:italic 600 42px Playfair;color:#fff}}
.im .p{{font:700 19px Cinzel;letter-spacing:5px;color:#cfc2e0}} .im .p b{{color:#FFD9A8;font-weight:700}}
.ft{{position:absolute;bottom:24px;left:0;right:0;text-align:center;font:500 15px Montserrat;letter-spacing:6px;color:#9a8fae}}"""
html=f'''<div id="p"><svg class="sky" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2c3c"/><stop offset="1" stop-color="#6b4a4a"/></linearGradient></defs>{stars}
<radialGradient id="mg"><stop offset="0" stop-color="#FFD58A" stop-opacity=".35"/><stop offset="1" stop-color="#FFD58A" stop-opacity="0"/></radialGradient><circle cx="540" cy="560" r="110" fill="url(#mg)"/><mask id="cm"><rect width="1080" height="1920" fill="#fff"/><circle cx="559" cy="546" r="41" fill="#000"/></mask><circle cx="540" cy="560" r="44" fill="#FFE3B0" mask="url(#cm)"/>{spark}
<rect x="0" y="1700" width="1080" height="220" fill="#16131c"/>{arches}
<path d="M0 1700 H1080" stroke="#3b2f3e" stroke-width="3"/>
<ellipse cx="540" cy="1712" rx="300" ry="26" fill="#FFB86B" opacity=".16"/></svg>
<div class="cl"></div>
<div class="top"><b>RAJAB UL MURAJJAB</b> · 1448 AH</div>
<div class="dua">اَللّٰهُمَّ بَارِكْ لَنَا فِيْ رَجَبٍ وَّشَعْبَانَ وَبَلِّغْنَا رَمَضَانَ</div>
<div class="tr">اے اللہ! ہمارے لیے <b>رجب</b> اور <b>شعبان</b> میں برکت عطا فرما<br>اور ہمیں <b>رمضان</b> تک پہنچا</div>
<div class="k">شریف کا مہینا</div><div class="en">“O Allah, bless us in Rajab and Sha‘ban, and let us reach Ramadan.”</div>
<div class="m m1"><span>رجب</span></div>
<div class="mb"><span>مبارک</span></div>
<div class="m m2"><span>شعبان</span></div>
<div class="m m3"><span>رمضان</span></div>
<div class="yr"><div><b>1448</b> ہجری کا چاند مبارک</div></div>
<svg class="lan" viewBox="0 0 60 100"><defs><radialGradient id="lg"><stop offset="0" stop-color="#FFE0A0"/><stop offset="1" stop-color="#FF9A3C" stop-opacity="0"/></radialGradient></defs><circle cx="30" cy="58" r="30" fill="url(#lg)"/><path d="M22 30 h16 l6 10 v30 l-6 10 h-16 l-6 -10 v-30z" fill="none" stroke="#E8B56A" stroke-width="3"/><rect x="24" y="44" width="12" height="24" rx="6" fill="#FFD68A"/><path d="M30 18 v12" stroke="#E8B56A" stroke-width="3"/></svg>
<div class="kt"><img src="file://{R}/assets/logos/khyber-traders-wordmark-white-red.png"><div class="ph">0310-2999262</div></div>
<div class="ft">RAJAB 1448 · DECEMBER 2026</div></div>'''
NOKT=bool(os.environ.get("NO_KT"))
if os.environ.get("LIGHT"):
    css+=f"""
#p{{background:radial-gradient(ellipse 90% 55% at 50% 42%,#FFFFFF 0%,#FBF7F4 55%,#F1E7E3 100%)}}
.sky circle[fill="#fff"]{{fill:#C8102E;opacity:.18}}
.cl{{display:none}}
.top{{color:#8a7f82}} .top b{{color:#C8102E}}
.dua{{color:#8E0E22;text-shadow:none}}
.tr{{color:#1B1B1F;text-shadow:none}} .tr b{{color:#C8102E}}
.en{{color:#6d6468}}
.k{{color:#C8102E}}
.m1 span,.mb span{{background:linear-gradient(180deg,#F0344B,#B00D25);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 #6e0715) drop-shadow(0 2px 0 #6e0715) drop-shadow(0 3px 0 #6e0715) drop-shadow(0 4px 0 #6e0715) drop-shadow(0 6px 0 #6e0715) drop-shadow(0 8px 0 #6e0715) drop-shadow(0 20px 22px rgba(176,13,37,.28))}}
.m2 span{{background:linear-gradient(180deg,#3a3a40,#111114);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 #000) drop-shadow(0 2px 0 #000) drop-shadow(0 3px 0 #000) drop-shadow(0 4px 0 #000) drop-shadow(0 6px 0 #000) drop-shadow(0 8px 0 #000) drop-shadow(0 20px 22px rgba(0,0,0,.25))}}
.m3 span{{background:linear-gradient(180deg,#E4E4E8,#B4B4BC);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 #6c6c74) drop-shadow(0 2px 0 #6c6c74) drop-shadow(0 3px 0 #6c6c74) drop-shadow(0 4px 0 #6c6c74) drop-shadow(0 6px 0 #6c6c74) drop-shadow(0 8px 0 #6c6c74) drop-shadow(0 20px 22px rgba(0,0,0,.2))}}
.yr div{{background:#C8102E;border-color:#C8102E;color:#fff;backdrop-filter:none}} .yr b{{color:#fff}}
.im{{background:#fff;border:2px solid #C8102E;box-shadow:0 14px 34px rgba(176,13,37,.15)}}
.im .u{{color:#C8102E}} .im .u small{{color:#6d6468}} .im .e{{color:#1B1B1F}} .im .p{{color:#6d6468}} .im .p b{{color:#C8102E}}
.im .bar{{background:linear-gradient(180deg,transparent,#C8102E,transparent)}}"""
    html=html.replace('fill="#141019"','fill="#EDE3DF"').replace('fill="#1d1722"','fill="#E2D5D0"').replace('stop-color="#3a2c3c"','stop-color="#FFFFFF"').replace('stop-color="#6b4a4a"','stop-color="#F6ECE8"').replace('fill="#16131c"','fill="#F4ECE9"').replace('stroke="#3b2f3e"','stroke="#d9c9c3"').replace('fill="#FFE3B0" mask','fill="#C8102E" mask').replace('stop-color="#FFD58A" stop-opacity=".35"','stop-color="#C8102E" stop-opacity=".12"').replace('fill="#FFE3C4"','fill="#C8102E"')
if os.environ.get("YELLOW"):
    css+=f"""
.m2 span{{background:linear-gradient(180deg,#FFE066,#F2A900);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 #9a6400) drop-shadow(0 2px 0 #9a6400) drop-shadow(0 3px 0 #9a6400) drop-shadow(0 4px 0 #9a6400) drop-shadow(0 6px 0 #9a6400) drop-shadow(0 8px 0 #9a6400) drop-shadow(0 20px 22px rgba(242,169,0,.3))}}
.yr div{{background:#FFD21F;border-color:#FFD21F;color:#1B1B1F}} .yr b{{color:#C8102E}}
.top b{{color:#C8102E}} .k{{color:#E0A100}}
.im{{background:linear-gradient(135deg,#D3132F,#A80C22);border:3px solid #FFD21F;flex-direction:column}}
.im .r{{gap:20px}} .im .e{{color:#fff;font-size:36px}} .im .u{{color:#FFD21F;font-size:50px}} .im .u small{{color:#ffe9a0}} .im .p{{color:#ffe9a0}} .im .p b{{color:#fff}}
.im .bar{{background:linear-gradient(180deg,transparent,#FFD21F,transparent)}}"""
    html=html.replace('fill="#C8102E" mask','fill="#F2B400" mask')
if os.environ.get("ENH"):
    css+=f"""
.frame{{position:absolute;inset:34px 34px 232px;border:3px solid #C8102E;border-radius:28px;pointer-events:none}}
.frame2{{position:absolute;inset:48px 48px 246px;border:1.5px solid #E8B400;border-radius:20px;pointer-events:none}}
.orn{{position:absolute;width:86px;height:86px}}
.glow{{position:absolute;left:190px;top:560px;width:700px;height:560px;border-radius:50%;background:radial-gradient(ellipse,rgba(255,210,31,.28),rgba(255,210,31,0) 70%)}}
.dv2{{position:absolute;top:1396px;left:50%;width:420px;margin-left:-210px;height:22px;display:flex;align-items:center;gap:12px}}
.dv2 i{{flex:1;height:2px;background:linear-gradient(90deg,transparent,#C8102E)}} .dv2 i:last-child{{background:linear-gradient(90deg,#C8102E,transparent)}} .dv2 b{{width:14px;height:14px;background:#E8B400;transform:rotate(45deg)}}"""
    html=html.replace('<div class="cl"></div>','<div class="cl"></div><div class="glow"></div><div class="frame"></div><div class="frame2"></div><svg class="orn" style="left:62px;top:62px" viewBox="0 0 86 86"><g fill="none" stroke="#C8102E" stroke-width="2.4"><rect x="23" y="23" width="40" height="40"/><rect x="23" y="23" width="40" height="40" transform="rotate(45 43 43)"/></g><circle cx="43" cy="43" r="9" fill="#E8B400"/></svg><svg class="orn" style="right:62px;top:62px" viewBox="0 0 86 86"><g fill="none" stroke="#C8102E" stroke-width="2.4"><rect x="23" y="23" width="40" height="40"/><rect x="23" y="23" width="40" height="40" transform="rotate(45 43 43)"/></g><circle cx="43" cy="43" r="9" fill="#E8B400"/></svg><svg class="orn" style="left:62px;top:1420px" viewBox="0 0 86 86"><g fill="none" stroke="#C8102E" stroke-width="2.4"><rect x="23" y="23" width="40" height="40"/><rect x="23" y="23" width="40" height="40" transform="rotate(45 43 43)"/></g><circle cx="43" cy="43" r="9" fill="#E8B400"/></svg><svg class="orn" style="right:62px;top:1420px" viewBox="0 0 86 86"><g fill="none" stroke="#C8102E" stroke-width="2.4"><rect x="23" y="23" width="40" height="40"/><rect x="23" y="23" width="40" height="40" transform="rotate(45 43 43)"/></g><circle cx="43" cy="43" r="9" fill="#E8B400"/></svg>',1).replace('<div class="yr">','<div class="dv2"><i></i><b></b><i></i></div><div class="yr">',1)
SIG=os.environ.get("SIG")
if SIG:
    n,c=SIG.split("|"); css+=f"""
.sig{{position:absolute;top:1545px;left:0;right:0;text-align:center}}
.sig .n{{font:104px/1.1 Sig;color:#1B1B1F}}
.sig .c{{margin-top:6px;font:700 22px Cinzel;letter-spacing:9px;color:#C8102E}}
.note{{position:absolute;top:1765px;left:80px;right:80px;text-align:center}} .note .u{{direction:rtl;font:44px/1.6 Noori;color:#1B1B1F}} .note .u b{{font-weight:400;color:#C8102E}} .note .e{{font:italic 600 24px Playfair;color:#6d6468}}
.sig .ln{{width:260px;height:2px;margin:6px auto 0;background:linear-gradient(90deg,transparent,#E8B400,transparent)}}"""
    html=re.sub(r'<div class="kt">.*?</div></div>\n','',html,flags=re.S); html=re.sub(r'<rect x="0" y="1700"[^>]*/>','',html); css+='.frame{{inset:34px}} .frame2{{inset:48px}}'.replace('{{','{').replace('}}','}'); html=re.sub(r'<rect x="0" y="1548".*?<path d="M0 1700 H1080"[^>]*/>','',html,flags=re.S); html=re.sub(r'<svg class="lan".*?</svg>','',html,flags=re.S); html=re.sub(r'<ellipse cx="540" cy="1712"[^>]*/>','',html); html=re.sub(r'<div class="ft">.*?</div>',f'<div class="sig"><div class="n">{n}</div><div class="ln"></div><div class="c">{c}</div></div>'+(f'<div class="note"><div class="u">آج رجب کی <b>چاند رات</b> ہے، <b>سورۂ ملک</b> کی تلاوت کرنا نہ بھولیں</div><div class="e">Tonight is the moon night, do not forget to recite Surah Al-Mulk.</div></div>' if os.environ.get('MULK') else ''),html)
if os.environ.get("SYED"):
    css+=f"""
.sy{{position:absolute;left:30px;right:30px;top:1556px;text-align:center;direction:rtl}}
.sy .t{{display:inline-block;font:42px/1.5 Noori;color:#1b1420;background:linear-gradient(180deg,#FFE3B0,#E8B56A);border-radius:40px;padding:4px 34px 0;box-shadow:0 8px 20px rgba(0,0,0,.45)}}
.sy .n{{position:relative;display:inline-block;margin-top:6px;font:{os.environ.get("SYSIZE","82")}px/1.32 Aslam;color:#fff;-webkit-text-stroke:12px #12204a;paint-order:stroke fill;filter:drop-shadow(0 0 24px rgba(255,213,138,.35)) drop-shadow(0 10px 16px rgba(0,0,0,.55));white-space:nowrap}}
.sy .n small{{position:absolute;right:10px;top:-16px;font:28px/1 Noori;-webkit-text-stroke:6px #12204a;color:#FFD9A8}}
.sy .e{{margin-top:2px;font:700 20px Cinzel;letter-spacing:6px;color:#FFD9A8;direction:ltr}}
.sy .e{{color:{"#B3122E" if os.environ.get("LIGHT") else "#FFD9A8"};font-size:24px}}
.gf{{position:absolute;inset:30px;border:2px solid {"rgba(200,16,46,.45)" if os.environ.get("LIGHT") else "rgba(255,217,168,.55)"};border-radius:30px}} .gf2{{position:absolute;inset:44px;border:1px solid {"rgba(232,180,0,.7)" if os.environ.get("LIGHT") else "rgba(255,217,168,.3)"};border-radius:22px}}"""
    html=re.sub(r'<div class="kt">.*?</div></div>\n','<div class="gf"></div><div class="gf2"></div><div class="sy"><div class="t">'+os.environ.get("SYTAG","طالبِ دعا")+'</div><br><div class="n">'+os.environ.get("SYNAME","<small>ابوحنظلہ</small>سید فرحان فضیلت شاہ<br>کاظمی مشہدی")+'</div>'+(f'<div class="e">{os.environ["SYEN"]}</div>' if os.environ.get("SYEN") else '')+'</div>\n',html,flags=re.S); html=re.sub(r'<div class="ft">.*?</div>','',html); html=re.sub(r'<svg class="lan".*?</svg>','',html,flags=re.S)
IMAM=bool(os.environ.get("IMAM")); WHO=os.environ.get("WHO"); LIGHT=bool(os.environ.get("LIGHT"))
if WHO:
    en,ur,ln=WHO.split("|"); html=re.sub(r'<div class="kt">.*?</div></div>\n',f'<div class="im"><div class="r"><div class="e">{en}</div><div class="bar"></div><div class="u"><small>منجانب </small>{ur}</div></div><div class="p">{ln}</div></div>\n',html,flags=re.S); html=re.sub(r'<div class="ft">.*?</div>','',html)
if IMAM: html=re.sub(r'<div class="kt">.*?</div></div>\n','<div class="im"><div class="r"><div class="e">Allama Ayaz Jami</div><div class="bar"></div><div class="u"><small>منجانب </small>علامہ ایاز جامی</div></div><div class="p"><b>IMAM</b> · FAIZAN-E-FAROOQ MASJID · AL HILAL SOCIETY</div></div>\n',html,flags=re.S); html=re.sub(r'<div class="ft">.*?</div>','',html)
if NOKT: html=re.sub(r'<div class="kt">.*?</div></div>\n','',html,flags=re.S)
name=os.environ.get("OUT") or ("rajab-1448-imam" if IMAM else ("rajab-1448-night-nokt" if NOKT else "rajab-1448-night"))
out=d/f"{name}.png"; job=d/"job.json"
job.write_text(json.dumps({"width":1080,"height":1920,"scale":float(os.environ.get("POST_SCALE",3)),"css":css,"fonts":fonts,"states":[{"file":str(out),"html":html}]}))
subprocess.run(["node",str(R/"tools/htmlcaps/render.js"),str(job)],check=True,capture_output=True)
job.unlink(); (d/"page.html").unlink(missing_ok=True)
Image.open(out).convert("RGB").save(d/f"{name}.jpg",quality=95); out.unlink(); print(d/f"{name}.jpg")
