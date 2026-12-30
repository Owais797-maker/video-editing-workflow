D=24.3
MW,MH=open('map.txt').read().split('\n')[0].split(); MP=open('map.txt').read().split('\n')[1]
NUM='0336 0380281'
V=[('b',2.6,0,3.9),('bs',8.0,7.84,10.22)]
vids=''.join(f'<div class="vw" id="w{i}"><video id="v{i}" class="clip" src="assets/v/{s}.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%2}"></video></div>' for i,(s,m,a,b) in enumerate(V))
# window video inside bento (S5)
win=f'<div class="tile vid" id="tv"><video id="v9" class="clip" src="assets/v/bs.mp4" muted data-start="17.84" data-duration="{round(D-17.84,2)}" data-media-start="14.0" data-track-index="2"></video></div>'
G=[('g1',0,3.9,'<div class="hook"><div id="h1" class="rp">اتنا بڑا بکرا،</div><div id="h2" class="wp">کیا پی رہا ہے؟</div></div>'),
('g2',3.9,7.84,'''<div class="canvas"></div><div class="grid"></div><img id="bag" class="bag" src="assets/img/bm.png"/>
<div class="hl" id="hl0">یہ ہے</div><div class="selw" id="sel"><div class="sel"><span class="nm">BUTTERY MILK</span><i class="hd a"></i><i class="hd b"></i><i class="hd c"></i><i class="hd d"></i></div><svg id="cur" class="cur" viewBox="0 0 24 24"><path d="M3 2 L20 12 L12 13.5 L8.5 21 Z" fill="#111" stroke="#fff" stroke-width="1.5"/></svg></div>
<div class="tile y" id="tf"><small>BUTTER</small><b>FAT</b></div><div class="tile gr" id="tp"><small>HIGH</small><b>PROTEIN</b></div>'''),
('g3',7.84,10.22,'<div class="mid"><div id="n1" class="chip">تگڑا بکرا</div><div id="n2" class="big">نوید بھائی کا!</div></div>'),
('g4',10.22,17.84,f'''<div class="canvas"></div><div class="grid"></div>
<div class="stack"><div class="card c3" id="k3"><svg viewBox="0 0 {MW} {MH}" class="map"><path d="{MP}" fill="#E0262E" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg><div class="ct"><b>ALL OVER</b><b class="r">PAKISTAN</b></div></div>
<div class="card c2" id="k2"><div class="kl">نوید بھائی</div><div class="kn">1<span>KG</span></div><div class="ks">بھی بھیجتے ہیں!</div></div>
<div class="card c1" id="k1"><div class="kl">ہماری دکان پر</div><div class="kn dk">5<span>KG</span></div><div class="ks">سے کم نہیں</div></div></div>'''),
('g5',17.84,D,f'''<div class="canvas"></div><div class="grid"></div>
<div class="bento"><div class="tile w1" id="b1"><i>✓</i>پرانے شوقین</div><div class="tile w2" id="b2"><i>✓</i>زبردست بکرے</div><div class="tile w3" id="b3"><i>✓</i>مفید <b>ADVICE</b></div></div>
<div class="call" id="call"><span class="ph">📞</span>{NUM}</div>''')]
IN={'h1':0,'h2':0.15,'bag':3.95,'hl0':4.0,'sel':4.45,'tf':6.2,'tp':7.0,'n1':7.9,'n2':8.3,'k1':10.25,'k2':10.25,'k3':10.25,'tv':17.86,'b1':18.1,'b2':19.7,'b3':21.74,'call':22.3}
SFX=[('imp',0,.5),('whoosh',3.88,.35),('pop',4.45,.4),('tick',4.75,.45),('pop',6.2,.4),('pop',7.0,.4),('whoosh',7.82,.3),('whoosh',10.2,.35),('whoosh',13.1,.4),('ding',13.3,.35),('whoosh',15.5,.4),('tick',15.8,.45),('whoosh',17.82,.35),('tick',18.1,.45),('tick',19.7,.45),('tick',21.74,.45),('ding',22.3,.4)]
tw=[]
sp={'h1':('scale:1.3','scale:1,duration:.3,ease:"back.out(2)"'),'h2':('scale:1.3','scale:1,duration:.3,ease:"back.out(2)"'),
'bag':('opacity:0,y:600,rotation:8','opacity:1,y:0,rotation:3,duration:.6,ease:"back.out(1.3)"'),
'sel':('opacity:0,scale:.6','opacity:1,scale:1,duration:.35,ease:"back.out(2)"'),
'tf':('opacity:0,rotationY:-80,x:-200,z:-300','opacity:1,rotationY:0,x:0,z:0,duration:.5,ease:"back.out(1.4)"'),
'tp':('opacity:0,rotationY:80,x:200,z:-300','opacity:1,rotationY:0,x:0,z:0,duration:.5,ease:"back.out(1.4)"'),
'k1':('opacity:0,y:300,rotation:-6','opacity:1,y:0,rotation:-2,duration:.5,ease:"back.out(1.4)"'),'k2':('opacity:0,y:300,rotation:6','opacity:1,y:0,rotation:3,duration:.5,ease:"back.out(1.4)"'),'k3':('opacity:0,y:300,rotation:-3','opacity:1,y:0,rotation:-5,duration:.5,ease:"back.out(1.4)"'),
'tv':('opacity:0,rotationX:60,y:200','opacity:1,rotationX:0,y:0,duration:.5,ease:"back.out(1.3)"'),
'call':('opacity:0,scale:.5','opacity:1,scale:1,duration:.4,ease:"back.out(2)"'),'n2':('opacity:0,scale:1.6','opacity:1,scale:1,duration:.3,ease:"back.out(2)"')}
for k,t in IN.items():
    a,b=sp.get(k,('opacity:0,y:40,rotationX:50','opacity:1,y:0,rotationX:0,duration:.4,ease:"back.out(1.6)"'))
    tw.append(f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});')
tw.append('tl.fromTo("#cur",{x:260,y:200,opacity:0},{x:0,y:0,opacity:1,duration:.4,ease:"power2.out"},4.4);tl.to("#cur",{scale:.8,duration:.08,yoyo:true,repeat:1},4.8);')
tw.append('tl.to("#k1",{x:-1600,rotation:-25,duration:.5,ease:"power3.in"},13.0);')
tw.append('tl.to("#k2",{x:1600,rotation:25,duration:.5,ease:"power3.in"},15.45);')
tw.append('tl.fromTo("#k2 .kn",{scale:1},{scale:1.15,duration:.2,yoyo:true,repeat:1},13.5);')
tw.append('tl.fromTo("#k3 .map",{scale:.6,opacity:.3},{scale:1,opacity:1,duration:.5,ease:"back.out(1.6)"},15.6);')
for i,s,e,h in G[:-1]:
    tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.15}},{round(e-.16,2)});')
for i,(s,m,a,b) in enumerate(V):
    tw.append(f'tl.fromTo("#w{i}",{{scale:1.15}},{{scale:1.0,duration:{round(b-a,2)},ease:"power1.out"}},{a});')
tw.append('tl.fromTo("#g2 .canvas",{clipPath:"circle(0% at 50% 50%)"},{clipPath:"circle(80% at 50% 50%)",duration:.4,ease:"power2.out"},3.9);')
tw.append('tl.fromTo("#g4 .canvas",{clipPath:"inset(100% 0 0 0)"},{clipPath:"inset(0% 0 0 0)",duration:.35,ease:"power2.out"},10.22);')
tw.append('tl.fromTo("#g5 .canvas",{clipPath:"circle(0% at 50% 100%)"},{clipPath:"circle(150% at 50% 100%)",duration:.4,ease:"power2.out"},17.84);')
tw.append('tl.fromTo("#pill",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"back.out(2)"},3.95);tl.to("#pill",{opacity:0,duration:.2},22.1);')
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{t}" data-duration="1.5" data-track-index="{5+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"M9"; src:url("assets/fonts/m9.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
html,body{{margin:0;background:#F4F2EC}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#F4F2EC}}
.vw{{position:absolute;inset:0;overflow:hidden}}
.vw video,.tile.vid video{{width:100%;height:100%;object-fit:cover}}
.grp{{position:absolute;inset:0;z-index:10;perspective:1400px}}
.canvas{{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#FFFFFF 0%,#F4F2EC 55%,#DCD8CE 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(0,0,0,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(0,0,0,.05) 1px,transparent 1px);background-size:90px 90px}}
.hook,.mid{{position:absolute;left:0;right:0;top:330px;display:flex;flex-direction:column;align-items:center;gap:34px;direction:rtl}}
.mid{{top:760px}}
.rp,.wp,.chip{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45)}}
.rp{{background:#E0262E;color:#fff;font-family:"Aslam";font-size:112px;line-height:1.3;padding:20px 46px 6px}}
.wp{{background:#fff;color:#111;font-family:"Aslam";font-size:104px;line-height:1.3;padding:20px 46px 6px}}
.chip{{background:#F5E04A;color:#1E4D1E;font-family:"Noori";font-size:66px;line-height:1.3;padding:14px 36px 4px}}
.big{{font-family:"Aslam";font-size:130px;color:#fff;line-height:1.25;white-space:nowrap;text-shadow:0 8px 0 rgba(0,0,0,.6),0 0 40px rgba(0,0,0,.7)}}
.bag{{position:absolute;left:320px;top:640px;height:680px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))}}
.hl{{position:absolute;left:0;right:0;top:250px;text-align:center;font-family:"Noori";font-size:70px;color:#555;line-height:1.3}}
.selw{{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;top:390px}}
.sel{{position:relative;border:3px dashed #2F80ED;padding:6px 26px}}
.nm{{font-family:"Anton";font-size:150px;color:#1E4D1E;line-height:1.05;white-space:nowrap}}
.hd{{position:absolute;width:20px;height:20px;background:#fff;border:3px solid #2F80ED}}
.hd.a{{left:-12px;top:-12px}} .hd.b{{right:-12px;top:-12px}} .hd.c{{left:-12px;bottom:-12px}} .hd.d{{right:-12px;bottom:-12px}}
.cur{{position:absolute;right:-70px;bottom:-70px;width:80px;height:80px}}
.tile{{position:absolute;border-radius:40px;box-shadow:0 24px 50px rgba(0,0,0,.18);display:flex;flex-direction:column;align-items:center;justify-content:center}}
.tile small{{font-family:"M9";font-size:34px;letter-spacing:4px;opacity:.8}} .tile b{{font-family:"Anton";font-weight:400;font-size:96px;line-height:1}}
#tf{{left:60px;top:1380px;width:440px;height:250px}} #tp{{right:60px;top:1380px;width:440px;height:250px}}
.tile.y{{background:#F5E04A;color:#1E4D1E}} .tile.gr{{background:#2E7D32;color:#fff}}
.stack{{position:absolute;left:110px;top:430px;width:860px;height:1060px}}
.card{{position:absolute;inset:0;border-radius:50px;background:#fff;box-shadow:0 30px 70px rgba(0,0,0,.22);display:flex;flex-direction:column;align-items:center;justify-content:center;direction:rtl;overflow:hidden}}
.card.c2{{background:#F5E04A}} .card.c1{{background:#1E4D1E}}
.kl{{font-family:"Aslam";font-size:100px;line-height:1.3;color:#111}} .c1 .kl,.c1 .ks{{color:#fff}}
.kn{{font-family:"Anton";font-size:420px;line-height:1;color:#E0262E;direction:ltr}} .kn span{{font-size:120px;margin-left:16px}} .kn.dk{{color:#F5E04A}}
.ks{{font-family:"Noori";font-size:84px;line-height:1.4;color:#1E4D1E}}
.map{{width:660px;height:auto;filter:drop-shadow(0 18px 24px rgba(0,0,0,.25))}}
.ct{{display:flex;flex-direction:column;align-items:center;direction:ltr;margin-top:40px}} .ct b{{font-family:"Anton";font-weight:400;font-size:110px;line-height:1;color:#111}} .ct b.r{{color:#E0262E}}
.bento .tile{{flex-direction:row;gap:20px;direction:rtl;font-family:"Aslam";font-size:68px;color:#111;background:#fff;line-height:1.3;padding-top:12px}}
.bento .tile b{{font-family:"M9";font-size:48px}}
.bento .tile i{{font-style:normal;font-family:"M9";font-size:36px;width:60px;height:60px;border-radius:50%;background:#2EBD59;color:#fff;display:flex;align-items:center;justify-content:center;margin-top:-12px}}
#tv{{position:absolute;z-index:12;border-radius:40px;left:60px;top:260px;width:960px;height:760px;overflow:hidden;padding:0;background:#000}}
#b1{{left:60px;top:1050px;width:465px;height:200px}} #b2{{left:555px;top:1050px;width:465px;height:200px;background:#F5E04A}} #b3{{left:60px;top:1280px;width:960px;height:200px;background:#1E4D1E;color:#fff}}
.call{{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;top:1520px;font-family:"M9";font-size:84px;color:#fff;background:#E0262E;border-radius:999px;padding:22px 56px;box-shadow:0 20px 44px rgba(224,38,46,.45);direction:ltr;white-space:nowrap}}
.ph{{margin-right:18px}}
#pill{{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;top:1700px;z-index:15;font-family:"M9";font-size:50px;color:#fff;background:rgba(17,17,17,.85);border-radius:999px;padding:14px 38px;direction:ltr;white-space:nowrap}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}
{grps}
{win}
<div id="pill">📞 {NUM}</div>
<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="23.88" data-track-index="4" data-volume="1"></audio>
{aud}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.set("#pill",{{opacity:0}},0);
{chr(10).join(tw)}
window.__timelines["main"]=tl;
</script></body></html>'''
open('index.html','w').write(html)
