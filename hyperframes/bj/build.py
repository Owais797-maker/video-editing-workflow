# Baji farm (Heavy Gold + Mega-Tox Plus). Looks: red/white/black kinetic slams + pendulum tag wipe (styles/motion-refs 5, 6)
D=18.6
V=[('b',6.5,0,2.17),('bb',0.0,4.97,8.56),('as',4.0,16.87,D)]
vids=''.join(f'<div class="vw" id="w{i}"><video id="v{i}" class="clip" src="assets/v/{s}.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%2}"></video></div>' for i,(s,m,a,b) in enumerate(V))
G=[('g1',0,2.17,'<div class="hook"><div id="h1" class="rp">یہ ڈبہ</div><div id="h2" class="wp">کس کے لیے پیک ہو رہا ہے؟</div></div>'),
('g2',2.17,3.66,'<div class="bg red"></div><div class="st"><div id="a1" class="big w">ہماری ایک باجی</div><div id="a2" class="pill k">امریکہ میں رہتی ہیں</div></div>'),
('g3',3.66,4.97,'<div class="bg white"></div><div class="st"><div id="c1" class="big r">فارم یہیں</div><div id="c2" class="pill k">سپر ہائی وے پر</div><i class="bar" id="c3"></i></div>'),
('g4',4.97,8.56,'<div class="low"><div class="sw" id="d0"><div id="d1" class="mid w">بریڈنگ کا</div><div id="d2" class="pill r">بڑا سیٹ اپ</div></div><div class="sw" id="e0"><div id="e1" class="mid w">انڈسٹری میں</div><div id="e2" class="pill wt">بڑا نام</div></div></div>'),
('g5',8.56,14.69,'''<div class="bg lav"></div>
<div class="tx" id="t1"><b class="en bl">HEAVY GOLD</b></div>
<div class="tx" id="t2"><span class="ur">طاقت کے لیے</span><span class="ur gd">زبردست</span></div>
<div class="tx" id="t3"><b class="en rd">MEGA-TOX</b><b class="en dk sm">PLUS</b></div>
<div class="tx" id="t4"><span class="ur">یسٹ والا</span><span class="ur rd">ٹاکسن بائنڈر</span></div>
<div class="tx" id="t5"><span class="ur">خوراک کے زہر</span><span class="ur rd">سے بچائے</span></div>
<div class="pend" id="pd"><i class="str"></i><img id="ph" class="tag" src="assets/img/hg.png"/><img id="pm" class="tag" src="assets/img/mt.png"/></div>'''),
('g6',14.69,15.87,'<div class="bg black"></div><div class="st"><div id="f1" class="big w">سپلیمنٹ</div><div id="f2" class="pill wt">بہتر کرتا ہے</div></div>'),
('g7',15.87,16.87,'<div class="bg red"></div><div class="st"><div id="j1" class="big w">الہ دین کا</div><div id="j2" class="pill k">چراغ نہیں</div></div>'),
('g8',16.87,D,'<div class="dim"></div><div class="st"><div id="z1" class="rp">بڑے فارمز</div><div id="z2" class="wp">کا بھروسا</div><i class="bar" id="z3"></i></div>')]
slam=('opacity:0,scale:1.45','opacity:1,scale:1,duration:.22,ease:"back.out(2.2)"')
wipe=('clipPath:"inset(0 0 0 100%)"','clipPath:"inset(0 0 0 0%)",duration:.25,ease:"power3.out"')
IN={'h1':(0,('scale:1.06','scale:1,duration:.25,ease:"back.out(2)"')),'h2':(0,('scale:1.06','scale:1,duration:.25,ease:"back.out(2)"')),'a1':(2.19,slam),'a2':(2.55,wipe),'c1':(3.68,slam),'c2':(4.0,wipe),
'd1':(5.0,slam),'d2':(5.35,wipe),'e1':(6.85,slam),'e2':(7.2,wipe),'f1':(14.71,slam),'f2':(15.05,wipe),
'j1':(15.89,slam),'j2':(16.2,wipe),'z1':(16.95,slam),'z2':(17.15,slam)}
tw=[f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});' for k,(t,(a,b)) in IN.items()]
tw+=['tl.fromTo("#c3",{scaleX:0},{scaleX:1,duration:.3,ease:"power3.out"},4.2);','tl.fromTo("#z3",{scaleX:0},{scaleX:1,duration:.35,ease:"power3.out"},17.4);',
'tl.to("#d0",{opacity:0,y:-40,duration:.15},6.7);',
'tl.fromTo("#w0",{scale:1.25},{scale:1.05,duration:.35,ease:"power3.out"},0);','tl.to("#w0",{scale:1,duration:1.8},0.35);',
'tl.fromTo("#w1",{scale:1.12},{scale:1,duration:3.6,ease:"power1.out"},4.97);','tl.fromTo("#w2",{scale:1.0},{scale:1.1,duration:1.75},16.87);',
'tl.fromTo("#g2 .bg",{clipPath:"inset(0 100% 0 0)"},{clipPath:"inset(0 0% 0 0)",duration:.2,ease:"power3.out"},2.17);',
'tl.fromTo("#g3 .bg",{clipPath:"inset(100% 0 0 0)"},{clipPath:"inset(0% 0 0 0)",duration:.2,ease:"power3.out"},3.66);',
'tl.fromTo("#g7 .bg",{clipPath:"inset(0 0 0 100%)"},{clipPath:"inset(0 0 0 0%)",duration:.2,ease:"power3.out"},15.87);']
# pendulum: enters from top, swings; text swaps on each centre crossing (wipe in swing direction)
tw+=['tl.set("#pm",{opacity:0},8.56);','tl.fromTo("#pd",{y:-1300,rotation:-20},{y:0,rotation:-28,duration:.34,ease:"power2.out"},8.56);']
sw=[(8.9,9.9,-20,0,'in'),(9.9,10.5,0,18,'out'),(10.5,11.05,18,0,'in'),(11.05,11.6,0,-18,'out'),(11.6,12.1,-18,0,'in'),(12.1,12.75,0,18,'out'),(12.75,13.45,18,0,'in'),(13.45,14.05,0,-18,'out'),(14.05,14.69,-18,0,'in')]
for a,b,r0,r1,e in sw: tw.append(f'tl.fromTo("#pd",{{rotation:{r0}}},{{rotation:{r1},duration:{round(b-a,2)},ease:"sine.{e}"}},{a});')
tw.append('tl.fromTo("#t1",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},8.75);')
swaps=[(9.9,'t1','t2',1),(11.05,'t2','t3',-1),(12.1,'t3','t4',1),(13.45,'t4','t5',-1)]
for t,o,n,dr in swaps:
    out_='inset(0 0 0 100%)' if dr>0 else 'inset(0 100% 0 0)'; in0='inset(0 100% 0 0)' if dr>0 else 'inset(0 0 0 100%)'
    tw.append(f'tl.fromTo("#{o}",{{clipPath:"inset(0 0 0 0%)"}},{{clipPath:"{out_}",duration:.28,ease:"power2.inOut",immediateRender:false}},{t-.12});')
    tw.append(f'tl.fromTo("#{n}",{{clipPath:"{in0}"}},{{clipPath:"inset(0 0% 0 0%)",duration:.3,ease:"power2.inOut",immediateRender:false}},{t-.08});')
tw.append('tl.set("#ph",{opacity:0},11.05);tl.set("#pm",{opacity:1},11.05);')
for i,s,e,h in G[:-1]: tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.1}},{round(e-.1,2)});')
SFX=[('imp',0,.55),('whoosh',2.15,.4),('pop',2.55,.4),('whoosh',3.64,.4),('pop',4.0,.4),('tick',4.2,.45),('whoosh',4.95,.35),('pop',5.35,.4),('pop',7.2,.4),
('whoosh',8.56,.45),('ding',9.9,.35),('whoosh',11.05,.35),('tick',12.1,.45),('tick',13.45,.45),('whoosh',14.69,.4),('pop',15.05,.4),('whoosh',15.87,.4),('pop',16.2,.4),('imp',16.9,.45),('ding',17.4,.35)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{t}" data-duration="1.5" data-track-index="{5+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"M9"; src:url("assets/fonts/m9.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
html,body{{margin:0;background:#111}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#111}}
.vw{{position:absolute;inset:0;overflow:hidden}} .vw video{{width:100%;height:100%;object-fit:cover}}
.grp{{position:absolute;inset:0;z-index:10}}
.bg{{position:absolute;inset:0}} .red{{background:#C8102E}} .white{{background:#FAFAF7}} .black{{background:#0B0B0B}}
.lav{{background:radial-gradient(circle at 50% 45%,#FFFFFF 0%,#F4EEF8 60%,#E6DDEE 100%)}}
.dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.55))}}
.hook{{position:absolute;left:0;right:0;top:330px;display:flex;flex-direction:column;align-items:center;gap:30px;direction:rtl}}
.st{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;direction:rtl;padding-bottom:160px}}
.low{{position:absolute;left:0;right:0;top:1190px;height:420px}}
.sw{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;gap:26px;direction:rtl}}
.rp,.wp{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45);font-family:"Aslam";line-height:1.3;padding:20px 46px 6px}}
.rp{{background:#C8102E;color:#fff;font-size:118px}} .wp{{background:#fff;color:#111;font-size:80px}}
.big{{font-family:"Aslam";font-size:150px;line-height:1.25;white-space:nowrap}} .mid{{font-family:"Aslam";font-size:120px;line-height:1.25;white-space:nowrap;text-shadow:0 6px 24px rgba(0,0,0,.7)}}
.w{{color:#fff}} .r{{color:#C8102E}}
.pill{{width:fit-content;border-radius:999px;font-family:"Noori";font-size:84px;line-height:1.3;padding:18px 54px 4px;white-space:nowrap}}
.pill.k{{background:#0B0B0B;color:#fff}} .pill.r{{background:#C8102E;color:#fff}} .pill.wt{{background:#fff;color:#0B0B0B}}
.bar{{display:block;width:360px;height:22px;border-radius:12px;background:#C8102E;transform-origin:50% 50%}}
.tx{{position:absolute;left:0;right:0;top:1180px;display:flex;flex-direction:column;align-items:center;gap:6px;direction:rtl;clip-path:inset(0 100% 0 0)}}
#t1{{clip-path:none;opacity:0}}
.en{{font-family:"Anton";font-size:190px;line-height:1;letter-spacing:2px}} .en.sm{{font-size:110px}}
.ur{{font-family:"Aslam";font-size:132px;line-height:1.25;color:#141414;white-space:nowrap}}
.bl{{color:#1E3FA0}} .gd{{color:#E2A200}} .rd{{color:#D7262E}} .dk{{color:#141414}}
.pend{{position:absolute;left:540px;top:-60px;width:0;height:0;transform-origin:0 0;z-index:3}}
.str{{position:absolute;left:-3px;top:0;width:6px;height:580px;background:#1A1A1A;border-radius:3px}}
.tag{{position:absolute;top:560px;left:-170px;width:340px;filter:drop-shadow(18px 30px 26px rgba(0,0,0,.35))}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}
{grps}
<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="18.0" data-track-index="4" data-volume="1"></audio>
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
