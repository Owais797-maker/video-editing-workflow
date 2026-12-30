D=28.5
# (src, mediaStart, start, end)
V=[('o',10.0,0,3.34),('o',0.0,3.34,5.06),('os',20.0,9.46,14.84),('os',14.0,19.44,21.84),('os',6.6,21.84,24.3),('os',23.0,24.3,D)]
vids=''.join(f'<div class="vw" id="w{i}"><video id="v{i}" class="clip" src="assets/v/{s}.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%2}"></video></div>' for i,(s,m,a,b) in enumerate(V))
G=[('g1',0,3.34,'<div class="hook"><div id="h1" class="rp">نارتھ ناظم آباد سے</div><div id="h2" class="wp">ڈینش بھائی کا آرڈر ریڈی!</div></div>'),
('g2',3.34,5.06,'<div class="mid"><div id="r1" class="yp">اس آرڈر کا اصل</div><div id="r2" class="big xl"><b>HERO</b></div></div>'),
('g3',5.06,9.46,'<div class="pvbg" id="bg1"><div class="sun" id="sun1"></div></div><div class="ttl" id="t0"><b>POWER</b> <b class="gd">VIMIX</b></div><img id="pv1" class="pv" src="assets/img/pv.png"/><div class="chips"><div id="m1" class="chip2"><b>MINERALS</b></div><div id="m2" class="chip2"><b>VITAMINS</b></div><div id="m3" class="chip2"><b>YEAST</b></div></div><div id="m4" class="yp bot">ایک ہی <b>BAG</b> میں</div>'),
('g4',9.46,14.84,'<div class="mid"><div id="s1" class="wp sm">چھوٹا بکرا ہو یا بڑا فارم</div><div id="s2" class="rp sm">اس <b>SEASON</b> میں</div><div id="s3" class="big" style="font-size:80px"><b>MINERALS</b> سب سے ضروری!</div></div>'),
('g5',14.84,19.44,'<div class="pvbg" id="bg2"><div class="sun" id="sun2"></div></div><img id="pv2" class="pv sideL" src="assets/img/pv.png"/><div class="ben"><div id="b0" class="hd">بکرے کی</div><div id="b1" class="tk"><i>✓</i><b>GROWTH</b></div><div id="b2" class="tk"><i>✓</i>چستی</div><div id="b3" class="tk"><i>✓</i>کھال پر رونق</div></div>'),
('g6',19.44,21.84,'<div class="lbl"><div id="c1" class="tag"><b>COPPRAID</b></div><div id="c2" class="yp">چمک والے کیپسول</div></div>'),
('g7',21.84,24.3,'<div class="lbl"><div id="a1" class="tag"><b>ATRIZOLE</b></div><div id="a2" class="yp">پیٹ کے کیڑوں کی دوائی</div></div>'),
('g8',24.3,D,'<div class="mid up"><div id="e0" class="big">شکریہ ڈینش بھائی!</div></div><div class="mid low"><div id="e1" class="big sm2">بڑے <b>FARMERS</b> اور <b>RESELLERS</b></div><div id="e2" class="yp">کا بھروسا</div></div>')]
IN={'h1':0,'h2':0.15,'r1':3.36,'r2':4.2,'t0':5.08,'pv1':5.1,'m1':6.42,'m2':7.2,'m3':7.92,'m4':8.44,'s1':9.48,'s2':11.76,'s3':12.5,'pv2':14.86,'b0':15.0,'b1':16.3,'b2':16.96,'b3':18.08,'c1':20.0,'c2':20.56,'a1':21.86,'a2':22.86,'e0':24.32,'e1':25.96,'e2':26.3}
SFX=[('imp',0,.5),('whoosh',3.3,.3),('imp',4.2,.45),('whoosh',5.04,.35),('tick',6.42,.5),('tick',7.2,.5),('tick',7.92,.5),('pop',8.44,.4),('whoosh',9.44,.3),('imp',12.5,.4),('whoosh',14.82,.35),('tick',16.3,.5),('tick',16.96,.5),('tick',18.08,.5),('whoosh',19.42,.3),('pop',20.0,.4),('whoosh',21.82,.3),('pop',21.86,.4),('whoosh',24.28,.3),('ding',25.96,.4)]
tw=[]
spec={'h1':'scale:1.3|scale:1,duration:.3,ease:"back.out(2)"','h2':'scale:1.3|scale:1,duration:.3,ease:"back.out(2)"',
 'r2':'opacity:0,scale:2.2|opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"','s3':'opacity:0,scale:1.8|opacity:1,scale:1,duration:.3,ease:"back.out(2.2)"',
 'pv1':'opacity:0,y:500,rotation:-10|opacity:1,y:0,rotation:-3,duration:.6,ease:"back.out(1.4)"','pv2':'opacity:0,x:-400|opacity:1,x:0,duration:.5,ease:"power3.out"',
 'c1':'opacity:0,x:-200|opacity:1,x:0,duration:.35,ease:"back.out(1.8)"','a1':'opacity:0,x:-200|opacity:1,x:0,duration:.35,ease:"back.out(1.8)"'}
for k,t in IN.items():
    if k in spec: a,b=spec[k].split('|')
    elif k[0] in 'mb' and k not in('m4','b0'): a,b='opacity:0,x:120','opacity:1,x:0,duration:.3,ease:"back.out(2)"'
    else: a,b='opacity:0,y:40','opacity:1,y:0,duration:.3,ease:"power3.out"'
    tw.append(f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});')
for i,s,e,h in G[:-1]:
    tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.15}},{round(e-.16,2)});')
for i,(s,m,a,b) in enumerate(V):
    tw.append(f'tl.fromTo("#w{i}",{{scale:1.1}},{{scale:1.0,duration:{round(b-a,2)},ease:"power1.out"}},{a});')
tw.append('tl.fromTo("#bg1",{clipPath:"circle(0% at 50% 50%)"},{clipPath:"circle(80% at 50% 50%)",duration:.4,ease:"power2.out"},5.06);')
tw.append('tl.fromTo("#bg2",{clipPath:"circle(0% at 20% 50%)"},{clipPath:"circle(120% at 20% 50%)",duration:.4,ease:"power2.out"},14.84);')
tw.append('tl.fromTo("#sun1",{rotation:0},{rotation:40,duration:4.4,ease:"none"},5.06);tl.fromTo("#sun2",{rotation:0},{rotation:40,duration:4.6,ease:"none"},14.84);')
tw.append('tl.fromTo("#pv1",{scale:1},{scale:1.06,duration:3,ease:"none"},5.7);')
tw.append('tl.fromTo("#flash",{opacity:0},{opacity:.8,duration:.05},4.2);tl.to("#flash",{opacity:0,duration:.3},4.25);')
tw.append('tl.fromTo("#flash",{opacity:0},{opacity:.6,duration:.05},12.5);tl.to("#flash",{opacity:0,duration:.3},12.55);')
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{t}" data-duration="1.5" data-track-index="{5+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"M9"; src:url("assets/fonts/m9.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
html,body{{margin:0;background:#0F1B5C}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0F1B5C}}
.vw{{position:absolute;inset:0;overflow:hidden}}
.vw video{{width:100%;height:100%;object-fit:cover}}
#flash{{position:absolute;inset:0;background:#fff;z-index:20;opacity:0}}
.grp{{position:absolute;inset:0;z-index:10}}
.pvbg{{position:absolute;inset:0;overflow:hidden;background:radial-gradient(circle at 50% 45%,#2A47C2 0%,#1B2F8F 45%,#0F1B5C 100%)}}
.sun{{position:absolute;left:-460px;top:-100px;width:2000px;height:2000px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(242,183,5,.13) 0deg 8deg,rgba(242,183,5,0) 8deg 20deg)}}
.ttl{{position:absolute;left:0;right:0;top:260px;text-align:center;font-family:"Anton";font-size:170px;color:#fff;line-height:1}}
.ttl b{{font-family:"Anton";font-weight:400;font-size:1em}} .ttl .gd{{color:#F2B705}}
.pv{{position:absolute;left:250px;top:500px;height:900px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))}}
.pv.sideL{{left:-50px;top:520px;height:840px}}
.chips{{position:absolute;right:30px;top:640px;display:flex;flex-direction:column;gap:26px;align-items:flex-end}}
.chip2{{background:#F2B705;color:#0F1B5C;border-radius:18px;padding:14px 28px;box-shadow:0 12px 28px rgba(0,0,0,.4)}}
.chip2 b{{font-family:"M9";font-size:46px}}
.bot{{position:absolute;left:0;right:0;margin:0 auto;top:1450px}}
.ben{{position:absolute;right:30px;top:640px;width:520px;display:flex;flex-direction:column;align-items:flex-end;gap:30px;direction:rtl}}
.hd{{font-family:"Aslam";font-size:96px;color:#F2B705;line-height:1.2;text-shadow:0 6px 0 rgba(0,0,0,.4)}}
.tk{{font-family:"Aslam";font-size:76px;color:#fff;line-height:1.35;display:flex;align-items:center;gap:18px;white-space:nowrap}}
.tk b{{font-family:"M9";font-size:60px}}
.tk i{{font-style:normal;font-family:"M9";font-size:40px;width:66px;height:66px;border-radius:50%;background:#2EBD59;color:#fff;display:flex;align-items:center;justify-content:center;flex:none}}
.hook,.mid,.lbl{{position:absolute;left:0;right:0;top:760px;display:flex;flex-direction:column;align-items:center;gap:22px;direction:rtl}}
.hook{{top:330px}} .mid.up{{top:420px}} .mid.low{{top:1240px}} .lbl{{top:1300px}}
.rp,.wp,.yp,.tag{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45)}}
.rp{{background:#E0262E;color:#fff;font-family:"Aslam";font-size:104px;line-height:1.3;padding:20px 46px 6px}}
.rp.sm{{font-size:80px}}
.wp{{background:#fff;color:#111;font-family:"Aslam";font-size:70px;line-height:1.3;padding:20px 46px 6px}}
.wp.sm{{font-size:70px}}
.yp{{background:#F2B705;color:#0F1B5C;font-family:"Noori";font-size:72px;line-height:1.3;padding:16px 40px 6px}}
.tag{{background:#1B2F8F;color:#fff;padding:16px 36px;border:4px solid #F2B705}}
.tag b{{font-size:64px}}
b{{font-family:"M9";font-size:.74em;font-weight:900}}
.big{{font-family:"Aslam";font-size:104px;color:#fff;line-height:1.25;white-space:nowrap;text-shadow:0 8px 0 rgba(0,0,0,.6),0 0 40px rgba(0,0,0,.7)}}
.big.xl{{font-size:220px;color:#F2B705}} .big.xl b{{font-family:"Anton";font-weight:400;font-size:1em}}
.big.sm2{{font-size:70px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}
{grps}
<div id="flash"></div>
<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="28.18" data-track-index="4" data-volume="1"></audio>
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
