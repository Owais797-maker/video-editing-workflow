#!/usr/bin/env python3
"""KT Fast Reply 24/7 WhatsApp number poster with a rates note (locked product-post look, WhatsApp green)."""
import json,subprocess
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[2]
F=lambda g: str(next(R.joinpath('fonts').rglob(g)))
fonts=[{"family":"Noori","path":F("JameelNooriNastaleeq-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Aslam","path":F("Aslam-400.ttf"),"weight":400,"style":"normal"},
 {"family":"Montserrat","path":F("Montserrat-900.ttf"),"weight":900,"style":"normal"},
 {"family":"Montserrat","path":F("Montserrat-500.ttf"),"weight":500,"style":"normal"},
 {"family":"Poppins","path":F("Poppins-600.ttf"),"weight":600,"style":"normal"},
 {"family":"Poppins","path":F("Poppins-700.ttf"),"weight":700,"style":"normal"},
 {"family":"Poppins","path":F("Poppins-800.ttf"),"weight":800,"style":"normal"}]
d=R/"Video Edits/Export/kt-fast-reply"; d.mkdir(parents=True,exist_ok=True)
G="#14A94F"; G2="#25D366"; GD="#0B6E4F"; INK="#1B1B1F"
wa='<svg width="34" height="34" viewBox="0 0 24 24"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.8 2.3.9 2.5c.1.2 1.7 2.6 4.2 3.6 1.5.7 2.1.7 2.9.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3z"/></svg>'
E=lambda t,s="inherit",c=G,w=800: f'<bdi style="font:{w} {s} Poppins;color:{c};letter-spacing:0;margin:0 .22em">{t}</bdi>'
css=f"""
*{{margin:0;padding:0;box-sizing:border-box}}
#p{{position:absolute;inset:0;overflow:hidden;font-family:Poppins;color:{INK};background:radial-gradient(ellipse 75% 50% at 50% 42%,#FFFFFF 0%,#F3F4F3 55%,#E1E5E2 100%)}}
.sheen{{position:absolute;inset:0;background:linear-gradient(115deg,transparent 42%,rgba(255,255,255,.55) 50%,transparent 58%)}}
.gn{{position:absolute;top:110px;left:50%;transform:translateX(-50%);display:flex;align-items:center;white-space:nowrap;border-radius:60px;overflow:hidden;box-shadow:0 12px 26px rgba(20,169,79,.22)}}
.gn b{{background:linear-gradient(135deg,{G2},{G});color:#fff;font:800 24px Poppins;letter-spacing:5px;padding:12px 26px 10px 30px}}
.gn span{{background:#fff;color:{G};font:800 24px Poppins;letter-spacing:5px;padding:12px 30px 10px 26px}}
.l1{{position:absolute;top:200px;left:0;right:0;text-align:center;direction:rtl;font:58px/1.6 Noori;color:#2a2a2e}}
.hero{{position:absolute;top:310px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:34px;direction:rtl;white-space:nowrap;filter:drop-shadow(0 14px 18px rgba(20,169,79,.2))}}
.hero .n{{font:900 150px/1 Montserrat;letter-spacing:-4px;background:linear-gradient(180deg,{G2},{G} 55%,{GD});-webkit-background-clip:text;color:transparent;direction:ltr}}
.hero .u{{font:120px/1.35 Aslam;background:linear-gradient(180deg,{G2},{G} 55%,{GD});-webkit-background-clip:text;color:transparent}}
.en{{position:absolute;top:560px;left:0;right:0;text-align:center;font:500 19px Montserrat;letter-spacing:5px;color:#5f6460}}
.en b{{font-weight:900;color:{INK}}} .en i{{font-style:normal;color:{G};font-weight:900}}
.card{{position:absolute;left:50%;top:660px;transform:translateX(-50%);width:880px;background:#fff;border-radius:46px;padding:46px 0 44px;text-align:center;box-shadow:0 34px 60px rgba(0,0,0,.14)}}
.card .hd{{display:flex;align-items:center;justify-content:center;gap:16px;font:800 36px Poppins}}
.card .hd em{{width:66px;height:66px;border-radius:50%;background:{G2};display:flex;align-items:center;justify-content:center}}
.card small{{display:block;font:600 18px Poppins;letter-spacing:4px;color:#8a8f8b;margin-top:8px}}
.num{{display:inline-flex;margin-top:34px;white-space:nowrap;align-items:center;gap:16px;background:linear-gradient(135deg,{G2},{G} 55%,{GD});color:#fff;font:800 66px Poppins;padding:20px 54px 18px 28px;border-radius:90px;box-shadow:0 20px 36px rgba(20,169,79,.35)}}
.num em{{width:78px;height:78px;border-radius:50%;background:rgba(255,255,255,.2);display:flex;align-items:center;justify-content:center}}
.num em svg{{width:44px;height:44px}}
.card .ds{{margin-top:30px;direction:rtl;font:48px/1.7 Noori;color:#2f3133}}
.row{{display:flex;justify-content:center;gap:16px;margin-top:22px;direction:ltr}}
.row span{{font:700 22px Poppins;color:{G};background:#EAF8EF;border-radius:30px;padding:10px 22px}}
.note{{position:absolute;left:80px;right:80px;top:1300px;background:#FFF8E6;border:3px solid #F2C14E;border-radius:36px;padding:30px 44px 26px;direction:rtl;text-align:right}}
.note .t{{display:inline-block;font:64px/1.15 Aslam;color:#fff;background:#D9822B;border-radius:18px;padding:12px 28px 0;margin-bottom:10px}}
.note p{{font:41px/1.85 Noori;color:#3a3326}}
.note b{{font-weight:normal;color:#B5541B}}
.ft{{position:absolute;bottom:46px;left:0;right:0;text-align:center;font:500 17px Montserrat;letter-spacing:7px;color:#8a8f8b}}
"""
html=f"""<div id="p"><div class="sheen"></div>
<div class="gn"><b>KT FAST REPLY</b><span>24/7</span></div>
<div class="l1">آپ کی سہولت کے لیے</div>
<div class="hero"><div class="n">24/7</div><div class="u">ایکٹیو</div></div>
<div class="en"><b>KHYBER <i>TRADERS</i></b> &nbsp;·&nbsp; WHATSAPP NUMBER</div>
<div class="card"><div class="hd"><em>{wa}</em>KT Fast Reply</div><small>WHATSAPP · ACTIVE 24 HOURS</small>
 <div class="num"><em>{wa}</em>0310-2999262</div>
 <div class="ds">دن ہو یا رات، میسج کریں، فوری جواب پائیں</div>
 <div class="row"><span>⚡ Fast Reply</span><span>🕒 24 Hours</span><span>📦 Orders</span></div></div>
<div class="note"><div class="t">نوٹ</div>
<p>اس نمبر پر صرف {E('15 سے 20','40px','#B5541B',700)} منتخب پروڈکٹس کے ریٹ اپڈیٹ ہوتے ہیں۔ باقی میڈیسنز کے ریٹ <b>دکان کے ریٹ سے مختلف</b> ہو سکتے ہیں، اور مارکیٹ کے حساب سے اوپر نیچے بھی ہو سکتے ہیں۔ آرڈر سے پہلے ریٹ کنفرم کر لیں۔</p></div>
<div class="ft">WHATSAPP · FAST REPLY · 24/7</div></div>"""
out=d/"kt-fast-reply-post.png"; job=d/"job.json"
job.write_text(json.dumps({"width":1080,"height":1920,"scale":2,"css":css,"fonts":fonts,"states":[{"file":str(out),"html":html}]}))
subprocess.run(["node",str(R/"tools/htmlcaps/render.js"),str(job)],check=True,capture_output=True)
job.unlink(); (d/"page.html").unlink(missing_ok=True)
Image.open(out).convert("RGB").save(out); print(out)
