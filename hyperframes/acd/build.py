# Alphacal-D 5 L. Looks: magenta brand reveal + numbered chips + bento window + card-stack dosage + minimal typing (styles/motion-refs 1, 2, 8)
D=32.6
M='#E0127F'; MD='#8E0E52'
V=[('a',2.5,0,1.66),('b',0.3,10.08,18.42),('b',5.5,29.1,30.7),('a',6.0,30.7,D)]
vids=''.join(f'<div class="vw" id="w{i}"><video id="v{i}" class="clip" src="assets/v/{s}.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%2}"></video></div>' for i,(s,m,a,b) in enumerate(V) if i!=1)
win='<div class="win" id="win"><video id="v1" class="clip" src="assets/v/b.mp4" muted data-start="10.08" data-duration="8.34" data-media-start="0.3" data-track-index="2"></video></div>'
G=[('g1',0,1.66,'<div class="hook"><div id="h1" class="rp">گائے بھینس کا</div><div id="h2" class="wp">دودھ بڑھانا ہے؟</div></div>'),
('g2',1.66,5.66,'<div class="bg mag"></div><div class="rays" id="rays"></div><img id="can" class="can" src="assets/img/can.png"/><div class="nm" id="nm">ALPHACAL-D</div><div class="stamp" id="st"><b>نمبر 1</b><small>کیلشیم سیرپ</small></div>'),
('g3',5.66,10.08,'<div class="bg paper"></div><div class="grid"></div><div class="ttl" id="i0">اس میں ہے</div><div class="row" id="i1"><span class="no">01</span><span class="rt">ٹرائی کیلشیم فاسفیٹ</span></div><div class="vits" id="i2"><span class="sub">+ وٹامن</span><div class="vr"><i id="va">A</i><i id="vd">D</i><i id="vb">B1</i><i id="ve">E</i></div></div>'),
('g4',10.08,18.42,'<div class="bg paper"></div><div class="grid"></div><div class="bento"><div class="tl" id="b1"><i>✓</i>فوری کیلشیم اور طاقت</div><div class="tl" id="b2"><i>✓</i>ملک فیور سے بچاؤ</div><div class="tl m" id="b3"><i>✓</i>دودھ زیادہ</div><div class="tl m" id="b4"><i>✓</i>کوالٹی بہتر</div><div class="tl" id="b5"><i>✓</i>ہڈیاں، پٹھے مضبوط</div><div class="tl" id="b6"><i>✓</i>بھوک، ہاضمہ بہتر</div></div>'),
('g5',18.42,23.86,'<div class="bg paper"></div><div class="grid"></div><div class="ttl dz">خوراک</div><div class="stack"><div class="card c3" id="k3"><div class="kl">بکری، بھیڑ</div><div class="kn">10<span>ml</span></div></div><div class="card c2" id="k2"><div class="kl">بچھڑا</div><div class="kn">20<span>ml</span></div></div><div class="card c1" id="k1"><div class="kl">گائے، بھینس</div><div class="kn">100<span>ml</span></div></div></div><div class="chip" id="once">دن میں ایک بار</div>'),
('g6',23.86,29.1,'<div class="bg paper"></div><div class="grid"></div><div class="ty"><div id="y1" class="yl">سپلیمنٹ چیزوں کو</div><div id="y2" class="yl mg">بہتر کرتا ہے</div><div id="y3" class="yl sm">الہ دین کا چراغ نہیں</div></div><div class="warn" id="y4"><b>!</b>خوراک ڈاکٹر کے مشورے کے بغیر نہ بڑھائیں</div>'),
('g7',29.1,30.7,'<div class="dim dk"></div><div class="mid"><div id="p1" class="wp sm2">اب آ گیا ہے</div><div id="p2" class="big5">5<span>لیٹر</span></div></div>'),
('g8',30.7,D,'<div class="dim"></div><div class="mid"><div id="z1" class="rp">بلک آرڈر؟</div><div id="z2" class="wp">سیدھا رابطہ کریں</div></div>')]
slam=('opacity:0,scale:1.4','opacity:1,scale:1,duration:.22,ease:"back.out(2.2)"')
up=('opacity:0,y:50','opacity:1,y:0,duration:.35,ease:"back.out(1.7)"')
pop=('opacity:0,scale:.3','opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"')
blur=('opacity:0,filter:"blur(14px)",y:20','opacity:1,filter:"blur(0px)",y:0,duration:.4,ease:"power2.out"')
IN={'h1':(0,('scale:1.06','scale:1,duration:.25')),'h2':(0,('scale:1.06','scale:1,duration:.25')),
'can':(1.7,('opacity:0,y:700,rotation:6','opacity:1,y:0,rotation:-3,duration:.6,ease:"back.out(1.3)"')),'nm':(2.0,slam),'st':(3.3,('opacity:0,scale:2.4,rotation:-30','opacity:1,scale:1,rotation:-12,duration:.3,ease:"back.out(2)"')),
'i0':(5.68,up),'i1':(5.95,('clipPath:"inset(0 0 0 100%)"','clipPath:"inset(0 0 0 0%)",duration:.35,ease:"power3.out"')),'i2':(7.5,up),
'va':(7.9,pop),'vd':(8.5,pop),'vb':(9.0,pop),'ve':(9.6,pop),
'win':(10.1,('opacity:0,y:200,rotationX:50','opacity:1,y:0,rotationX:0,duration:.5,ease:"back.out(1.3)"')),
'b1':(10.3,up),'b2':(11.64,up),'b3':(13.38,up),'b4':(14.78,up),'b5':(15.9,up),'b6':(17.16,up),
'k1':(18.45,('opacity:0,y:300,rotation:-6','opacity:1,y:0,rotation:-2,duration:.45,ease:"back.out(1.4)"')),'k2':(18.45,('opacity:0,y:300,rotation:6','opacity:1,y:0,rotation:3,duration:.45,ease:"back.out(1.4)"')),'k3':(18.45,('opacity:0,y:300,rotation:-3','opacity:1,y:0,rotation:-5,duration:.45,ease:"back.out(1.4)"')),
'once':(23.08,pop),'y1':(23.9,blur),'y2':(24.5,blur),'y3':(25.96,blur),'y4':(27.04,up),
'p1':(29.12,slam),'p2':(29.35,('opacity:0,scale:2','opacity:1,scale:1,duration:.3,ease:"back.out(2)"')),'z1':(30.72,slam),'z2':(30.9,slam)}
tw=[f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});' for k,(t,(a,b)) in IN.items()]
tw+=['tl.to("#k1",{x:-1600,rotation:-25,duration:.45,ease:"power3.in"},20.2);','tl.to("#k2",{x:1600,rotation:25,duration:.45,ease:"power3.in"},21.5);',
'tl.fromTo("#rays",{rotation:0},{rotation:40,duration:4,ease:"none"},1.66);',
'tl.fromTo("#g2 .bg",{clipPath:"circle(0% at 50% 60%)"},{clipPath:"circle(85% at 50% 60%)",duration:.35,ease:"power2.out"},1.66);',
'tl.fromTo("#g3 .bg",{clipPath:"inset(0 0 100% 0)"},{clipPath:"inset(0 0 0% 0)",duration:.25,ease:"power3.out"},5.66);',
'tl.to("#y2",{scale:1.08,duration:.15,yoyo:true,repeat:1},25.96);',
'tl.fromTo("#w0",{scale:1.25},{scale:1.05,duration:.3,ease:"power3.out"},0);','tl.to("#w0",{scale:1,duration:1.3},0.3);',
'tl.fromTo("#w2",{scale:1.15},{scale:1,duration:1.6},29.1);','tl.fromTo("#w3",{scale:1},{scale:1.1,duration:1.9},30.7);']
for i,s,e,h in G[:-1]: tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.1}},{round(e-.1,2)});')
tw.append('tl.to("#win",{opacity:0,duration:.1},18.32);')
SFX=[('imp',0,.55),('whoosh',1.64,.4),('pop',2.0,.4),('imp',3.3,.4),('whoosh',5.64,.4),('tick',5.95,.45),('pop',7.9,.35),('pop',8.5,.35),('pop',9.0,.35),('pop',9.6,.35),
('whoosh',10.06,.4),('tick',10.3,.45),('tick',11.64,.45),('tick',13.38,.45),('tick',14.78,.45),('tick',15.9,.45),('tick',17.16,.45),
('whoosh',18.4,.4),('whoosh',20.2,.4),('whoosh',21.5,.4),('ding',23.08,.35),('whoosh',23.84,.35),('pop',27.04,.35),('whoosh',29.08,.4),('imp',29.35,.45),('whoosh',30.68,.4),('ding',30.9,.35)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{t}" data-duration="1.5" data-track-index="{5+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"M9"; src:url("assets/fonts/m9.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
html,body{{margin:0;background:#111}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#111}}
.vw{{position:absolute;inset:0;overflow:hidden}} .vw video,.win video{{width:100%;height:100%;object-fit:cover}}
.grp{{position:absolute;inset:0;z-index:10;perspective:1400px}}
.bg{{position:absolute;inset:0}} .mag{{background:radial-gradient(circle at 50% 55%,#F45BAA 0%,{M} 45%,{MD} 100%)}}
.paper{{background:radial-gradient(circle at 50% 40%,#FFFFFF 0%,#FBF3F7 60%,#F1E2EA 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(142,14,82,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(142,14,82,.06) 1px,transparent 1px);background-size:90px 90px}}
.dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.1),rgba(0,0,0,.5))}} .dim.dk{{background:rgba(20,0,10,.6)}}
.rays{{position:absolute;left:-460px;top:-200px;width:2000px;height:2000px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.10) 0deg 8deg,transparent 8deg 20deg)}}
.hook,.mid{{position:absolute;left:0;right:0;top:330px;display:flex;flex-direction:column;align-items:center;gap:30px;direction:rtl}}
.mid{{top:560px}}
.rp,.wp{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45);font-family:"Aslam";line-height:1.3;padding:20px 46px 6px}}
.rp{{background:#D7162E;color:#fff;font-size:112px}} .wp{{background:#fff;color:#111;font-size:96px}} .wp.sm2{{font-size:76px}}
.can{{position:absolute;left:250px;top:640px;width:580px;filter:drop-shadow(0 40px 50px rgba(60,0,30,.5))}}
.nm{{position:absolute;left:0;right:0;top:290px;text-align:center;font-family:"Anton";font-size:200px;color:#fff;letter-spacing:3px;text-shadow:0 10px 30px rgba(80,0,40,.45)}}
.stamp{{position:absolute;left:640px;top:600px;width:330px;height:330px;border-radius:50%;background:#FFE14D;color:{MD};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 20px 40px rgba(0,0,0,.35);border:8px dashed {MD};direction:rtl}}
.stamp b{{font-family:"Aslam";font-size:104px;line-height:1.1;font-weight:400}} .stamp small{{font-family:"Noori";font-size:44px;line-height:1.3}}
.ttl{{position:absolute;left:0;right:0;top:330px;text-align:center;font-family:"Aslam";font-size:110px;color:#1a1a1a;direction:rtl}}
.row{{position:absolute;left:70px;right:70px;top:560px;height:200px;border-radius:40px;background:{M};display:flex;align-items:center;gap:30px;padding:0 40px;direction:rtl;box-shadow:0 20px 40px rgba(142,14,82,.3)}}
.no{{font-family:"Anton";font-size:110px;color:#FFE14D}} .rt{{font-family:"Aslam";font-size:84px;color:#fff;line-height:1.3;padding-top:14px;white-space:nowrap}}
.vits{{position:absolute;left:0;right:0;top:830px;display:flex;flex-direction:column;align-items:center;gap:20px}}
.sub{{font-family:"Aslam";font-size:90px;color:{MD};direction:rtl}}
.vr{{display:flex;gap:26px}} .vr i{{font-style:normal;width:165px;height:165px;border-radius:50%;background:#fff;border:10px solid {M};display:flex;align-items:center;justify-content:center;font-family:"Anton";font-size:84px;color:{MD};box-shadow:0 16px 30px rgba(142,14,82,.25)}}
.win{{position:absolute;z-index:12;left:60px;top:230px;width:960px;height:640px;border-radius:44px;overflow:hidden;box-shadow:0 30px 60px rgba(60,0,30,.35)}}
.bento{{position:absolute;left:60px;right:60px;top:900px;display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.tl{{height:160px;border-radius:32px;background:#fff;display:flex;align-items:center;justify-content:center;gap:16px;font-family:"Noori";font-size:62px;line-height:1.3;color:#1a1a1a;direction:rtl;box-shadow:0 14px 30px rgba(142,14,82,.15);padding-top:8px;white-space:nowrap}}
.tl.m{{background:{M};color:#fff}} .tl i{{font-style:normal;width:56px;height:56px;border-radius:50%;background:#27AE60;color:#fff;font-family:"M9";font-size:32px;display:flex;align-items:center;justify-content:center;flex:none}}
.ttl.dz{{top:280px;color:{MD}}}
.stack{{position:absolute;left:150px;top:560px;width:780px;height:720px}}
.card{{position:absolute;inset:0;border-radius:56px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 30px 60px rgba(0,0,0,.22)}}
.c1{{background:{M};color:#fff}} .c2{{background:#FFE14D;color:{MD}}} .c3{{background:#fff;color:{MD}}}
.kl{{font-family:"Aslam";font-size:100px;line-height:1.3;direction:rtl}} .kn{{font-family:"Anton";font-size:300px;line-height:1}} .kn span{{font-size:120px;margin-left:16px}}
.chip{{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;top:1340px;background:#1a1a1a;color:#fff;font-family:"Noori";font-size:66px;line-height:1.3;padding:14px 44px 4px;border-radius:999px;direction:rtl}}
.ty{{position:absolute;left:0;right:0;top:470px;display:flex;flex-direction:column;align-items:center;gap:10px;direction:rtl}}
.yl{{font-family:"Aslam";font-size:120px;color:#1a1a1a;line-height:1.3;white-space:nowrap}} .yl.mg{{color:{M}}} .yl.sm{{font-size:92px;color:#555;margin-top:30px}}
.warn{{position:absolute;left:70px;right:70px;top:1180px;border-radius:30px;background:#fff;border:5px solid #D7162E;display:flex;align-items:center;gap:20px;padding:22px 30px 12px;font-family:"Noori";font-size:54px;line-height:1.3;color:#1a1a1a;direction:rtl}}
.warn b{{width:70px;height:70px;border-radius:50%;background:#D7162E;color:#fff;font-family:"M9";font-size:46px;display:flex;align-items:center;justify-content:center;flex:none;margin-bottom:10px}}
.big5{{font-family:"Anton";font-size:420px;line-height:1;color:#fff;text-shadow:0 14px 40px rgba(0,0,0,.6);direction:ltr}} .big5 span{{font-family:"Aslam";font-size:170px;margin-left:24px;color:#FFE14D}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}
{grps}
{win}
<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="32.24" data-track-index="4" data-volume="1"></audio>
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
