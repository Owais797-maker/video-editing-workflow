D = """<svg viewBox="0 0 600 520" fill="none" stroke="#d9b56a" stroke-width="3" stroke-linecap="round">
<path d="M150 250 Q150 110 300 80 Q450 110 450 250"/><path d="M300 80 V40"/><circle cx="300" cy="32" r="8"/>
<path d="M120 250 H480 V500 H120 Z"/><path d="M250 500 V380 Q250 330 300 320 Q350 330 350 380 V500"/>
<path d="M160 330 Q160 300 185 295 Q210 300 210 330 V400 H160 Z"/><path d="M390 330 Q390 300 415 295 Q440 300 440 330 V400 H390 Z"/>
<path d="M40 500 V200 M25 200 H55 M40 200 Q40 160 40 150 M40 150 L32 170 H48 Z"/><path d="M560 500 V200 M545 200 H575 M560 150 L552 170 H568 Z M560 170 V200"/>
<path d="M0 500 H600"/></svg>"""
# eye + quran on rehal, gold line art
EYE = """<svg viewBox="0 0 900 900" fill="none" stroke-linecap="round" stroke-linejoin="round">
<defs><radialGradient id="ir" cx="50%" cy="45%" r="55%"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset=".55" stop-color="#7a4a22" stop-opacity=".35"/><stop offset="1" stop-color="#1a0f08" stop-opacity="0"/></radialGradient>
<filter id="gl"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<path d="M-60 450 Q 300 110 820 450 Q 300 790 -60 450 Z" stroke="#d9b56a" stroke-width="4" opacity=".75" filter="url(#gl)"/>
<path d="M-40 410 Q 300 60 800 430" stroke="#d9b56a" stroke-width="2" opacity=".35"/>
<g stroke="#d9b56a" stroke-width="2" opacity=".35">""" + "".join(f'<path d="M{x} {y1} L{x+dx} {y1-46}"/>' for x,y1,dx in [(40,330,-8),(110,282,-4),(190,248,0),(270,228,6),(350,222,10),(430,228,16),(510,246,22),(590,276,26),(660,316,30)]) + """</g>
<circle cx="380" cy="450" r="250" fill="url(#ir)" stroke="#d9b56a" stroke-width="4" filter="url(#gl)"/>
<circle cx="380" cy="450" r="250" stroke="#f3d79a" stroke-width="1.5" opacity=".5" stroke-dasharray="2 10"/>
<circle cx="380" cy="450" r="205" stroke="#d9b56a" stroke-width="1.5" opacity=".35"/>
<g stroke="#f6dfa6" stroke-width="5" filter="url(#gl)">
<path d="M250 610 L510 470"/><path d="M510 610 L250 470"/>
<path d="M232 612 H290 M470 612 H528"/>
<path d="M270 470 Q330 430 380 462 Q430 430 490 470"/>
<path d="M262 452 Q326 400 380 440 Q434 400 498 452 L490 470 Q430 430 380 462 Q330 430 270 470 Z"/>
<path d="M380 440 V462"/></g>
<g stroke="#f6dfa6" stroke-width="2" opacity=".7"><path d="M290 438 Q330 414 368 432"/><path d="M296 448 Q334 426 368 442"/><path d="M392 432 Q430 414 470 438"/><path d="M392 442 Q426 426 464 448"/></g>
<circle cx="380" cy="330" r="26" fill="#fff3cf" opacity=".35" stroke="none"/>
</svg>"""
LINES = [("جو شخص <b>قرآن مجید</b> کو دیکھتا ہے", 1), ("اللہ کریم کے <b>فضل</b> سے", 0), ("اُس کی <b>بینائی تیز</b> ہو جاتی ہے", 1), ("اور اُس کی آنکھ <b>نہ دُکھتی</b> ہے", 0), ("<b>نہ خُشک</b> ہوتی ہے", 1)]
def page(kt):
    body = "".join(f'<div class="ln">{t}</div>' for t, _ in LINES)
    foot = '<div class="ft"><img src="kt.png"></div>' if kt else ''
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Aslam;src:url(aslam.ttf)}}@font-face{{font-family:Noori;src:url(noori.ttf)}}@font-face{{font-family:Amiri;src:url(amiri.ttf)}}
html,body{{margin:0}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;direction:ltr;background:#120a06}}
.hd,.tt,.qt{{direction:rtl}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse 70% 55% at 78% 30%,#6b4628 0%,#3a2516 45%,#170d07 100%)}}
.glow{{position:absolute;left:-200px;top:330px;width:900px;height:900px;background:radial-gradient(circle,rgba(255,190,100,.22),rgba(255,190,100,0) 60%)}}
.eye{{position:absolute;left:-235px;top:320px;width:900px;opacity:.95}}
.dome{{position:absolute;right:40px;top:250px;width:300px;opacity:.22}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse 80% 75% at 55% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.6) 100%)}}
.hd{{position:absolute;left:44px;right:44px;top:42px;text-align:center;padding:22px 30px 14px;border-radius:30px;
 background:linear-gradient(180deg,rgba(255,226,160,.14),rgba(255,226,160,.05));border:2px solid rgba(217,181,106,.55);box-shadow:0 18px 40px rgba(0,0,0,.35)}}
.hd .a{{font-family:Aslam;font-size:56px;line-height:1.3;color:#fff6e4;white-space:nowrap}}
.hd .b{{font-family:Aslam;font-size:70px;line-height:1.3;white-space:nowrap;background:linear-gradient(180deg,#ffe7a8,#d9a84e);-webkit-background-clip:text;color:transparent}}
.tt{{position:absolute;right:60px;top:300px;text-align:right}}
.tt .n{{font-family:Aslam;font-size:132px;line-height:1.1;color:#fbf1dc;text-shadow:0 6px 24px rgba(0,0,0,.5);white-space:nowrap}}
.tt .h{{font-family:Amiri;font-size:34px;color:#e8cf95;margin-left:10px}}
.tt .f{{font-family:Noori;font-size:50px;color:#d9b56a;line-height:1.4}}
.qt{{position:absolute;right:60px;top:600px;width:600px;text-align:right}}
.ln{{font-family:Noori;font-size:58px;line-height:1.78;color:#f7ecd6;white-space:nowrap;text-shadow:0 4px 16px rgba(0,0,0,.6)}}
.ln b{{font-weight:normal;color:#f2c766}}
.ref{{font-family:Noori;font-size:28px;color:#cbb48a;margin-top:6px;line-height:1.5}}
.ft{{position:absolute;left:310px;bottom:30px;width:460px;height:120px;border-radius:22px;overflow:hidden;background:#000;border-bottom:5px solid #e10600;box-shadow:0 12px 30px rgba(0,0,0,.5)}}
.ft img{{width:100%;height:100%;object-fit:cover}}
.nodes{{position:absolute;left:0;top:0;width:1080px;height:1350px}}
</style></head><body><div class="bg"></div><div class="glow"></div><div class="eye">{EYE}</div><div class="dome">{D}</div>
<svg class="nodes" viewBox="0 0 1080 1350" fill="none" stroke="#d9b56a" stroke-width="2" opacity=".55">
<path d="M395 705 L430 660 H470"/><circle cx="475" cy="660" r="5" fill="#d9b56a"/>
<path d="M410 800 H470"/><circle cx="475" cy="800" r="5" fill="#d9b56a"/><circle cx="410" cy="800" r="8"/>
<path d="M395 900 L430 945 H470"/><circle cx="475" cy="945" r="5" fill="#d9b56a"/>
</svg>
<div class="vig"></div>
<div class="hd"><div class="a">خواجہ صاحب کی صرف نیاز نہیں کرنی ہوتی،</div><div class="b">ان کی باتوں پر بھی عمل کرنا ہوتا ہے</div></div>
<div class="tt"><div class="n">خواجہ غریب نواز</div><div class="f"><span class="h">رحمۃ اللہ علیہ</span> فرماتے ہیں:</div></div>
<div class="qt">{body}<div class="ref">(اسرار العارفین ترجمہ دلیل العارفین، ص 28)</div></div>
{foot}</body></html>"""
open("khwaja.html","w").write(page(True)); open("khwaja-nokt.html","w").write(page(False))
