# Jama Cloth urgent dispatch, Heavy Gold. ELEGANT navy + gold: floating footage card, route pin, gold stopwatch ring, spotlight product + DCP seal.
D=24.0
N='#0B1636'; GD='#E9C46A'; GL='#F6E3A8'
V=[('a',3.0,0,3.24),('a',9.8,19.24,D)]
vids=''.join(f'<div class="vw" id="w{i}"><video id="v{i}" class="clip" src="assets/v/a.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%2}"></video></div>' for i,(s,m,a,b) in enumerate(V))
card='<div class="card" id="cd"><video id="v9" class="clip" src="assets/v/a.mp4" muted data-start="3.24" data-duration="5.52" data-media-start="0.2" data-track-index="2"></video></div>'
R=150; C=2*3.14159*R
G=[('g1',0,3.24,'<div class="hook"><div id="h1" class="rp">فون آیا،</div><div id="h2" class="wp"><span class="nb">10</span> منٹ میں مال روانہ!</div></div>'),
('g2',3.24,8.76,'''<div class="bg navy"></div><div class="lines"></div>
<div class="kick" id="kk">EXPRESS DISPATCH</div>
<div class="low"><div class="n4" id="n4"><b>4</b><span>بورے ہیوی گولڈ</span></div><div class="to" id="to">مدثر بھائی کے لیے</div>
<div class="loc" id="loc"><svg viewBox="0 0 40 52" class="pin"><path d="M20 2C10 2 3 9.5 3 19c0 12 17 31 17 31s17-19 17-31C37 9.5 30 2 20 2z" fill="#E63946"/><circle cx="20" cy="19" r="7" fill="#fff"/></svg><span>جامع کلاتھ مارکیٹ، کراچی</span></div></div>'''),
('g3',8.76,13.34,f'''<div class="bg navy"></div><div class="lines"></div>
<div class="kick" id="k3">URGENT ORDER</div>
<div class="watch"><svg viewBox="0 0 400 400" class="ring"><circle cx="200" cy="200" r="{R}" stroke="rgba(233,196,106,.18)" stroke-width="14" fill="none"/><circle id="arc" cx="200" cy="200" r="{R}" stroke="{GD}" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="{C:.1f}" stroke-dashoffset="{C:.1f}" transform="rotate(-90 200 200)"/></svg>
<div class="clk"><b id="mm">0</b><small>منٹ</small></div></div>
<div class="steps"><span id="s1">فون</span><i id="s2"></i><span id="s3">ریڑھی پر لوڈ</span></div>
<div class="only" id="on">صرف <b><span class="nb">8</span> سے <span class="nb">10</span></b> منٹ</div>'''),
('g4',13.34,19.24,'''<div class="bg navy"></div><div class="spot"></div>
<img id="bag" class="bag" src="assets/img/hg.png"/>
<div class="pills"><div class="gp" id="m1"><i>✓</i>منرلز</div><div class="gp" id="m2"><i>✓</i>وٹامنز</div></div>
<div class="seal" id="seal"><div class="jp"></div><b>DCP</b><small>جاپان والا</small></div>
<div class="wow" id="wow">کمال ہو گیا!</div>'''),
('g5',19.24,D,'<div class="fade"></div><div class="end"><div id="e1" class="el">سروس بھی <b>کمال</b></div><div id="e2" class="el">رزلٹ بھی <b>کمال</b></div><div id="e3" class="gplate">بڑے فارمرز کا بھروسا</div></div>')]
up=('opacity:0,y:40','opacity:1,y:0,duration:.45,ease:"power3.out"')
blur=('opacity:0,filter:"blur(12px)",y:24','opacity:1,filter:"blur(0px)",y:0,duration:.5,ease:"power2.out"')
IN={'h1':(0,('scale:1.06','scale:1,duration:.25')),'h2':(0,('scale:1.06','scale:1,duration:.25')),
'cd':(3.26,('opacity:0,y:120,scale:.92','opacity:1,y:0,scale:1,duration:.6,ease:"power3.out"')),'kk':(3.4,('opacity:0,scaleX:1.25','opacity:1,scaleX:1,duration:.7,ease:"power2.out"')),
'n4':(3.6,blur),'to':(4.9,blur),'loc':(6.3,('opacity:0,y:30,scale:.9','opacity:1,y:0,scale:1,duration:.4,ease:"back.out(1.8)"')),
'k3':(8.8,('opacity:0,scaleX:1.25','opacity:1,scaleX:1,duration:.7,ease:"power2.out"')),'s1':(9.0,up),'s3':(10.6,up),'on':(11.76,blur),
'bag':(13.36,('opacity:0,y:160,scale:.9','opacity:1,y:0,scale:1,duration:.7,ease:"power3.out"')),'m1':(13.7,up),'m2':(14.4,up),
'seal':(15.6,('opacity:0,scale:2.2,rotation:-40','opacity:1,scale:1,rotation:-10,duration:.4,ease:"back.out(1.8)"')),'wow':(17.9,blur),
'e1':(19.3,blur),'e2':(20.4,blur),'e3':(21.75,('opacity:0,clipPath:"inset(0 50% 0 50%)"','opacity:1,clipPath:"inset(0 0% 0 0%)",duration:.5,ease:"power3.out"'))}
tw=[f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});' for k,(t,(a,b)) in IN.items()]
tw+=[f'tl.to("#arc",{{strokeDashoffset:{C*0.2:.1f},duration:2.6,ease:"power1.inOut"}},9.0);',f'tl.to("#arc",{{strokeDashoffset:0,duration:.7,ease:"power2.out"}},11.7);',
'const ck={v:0};tl.to(ck,{v:8,duration:2.6,ease:"power1.inOut",onUpdate:()=>{document.getElementById("mm").textContent=Math.round(ck.v)}},9.0);tl.to(ck,{v:10,duration:.7,ease:"power2.out",onUpdate:()=>{document.getElementById("mm").textContent=Math.round(ck.v)}},11.7);',
'tl.fromTo("#s2",{scaleX:0},{scaleX:1,duration:1.4,ease:"power1.inOut"},9.2);',
'tl.fromTo("#g2 .bg",{opacity:0},{opacity:1,duration:.3},3.24);','tl.fromTo("#g4 .spot",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.8,ease:"power2.out"},13.34);',
'tl.fromTo("#bag",{rotation:-2},{rotation:2,duration:2.9,yoyo:true,repeat:1,ease:"sine.inOut"},13.4);',
'tl.fromTo("#w0",{scale:1.25},{scale:1.05,duration:.3,ease:"power3.out"},0);','tl.to("#w0",{scale:1,duration:2.9},0.3);','tl.fromTo("#w1",{scale:1.12},{scale:1,duration:4.76,ease:"power1.out"},19.24);',
'tl.fromTo("#cd video",{scale:1.1},{scale:1,duration:5.5},3.24);']
for i,s,e,h in G[:-1]: tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.12}},{round(e-.12,2)});')
tw.append('tl.to("#cd",{opacity:0,duration:.12},8.64);')
SFX=[('imp',0,.5),('whoosh',3.22,.35),('pop',3.6,.35),('pop',6.3,.4),('whoosh',8.74,.35)]+[('tick',9.0+0.33*i,.35) for i in range(8)]+[('ding',11.76,.35),('whoosh',13.32,.35),('pop',13.7,.3),('pop',14.4,.3),('imp',15.6,.4),('ding',17.9,.35),('whoosh',19.22,.35),('ding',21.75,.35)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{round(t,2)}" data-duration="1.5" data-track-index="{5+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"M9"; src:url("assets/fonts/m9.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
@font-face {{ font-family:"PFI"; src:url("assets/fonts/pfi.ttf"); }}
html,body{{margin:0;background:{N}}} .nb{{font-family:"Anton";font-weight:400;padding:0 6px}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{N}}}
.vw{{position:absolute;inset:0;overflow:hidden}} .vw video,.card video{{width:100%;height:100%;object-fit:cover}}
.grp{{position:absolute;inset:0;z-index:10}}
.bg{{position:absolute;inset:0}} .navy{{background:radial-gradient(circle at 50% 35%,#1B2C5E 0%,{N} 60%,#060C20 100%)}}
.lines{{position:absolute;inset:0;background-image:linear-gradient(90deg,rgba(233,196,106,.07) 1px,transparent 1px);background-size:180px 100%}}
.hook{{position:absolute;left:0;right:0;top:330px;display:flex;flex-direction:column;align-items:center;gap:30px;direction:rtl}}
.rp,.wp{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45);font-family:"Aslam";line-height:1.3;padding:20px 46px 6px}}
.rp{{background:#D7162E;color:#fff;font-size:118px}} .wp{{background:#fff;color:#111;font-size:88px}}
.card{{position:absolute;z-index:12;left:120px;top:250px;width:840px;height:860px;border-radius:48px;overflow:hidden;border:3px solid rgba(233,196,106,.55);box-shadow:0 40px 80px rgba(0,0,0,.55)}}
.kick{{position:absolute;left:0;right:0;top:180px;text-align:center;font-family:"PFI";font-size:44px;color:{GD};letter-spacing:12px}}
.low{{position:absolute;left:0;right:0;top:1150px;display:flex;flex-direction:column;align-items:center;gap:14px;direction:rtl}}
.n4{{display:flex;align-items:center;gap:26px;direction:rtl}} .n4 b{{font-family:"Anton";font-size:200px;line-height:1;color:{GD};font-weight:400}} .n4 span{{font-family:"Aslam";font-size:96px;color:#fff;line-height:1.3;padding-top:20px}}
.to{{font-family:"Noori";font-size:70px;color:{GL};line-height:1.4;border-bottom:3px solid {GD};padding:0 20px}}
.loc{{margin-top:18px;display:flex;align-items:center;gap:18px;background:rgba(255,255,255,.08);border:2px solid rgba(233,196,106,.5);border-radius:999px;padding:14px 40px 6px;direction:rtl}}
.pin{{width:52px;height:68px;margin-bottom:8px}} .loc span{{font-family:"Noori";font-size:60px;color:#fff;line-height:1.3}}
.watch{{position:absolute;left:290px;top:440px;width:500px;height:500px}} .ring{{width:100%;height:100%}}
.clk{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}} .clk b{{font-family:"Anton";font-size:230px;line-height:1;color:#fff;font-weight:400}} .clk small{{font-family:"Noori";font-size:68px;color:{GD};line-height:1.2}}
.steps{{position:absolute;left:110px;right:110px;top:1010px;display:flex;align-items:center;gap:26px;direction:rtl}} .steps span{{font-family:"Aslam";font-size:72px;color:#fff;line-height:1.3;white-space:nowrap}}
.steps i{{flex:1;height:6px;border-radius:3px;background:linear-gradient(270deg,{GD},{GL});transform-origin:100% 50%}}
.only{{position:absolute;left:0;right:0;top:1200px;text-align:center;font-family:"Aslam";font-size:110px;color:#fff;direction:rtl;line-height:1.3}} .only b{{color:{GD};font-weight:400}}
.spot{{position:absolute;left:90px;top:360px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(233,196,106,.35) 0%,rgba(233,196,106,.08) 45%,transparent 70%)}}
.bag{{position:absolute;left:330px;top:380px;width:480px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.55))}}
.pills{{position:absolute;left:0;right:0;top:1150px;display:flex;justify-content:center;gap:30px;direction:rtl}}
.gp{{display:flex;align-items:center;gap:16px;border:3px solid {GD};border-radius:999px;padding:12px 40px 4px;font-family:"Aslam";font-size:70px;color:#fff;line-height:1.3}} .gp i{{font-style:normal;width:52px;height:52px;border-radius:50%;background:{GD};color:{N};font-family:"M9";font-size:30px;display:flex;align-items:center;justify-content:center;margin-bottom:8px}}
.seal{{position:absolute;left:70px;top:330px;width:290px;height:290px;border-radius:50%;background:#fff;border:10px double {GD};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 20px 40px rgba(0,0,0,.45)}}
.seal .jp{{width:56px;height:56px;border-radius:50%;background:#BC002D;margin-bottom:4px}} .seal b{{font-family:"Anton";font-size:92px;line-height:1;color:{N};font-weight:400}} .seal small{{font-family:"Noori";font-size:44px;color:#BC002D;line-height:1.3}}
.wow{{position:absolute;left:0;right:0;top:1300px;text-align:center;font-family:"Aslam";font-size:140px;color:{GD};direction:rtl;text-shadow:0 10px 30px rgba(0,0,0,.5)}}
.fade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,22,54,.0) 25%,rgba(11,22,54,.85) 70%,rgba(11,22,54,.95) 100%)}}
.end{{position:absolute;left:0;right:0;top:880px;display:flex;flex-direction:column;align-items:center;gap:6px;direction:rtl}}
.el{{font-family:"Aslam";font-size:116px;color:#fff;line-height:1.3;text-shadow:0 8px 24px rgba(0,0,0,.6)}} .el b{{color:{GD};font-weight:400}}
.gplate{{margin-top:30px;background:linear-gradient(135deg,{GL},{GD} 55%,#C9A040);color:{N};font-family:"Aslam";font-size:84px;line-height:1.3;padding:18px 54px 6px;border-radius:20px;box-shadow:0 16px 36px rgba(0,0,0,.45)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}
{grps}
{card}
<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="23.47" data-track-index="4" data-volume="1"></audio>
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
