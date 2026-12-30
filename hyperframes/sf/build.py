D=45.6
G=[]  # (id,start,end,html)
def g(i,s,e,h): G.append((i,s,e,h))
g('g1',0,5.34,'''<div class="hook"><div id="h1" class="rp">شہدادپور سے آیا</div><div id="h2" class="wp">ایک میٹھا تحفہ!</div></div>''')
g('g2',5.34,11.42,'''<div class="mid"><div id="n0" class="chip">صوفی بیکرز</div><div id="n1" class="big">حسن صوفی صاحب</div><div id="n2" class="yp">بیکری بھی، فارمنگ بھی</div></div>''')
g('g3',11.42,17.48,'''<div class="mid"><div id="c1" class="big">کیک کا ذائقہ؟</div><div id="c2" class="yp">ایک ایک <b>BITE</b> میں مزہ!</div></div>''')
g('g4',17.48,22.28,'''<div class="mid"><div id="q1" class="pp">کیک میں <b>QUALITY</b></div><div id="q2" class="yp">جانوروں میں بھی <b>QUALITY</b></div></div>''')
g('g5',22.28,28.84,'''<div class="card"><img id="hp" src="assets/img/hepta.png"/><div class="ct"><div id="t0" class="chip">بکروں کے لیے</div><div id="t1" class="big pu">ہیپٹا سیف</div><div id="t2" class="tag">LIVER TONIC</div><div id="t3" class="tk"><i>✓</i>جگر مضبوط</div><div id="t4" class="tk"><i>✓</i>بھوک کھل کے</div></div></div>''')
g('g6',28.84,36.82,'''<div class="mid"><div id="y0" class="rp sm">یاد رہے!</div><div id="y1" class="wp sm">سپلیمنٹ چیزوں کو بہتر کرتا ہے</div><div id="y2" class="yp">الہ دین کا چراغ نہیں</div><div id="y3" class="pp sm">اچھی <b>FEED</b> اور <b>CARE</b> کے ساتھ</div></div>''')
g('g7',36.82,40.88,'''<div class="mid"><div id="k1" class="big">شکریہ حسن صاحب!</div><div id="k2" class="yp">بڑے جی دار بندے</div></div>''')
g('g8',40.88,D,'''<div class="mid"><div id="e1" class="pp">شہر کوئی بھی، معیار ایک</div><div id="e2" class="big" style="font-size:90px">بڑے <b>FARMERS</b> کا بھروسا</div></div>''')
IN={'h1':0,'h2':0.25,'n0':5.4,'n1':5.55,'n2':8.45,'c1':11.5,'c2':15.15,'q1':17.55,'q2':20.15,'hp':22.35,'t0':22.5,'t1':24.55,'t2':25.0,'t3':26.0,'t4':27.3,'y0':28.9,'y1':29.3,'y2':31.95,'y3':33.6,'k1':36.9,'k2':39.45,'e1':40.95,'e2':43.65}
SFX=[('imp',0,.5),('whoosh',5.3,.35),('whoosh',11.4,.35),('pop',15.15,.4),('whoosh',17.45,.35),('pop',20.15,.4),('whoosh',22.25,.4),('pop',24.55,.4),('tick',26.0,.5),('tick',27.3,.5),('whoosh',28.8,.35),('ding',31.95,.35),('whoosh',36.8,.35),('whoosh',40.85,.35),('ding',43.65,.4)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="2">{h}</div>' for i,s,e,h in G)
aud=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{t}" data-duration="1.5" data-track-index="{5+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
tw=[]
for k,t in IN.items():
    if k=='hp': tw.append(f'tl.fromTo("#hp",{{opacity:0,y:300,rotation:-8}},{{opacity:1,y:0,rotation:-4,duration:.6,ease:"back.out(1.4)"}},{t});')
    elif k in('h1','h2'): tw.append(f'tl.fromTo("#{k}",{{scale:{1.25 if k=="h1" else 1.1}}},{{scale:1,duration:.35,ease:"back.out(2)"}},{t});')
    elif k in('t3','t4'): tw.append(f'tl.fromTo("#{k}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.35,ease:"power3.out"}},{t});')
    else: tw.append(f'tl.fromTo("#{k}",{{opacity:0,y:50,scale:.92}},{{opacity:1,y:0,scale:1,duration:.4,ease:"back.out(1.8)"}},{t});')
for i,s,e,h in G[:-1]:
    tw.append(f'tl.to("#{i} > div",{{opacity:0,y:-30,duration:.22,ease:"power2.in"}},{round(e-.24,2)});')
tw.append('tl.fromTo("#zc",{scale:1.0},{scale:1.12,duration:45.6,ease:"none"},0);')
tw.append('tl.fromTo("#zh",{scale:1.08},{scale:1.0,duration:45.6,ease:"none"},0);')
tw.append('tl.fromTo("#blend",{opacity:.55},{opacity:.9,duration:2,yoyo:true,repeat:21,ease:"sine.inOut"},0);')
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"M9"; src:url("assets/fonts/m9.ttf"); }}
html,body{{margin:0;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.vw{{position:absolute;inset:0;overflow:hidden}}
.vw video{{width:100%;height:100%;object-fit:cover}}
#vh{{-webkit-mask-image:linear-gradient(180deg,transparent 0%,transparent 46%,#000 62%);mask-image:linear-gradient(180deg,transparent 0%,transparent 46%,#000 62%)}}
#blend{{position:absolute;left:0;right:0;top:820px;height:300px;background:linear-gradient(180deg,rgba(255,199,44,0) 0%,rgba(255,236,170,.28) 50%,rgba(107,44,145,0) 100%);z-index:3}}
.grp{{position:absolute;inset:0;z-index:10}}
.hook,.mid{{position:absolute;left:0;right:0;top:760px;display:flex;flex-direction:column;align-items:center;gap:22px;direction:rtl}}
.hook{{top:300px}}
.rp,.wp,.yp,.pp,.chip{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45)}}
.rp{{background:#E0262E;color:#fff;font-family:"Aslam";font-size:110px;line-height:1.3;padding:20px 46px 6px}}
.wp{{background:#fff;color:#111;font-family:"Aslam";font-size:104px;line-height:1.3;padding:20px 46px 6px}}
.rp.sm{{font-size:76px}} .wp.sm{{font-size:64px}}
.yp{{background:#FFC72C;color:#2B1406;font-family:"Noori";font-size:72px;line-height:1.3;padding:16px 38px 6px}}
.pp{{background:#5B2484;color:#fff;font-family:"Noori";font-size:66px;line-height:1.3;padding:16px 38px 6px}}
.pp.sm{{font-size:56px}}
.yp b,.pp b,.big b{{font-family:"M9";font-size:.78em;font-weight:900}}
.chip{{background:rgba(0,0,0,.6);color:#FFC72C;font-family:"Noori";font-size:48px;line-height:1.3;padding:10px 30px 2px;box-shadow:none}}
.big{{font-family:"Aslam";font-size:108px;color:#fff;line-height:1.25;white-space:nowrap;text-shadow:0 8px 0 rgba(0,0,0,.55),0 0 40px rgba(0,0,0,.6)}}
.big.pu{{color:#fff;-webkit-text-stroke:0}}
.card{{position:absolute;left:40px;right:40px;top:560px;height:820px;border-radius:44px;background:linear-gradient(160deg,#6B2C91,#3A1360);box-shadow:0 30px 70px rgba(0,0,0,.55);overflow:hidden}}
.card img{{position:absolute;left:10px;top:90px;height:640px}}
.ct{{position:absolute;right:40px;top:90px;width:520px;display:flex;flex-direction:column;align-items:flex-end;gap:20px;direction:rtl}}
.ct .big{{font-size:108px}}
.tag{{font-family:"M9";font-size:46px;color:#2B1406;background:#FFC72C;border-radius:14px;padding:8px 22px}}
.tk{{font-family:"Noori";font-size:60px;color:#fff;line-height:1.4;display:flex;align-items:center;gap:18px}}
.tk i{{font-style:normal;font-family:"M9";font-size:40px;width:64px;height:64px;border-radius:50%;background:#2EBD59;color:#fff;display:flex;align-items:center;justify-content:center}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<div class="vw" id="zc"><video id="vc" class="clip" src="assets/v/cakeL.mp4" muted data-start="0" data-duration="{D}" data-track-index="0"></video></div>
<div class="vw" id="zh"><video id="vh" class="clip" src="assets/v/heptaL.mp4" muted data-start="0" data-duration="{D}" data-track-index="1"></video></div>
<div id="blend"></div>
{grps}
<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="45.2" data-track-index="4" data-volume="1"></audio>
{aud}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(tw)}
window.__timelines["main"]=tl;
</script></body></html>'''
open('index.html','w').write(html)
