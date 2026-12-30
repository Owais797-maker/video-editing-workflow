D=14.9
# (src, mediaStart, start, end)
V=[('cake',0.0,0,1.3),('hepta',0.0,1.3,5.4),('hepta',6.0,5.4,7.3),('hepta',14.6,7.3,9.6),('hepta',9.0,9.6,10.9),('cake',3.4,10.9,13.12),('hepta',11.0,13.12,D)]
vids=''.join(f'<div class="vw" id="w{i}"><video id="v{i}" class="clip" src="assets/v/{s}.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%2}"></video></div>' for i,(s,m,a,b) in enumerate(V))
G=[('g1',0,2.72,'<div class="hook"><div id="h1" class="rp">شہدادپور سے</div><div id="h2" class="wp">میٹھا تحفہ!</div></div>'),
('g2',2.72,5.4,'<div class="mid"><div id="n1" class="big">حسن صوفی صاحب</div><div id="n2" class="yp">صوفی بیکرز</div></div>'),
('g3',5.4,8.28,'<div class="mid top"><div id="p0" class="pp">بکروں کے لیے</div></div><div class="prods"><div id="pa" class="prod"><img src="assets/img/hepta.png"/><span>ہیپٹا سیف</span></div><div id="pb" class="prod"><img src="assets/img/hg.png"/><span>ہیوی گولڈ</span></div></div>'),
('g4',8.28,10.9,'<div class="mid"><div id="c1" class="wp sm">بکرے ہوں یا بیکری</div><div id="c2" class="rp"><b>COMPROMISE</b> نہیں!</div></div>'),
('g5',10.9,13.12,'<div class="mid"><div id="k0" class="yp">اور یار،</div><div id="k1" class="big xl">کیا <b>CAKE</b> تھا!</div></div>'),
('g6',13.12,D,'<div id="dim"></div><div class="prods end"><div id="ea" class="prod"><img src="assets/img/hepta.png"/></div><div id="eb" class="prod"><img src="assets/img/hg.png"/></div></div><div class="mid low"><div id="e1" class="big">بڑے <b>FARMERS</b></div><div id="e2" class="yp">کا بھروسا</div></div>')]
IN={'h1':0,'h2':0.15,'n1':2.75,'n2':4.12,'p0':5.45,'pa':6.34,'pb':7.36,'c1':8.3,'c2':9.44,'k0':10.92,'k1':11.7,'ea':13.15,'eb':13.3,'e1':13.5,'e2':13.75}
SFX=[('imp',0,.5),('whoosh',1.25,.3),('whoosh',2.7,.3),('pop',4.12,.4),('whoosh',5.38,.3),('pop',6.34,.45),('pop',7.36,.45),('whoosh',8.26,.3),('imp',9.44,.45),('whoosh',10.88,.3),('ding',11.7,.4),('whoosh',13.1,.3),('ding',13.5,.35)]
tw=[]
for k,t in IN.items():
    if k in('h1','h2'): tw.append(f'tl.fromTo("#{k}",{{scale:1.3}},{{scale:1,duration:.3,ease:"back.out(2)"}},{t});')
    elif k in('pa','ea'): tw.append(f'tl.fromTo("#{k}",{{opacity:0,x:-300,rotation:-12}},{{opacity:1,x:0,rotation:-4,duration:.45,ease:"back.out(1.6)"}},{t});')
    elif k in('pb','eb'): tw.append(f'tl.fromTo("#{k}",{{opacity:0,x:300,rotation:12}},{{opacity:1,x:0,rotation:4,duration:.45,ease:"back.out(1.6)"}},{t});')
    elif k in('c2','k1'): tw.append(f'tl.fromTo("#{k}",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.2)"}},{t});')
    else: tw.append(f'tl.fromTo("#{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{t});')
for i,s,e,h in G[:-1]:
    tw.append(f'tl.to("#{i} > div",{{opacity:0,duration:.15}},{round(e-.16,2)});')
punch={9.44:'#w4',11.7:'#w5'}
for i,(s,m,a,b) in enumerate(V):
    tw.append(f'tl.fromTo("#w{i}",{{scale:1.12}},{{scale:1.0,duration:{round(b-a,2)},ease:"power1.out"}},{a});')
tw.append('tl.fromTo("#w4",{x:0},{x:-14,duration:.05,yoyo:true,repeat:5},9.44);')
tw.append('tl.fromTo("#flash",{opacity:.0},{opacity:.85,duration:.06},11.7); tl.to("#flash",{opacity:0,duration:.35},11.76);')
tw.append('tl.fromTo("#dim",{opacity:0},{opacity:1,duration:.3},13.12);')
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{t}" data-duration="1.5" data-track-index="{5+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"M9"; src:url("assets/fonts/m9.ttf"); }}
html,body{{margin:0;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.vw{{position:absolute;inset:0;overflow:hidden}}
.vw video{{width:100%;height:100%;object-fit:cover}}
#flash{{position:absolute;inset:0;background:#fff;z-index:8;opacity:0}}
#dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(43,20,6,.35),rgba(43,20,6,.8))}}
.grp{{position:absolute;inset:0;z-index:10}}
.hook,.mid{{position:absolute;left:0;right:0;top:760px;display:flex;flex-direction:column;align-items:center;gap:22px;direction:rtl}}
.hook{{top:330px}} .mid.top{{top:330px}} .mid.low{{top:1300px}}
.rp,.wp,.yp,.pp{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45)}}
.rp{{background:#E0262E;color:#fff;font-family:"Aslam";font-size:116px;line-height:1.3;padding:20px 46px 6px}}
.wp{{background:#fff;color:#111;font-family:"Aslam";font-size:110px;line-height:1.3;padding:20px 46px 6px}}
.wp.sm{{font-size:80px}}
.yp{{background:#FFC72C;color:#2B1406;font-family:"Noori";font-size:76px;line-height:1.3;padding:16px 40px 6px}}
.pp{{background:#5B2484;color:#fff;font-family:"Noori";font-size:72px;line-height:1.3;padding:16px 40px 6px}}
b{{font-family:"M9";font-size:.74em;font-weight:900}}
.big{{font-family:"Aslam";font-size:112px;color:#fff;line-height:1.25;white-space:nowrap;text-shadow:0 8px 0 rgba(0,0,0,.6),0 0 40px rgba(0,0,0,.7)}}
.big.xl{{font-size:150px;color:#FFC72C}}
.prods{{position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center;gap:40px}}
.prods.end{{top:330px}}
.prod{{width:440px;display:flex;flex-direction:column;align-items:center;gap:14px;direction:rtl}}
.prod img{{height:620px;filter:drop-shadow(0 26px 30px rgba(0,0,0,.6))}}
.prod span{{font-family:"Aslam";font-size:78px;color:#2B1406;background:#FFC72C;border-radius:20px;padding:14px 30px 2px;line-height:1.3;white-space:nowrap}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}
<div id="flash"></div>
{grps}
<audio id="vo" class="clip" src="assets/a/vo2.wav" data-start="0" data-duration="14.63" data-track-index="4" data-volume="1"></audio>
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
