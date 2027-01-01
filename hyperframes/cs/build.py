# Calsol-D story: a young farmer's cow gives half milk after calving; chacha spots calcium deficiency, orders Calsol-D.
# Gemini stills made to feel like camera footage: varied Ken Burns moves, cut-ins on the same still, drifting light,
# dissolves. Urdu subtitles + small English (Poppins). Honest line, wholesale close, no KT branding.
D=34.2
P='#8E1F6E'; P2='#B23A8E'; PD='#4A1240'; RED='#D4203A'
# (id, img, start, end, from-transform, to-transform, transform-origin)
S=[('a','01',0,3.14,'scale:1.32,x:0,y:40','scale:1.12,x:0,y:0','50% 35%'),
('b','02',3.14,5.8,'scale:1.1,x:60,y:0','scale:1.22,x:-40,y:-20','50% 50%'),
('c','02',5.8,9.02,'scale:1.75,x:-60,y:180','scale:1.9,x:-90,y:200','62% 30%'),
('d','03',9.02,11.22,'scale:1.35,x:120,y:160','scale:1.15,x:60,y:80','35% 35%'),
('e','04',11.22,17.26,'scale:1.08,x:0,y:0','scale:1.3,x:-70,y:60','60% 45%'),
('f','08',17.26,20.42,'scale:1.25,x:0,y:60','scale:1.08,x:0,y:0','50% 60%'),
('g','06',20.42,23.32,'scale:1.1,x:-50,y:0','scale:1.22,x:40,y:-20','50% 50%'),
('h','05',23.32,24.88,'scale:1.3,x:0,y:-60','scale:1.12,x:0,y:0','40% 70%'),
('i','07',24.88,27.16,'scale:1.08,x:60,y:0','scale:1.2,x:-50,y:0','50% 40%'),
('j','05',27.16,30.56,'scale:1.4,x:0,y:0','scale:1.5,x:0,y:0','45% 40%'),
('k','08',30.56,D,'scale:1.15,x:0,y:0','scale:1.0,x:0,y:0','50% 45%')]
X=0.35
imgs=''.join(f'<div class="ph clip" id="p{i}" data-start="{max(0,round(a-(X if k else 0),2))}" data-duration="{round(b-a+(X if k else 0)+ (X if k<len(S)-1 else 0),2)}" data-track-index="{k%2}"><img id="m{i}" src="assets/img/{im}.jpg" style="transform-origin:{o}"/></div>' for k,(i,im,a,b,f,t,o) in enumerate(S))
VIT=''.join(f'<div class="vt" id="vt{k}"><b>{t}</b></div>' for k,t in enumerate(['A','D3','E','B1','B3']))
G=[('g1',0,3.14,'''<div class="hook"><div class="wp" id="h1">گائے نے بچہ دیا، اور دودھ؟</div><div class="rp" id="h2">آدھا بھی نہیں!</div></div>'''),
('g2',3.14,5.8,'''<div class="tag" id="t1"><i class="str"></i><div class="card"><b>ٹانگوں میں جان نہیں</b><small>WEAK &amp; TIRED</small></div></div>'''),
('g3',5.8,9.02,'''<div class="qt" id="q1"><span class="qm">”</span><b>بیٹا، اسے کیلشیم کی کمی ہے</b><small>CHACHA KNEW IT AT ONCE</small></div>'''),
('g4',9.02,11.22,'''<div class="call" id="c1"><div class="ring"></div><div class="ph-ic">📞</div><div><b>ایک فون</b><small>ORDER PLACED</small></div></div>'''),
('g5',11.22,17.26,'''<div class="panel" id="pn"><div class="pk">EVERY 100 ML</div><div class="num"><b id="nm">0</b><span>mg</span></div><div class="pu">ٹرائی کیلشیم</div>
<div class="vrow">'''+VIT+'''</div></div><div class="wmt" id="wm">CALSOL<i>-D</i></div>'''),
('g6',17.26,20.42,'''<div class="ticks"><div class="tk" id="k1"><i>✓</i><div><b>ملک فیور سے بچاؤ میں مددگار</b><small>MILK FEVER SUPPORT</small></div></div>
<div class="tk" id="k2"><i>✓</i><div><b>دودھ بڑھانے میں بھی</b><small>MILK YIELD</small></div></div></div>'''),
('g7',20.42,23.32,'''<div class="eq"><div class="ch" id="e1">اچھی خوراک</div><div class="pl" id="e2">+</div><div class="ch" id="e3">صاف پانی</div><div class="pl" id="e4">+</div><div class="ch pc" id="e5">CALSOL-D</div></div>'''),
('g8',23.32,24.88,'''<div class="big" id="b1">بالٹی بھرنے لگی!</div>'''),
('g9',24.88,27.16,'''<div class="tag r" id="t2"><i class="str"></i><div class="card"><b>پورے گاؤں میں دہی!</b><small>THE WHOLE VILLAGE</small></div></div>'''),
('g10',27.16,30.56,'''<div class="dim"></div><div class="hon"><div class="hy" id="y0">یاد رہے</div><div class="h1" id="y1">سپلیمنٹ چیزوں کو</div><div class="h2" id="y2">بہتر کرتا ہے</div>
<div class="h3" id="y3"><span>الہ دین کا چراغ</span><i id="strk"></i></div><div class="h4" id="y4">نہیں</div></div>'''),
('g11',30.56,D,'''<div class="fade"></div><div class="end"><div class="wm2" id="z1">CALSOL<i>-D</i></div><div class="e2" id="z2">بڑے فارمرز اور ری سیلرز کا بھروسا</div><div class="en4" id="z3">TRUSTED BY BIG FARMERS &amp; RESELLERS</div></div>''')]
CAP=[(3.14,5.8,'اوپر سے گائے کمزور، ٹانگوں میں جان نہیں','And the cow is weak, no strength in her legs'),
(5.8,9.02,'چاچا نے دیکھا اور بولے: بیٹا، اسے کیلشیم کی کمی ہے','Chacha looked and said: son, she lacks calcium'),
(9.02,11.22,'فون اٹھایا اور منگوائی CALSOL-D','One call, and Calsol-D was on its way'),
(11.22,14.18,'ہر سو ایم ایل میں نو ہزار ملی گرام ٹرائی کیلشیم','9000 mg tricalcium in every 100 ml'),
(14.18,17.26,'ساتھ وٹامن اے، ڈی تھری، ای، بی ون اور بی تھری','Plus vitamins A, D3, E, B1 &amp; B3'),
(17.26,20.42,'ملک فیور سے بچاؤ میں مددگار، اور دودھ بڑھانے میں بھی','Helps against milk fever and supports milk yield'),
(20.42,23.32,'اچھی خوراک، صاف پانی، اور ساتھ CALSOL-D','Good feed, clean water, and Calsol-D'),
(23.32,24.88,'کچھ ہی دنوں میں بالٹی بھرنے لگی','Within days, the bucket started filling up'),
(24.88,27.16,'اور اب پورے گاؤں میں دہی بٹ رہا ہے','Now the whole village gets dahi'),
(27.16,30.56,'یاد رہے، سپلیمنٹ چیزوں کو بہتر کرتا ہے، الہ دین کا چراغ نہیں','A supplement makes things better. It is not a magic lamp.')]
caps=''.join(f'<div class="cap clip" id="q{k}" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="4"><div class="cu">{u}</div><div class="ce">{e}</div></div>' for k,(a,b,u,e) in enumerate(CAP))
up=('opacity:0,y:30','opacity:1,y:0,duration:.4,ease:"power3.out"')
blur=('opacity:0,filter:"blur(12px)",y:20','opacity:1,filter:"blur(0px)",y:0,duration:.5,ease:"power2.out"')
pop=('opacity:0,scale:.4','opacity:1,scale:1,duration:.35,ease:"back.out(2.2)"')
wipe=('clipPath:"inset(0 0 0 100%)"','clipPath:"inset(0 0 0 0%)",duration:.45,ease:"power3.out"')
mask=('opacity:0,y:60,clipPath:"inset(0 0 100% 0)"','opacity:1,y:0,clipPath:"inset(0 0 0% 0)",duration:.5,ease:"power3.out"')
swing=('rotation:-14','rotation:0,duration:1.6,ease:"elastic.out(1,0.35)"')
IN={'h1':(0,('scale:1.08','scale:1,duration:.3')),'h2':(0,('scale:1.15','scale:1,duration:.35,ease:"back.out(2)"')),
't1':(3.2,swing),'q1':(5.9,blur),'c1':(9.1,pop),'pn':(11.3,('opacity:0,y:120','opacity:1,y:0,duration:.5,ease:"power3.out"')),'wm':(11.4,mask),
'k1':(17.35,wipe),'k2':(18.95,wipe),'e1':(20.5,pop),'e2':(21.0,pop),'e3':(21.1,pop),'e4':(21.8,pop),'e5':(21.9,pop),
'b1':(23.4,('opacity:0,scale:1.6','opacity:1,scale:1,duration:.4,ease:"power4.out"')),'t2':(24.95,swing),
'y0':(27.2,up),'y1':(27.35,mask),'y2':(28.3,mask),'y3':(29.36,blur),'y4':(30.3,pop),
'z1':(30.65,mask),'z2':(31.45,wipe),'z3':(31.9,up)}
tw=[f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});' for k,(t,(a,b)) in IN.items()]
tw+=[f'tl.fromTo("#vt{k}",{{{pop[0]}}},{{{pop[1]}}},{14.5+0.5*k:.2f});' for k in range(5)]
tw+=[f'tl.fromTo("#q{k} .cu",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.25}},{a});tl.fromTo("#q{k} .ce",{{opacity:0}},{{opacity:1,duration:.3}},{a+0.12:.2f});' for k,(a,b,u,e) in enumerate(CAP)]
tw+=['const ct={v:0};tl.to(ct,{v:9000,duration:1.6,ease:"power2.out",onUpdate:()=>{document.getElementById("nm").textContent=Math.round(ct.v).toLocaleString("en-US")}},11.6);',
'tl.fromTo("#strk",{scaleX:0},{scaleX:1,duration:.35,ease:"power2.out"},30.0);',
'tl.fromTo("#c1 .ring",{scale:.6,opacity:.8},{scale:1.8,opacity:0,duration:.9,repeat:1,ease:"power1.out"},9.2);',
f'tl.fromTo(".leak",{{x:-500}},{{x:500,duration:{D},ease:"none"}},0);']
for k,(i,im,a,b,f,t,o) in enumerate(S):
    s=max(0,a-(X if k else 0)); d=b-s+(X if k<len(S)-1 else 0)
    tw.append(f'tl.fromTo("#m{i}",{{{f}}},{{{t},duration:{d:.2f},ease:"sine.inOut"}},{s:.2f});')
    if k: tw.append(f'tl.fromTo("#p{i}",{{opacity:0}},{{opacity:1,duration:{X},ease:"none"}},{s:.2f});')
for i,s,e,h in G[:-1]: tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.15}},{round(e-.15,2)});')
SFX=[('imp',0,.45),('whoosh',3.1,.25),('pop',3.2,.25),('whoosh',5.78,.25),('ding',6.0,.2),('whoosh',9.0,.25),('pop',9.1,.3),('whoosh',11.2,.25)]+[('tick',11.6+0.13*n,.22) for n in range(12)]+\
 [('pop',14.5+0.5*k,.26) for k in range(5)]+[('whoosh',17.24,.25),('tick',17.35,.35),('tick',18.95,.35),('whoosh',20.4,.25),('pop',20.5,.25),('pop',21.1,.25),('ding',21.9,.3),
 ('imp',23.4,.35),('whoosh',24.86,.25),('pop',24.95,.25),('whoosh',27.14,.25),('tick',30.0,.35),('whoosh',30.54,.3),('imp',30.65,.35),('ding',31.45,.3)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{round(s,2)}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud='<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="33.4" data-track-index="5"></audio>'
aud+=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{round(t,2)}" data-duration="1.5" data-track-index="{6+n%4}" data-volume="{vv}"></audio>' for n,(f,t,vv) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-600.ttf"); font-weight:600; }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-800.ttf"); font-weight:800; }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-500i.ttf"); font-weight:500; font-style:italic; }}
html,body{{margin:0;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.ph{{position:absolute;inset:0;overflow:hidden}} .ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.leak{{position:absolute;left:-300px;top:-200px;width:1100px;height:1500px;z-index:6;background:radial-gradient(ellipse at center,rgba(255,196,120,.55) 0%,rgba(255,140,80,.18) 40%,transparent 70%);mix-blend-mode:screen;pointer-events:none;opacity:.35}}
.vig{{position:absolute;inset:0;z-index:5;background:linear-gradient(180deg,rgba(0,0,0,.3) 0%,transparent 18%,transparent 52%,rgba(15,4,12,.7) 100%)}}
.grp{{position:absolute;inset:0;z-index:10}}
.hook{{position:absolute;left:0;right:0;top:290px;display:flex;flex-direction:column;align-items:center;gap:20px;direction:rtl}}
.wp,.rp{{width:fit-content;white-space:nowrap;border-radius:22px;font-family:"Aslam";line-height:1.3;padding:18px 44px 6px;box-shadow:0 14px 34px rgba(0,0,0,.45)}}
.wp{{background:#fff;color:#111;font-size:78px}} .rp{{background:{RED};color:#fff;font-size:120px}}
.tag{{position:absolute;left:110px;top:230px;transform-origin:50% 0;direction:rtl}} .tag.r{{left:auto;right:170px}}
.str{{display:block;width:4px;height:90px;margin:0 auto;background:linear-gradient(#ddd,#999)}}
.card{{background:#FFF8EE;border-radius:16px;padding:18px 36px 10px;box-shadow:0 18px 34px rgba(0,0,0,.4);border-top:8px solid {P};text-align:center}}
.card b{{display:block;font-family:"Aslam";font-weight:400;font-size:70px;line-height:1.3;color:{PD};white-space:nowrap}} .card small{{display:block;font-family:"Pop";font-weight:600;font-size:22px;letter-spacing:5px;color:{P2}}}
.qt{{position:absolute;left:70px;right:150px;top:300px;background:rgba(255,255,255,.95);border-radius:26px;padding:30px 40px 18px;box-shadow:0 18px 40px rgba(0,0,0,.4);direction:rtl;text-align:center}}
.qm{{position:absolute;right:26px;top:-50px;font-family:"Anton";font-size:160px;color:{P};line-height:1}} .qt b{{display:block;white-space:nowrap;font-family:"Aslam";font-weight:400;font-size:68px;line-height:1.3;color:{PD}}} .qt small{{display:block;font-family:"Pop";font-weight:600;font-size:22px;letter-spacing:5px;color:{P2};direction:ltr}}
.call{{position:absolute;left:80px;top:300px;display:flex;align-items:center;gap:24px;background:#fff;border-radius:80px;padding:16px 46px 10px 18px;box-shadow:0 16px 34px rgba(0,0,0,.4);direction:rtl}}
.ph-ic{{width:100px;height:100px;border-radius:50%;background:#22B35E;display:flex;align-items:center;justify-content:center;font-size:54px;position:relative;z-index:2}}
.ring{{position:absolute;right:18px;top:16px;width:100px;height:100px;border-radius:50%;border:6px solid #22B35E}}
.call b{{display:block;font-family:"Aslam";font-weight:400;font-size:76px;line-height:1.2;color:{PD}}} .call small{{display:block;font-family:"Pop";font-weight:600;font-size:22px;letter-spacing:5px;color:#666;direction:ltr;text-align:right}}
.panel{{position:absolute;left:70px;width:520px;top:250px;background:rgba(255,255,255,.95);border-radius:30px;padding:26px 24px 30px;text-align:center;box-shadow:0 20px 44px rgba(0,0,0,.4)}}
.pk{{font-family:"Pop";font-weight:600;font-size:24px;letter-spacing:6px;color:{P2}}}
.num b{{font-family:"Anton";font-weight:400;font-size:150px;line-height:1.05;color:{P}}} .num span{{font-family:"Pop";font-weight:800;font-size:50px;color:{RED};margin-left:6px}}
.pu{{display:inline-block;background:{P};color:#fff;font-family:"Aslam";font-size:60px;line-height:1.3;padding:12px 30px 2px;border-radius:16px}}
.vrow{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:22px;flex-wrap:nowrap}}
.vt{{width:78px;height:78px;border-radius:50%;background:linear-gradient(145deg,{P2},{PD});display:flex;align-items:center;justify-content:center;border:4px solid #fff;box-shadow:0 8px 16px rgba(74,18,64,.35)}} .vt b{{font-family:"Pop";font-weight:800;font-size:29px;color:#fff}}
.wmt{{position:absolute;left:70px;top:1010px;font-family:"Pop";font-weight:800;font-size:74px;color:#fff;letter-spacing:-2px;text-shadow:0 6px 20px rgba(0,0,0,.6)}} .wmt i,.wm2 i{{font-style:normal;color:#FFC6E6}}
.ticks{{position:absolute;left:70px;right:140px;top:260px;display:flex;flex-direction:column;gap:20px;direction:rtl}}
.tk{{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.96);border-radius:24px;padding:16px 26px 10px;box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.tk i{{flex:none;width:72px;height:72px;border-radius:50%;background:{P};color:#fff;font-style:normal;font-size:42px;display:flex;align-items:center;justify-content:center}}
.tk b{{display:block;font-family:"Aslam";font-weight:400;font-size:60px;line-height:1.3;color:{PD};white-space:nowrap}} .tk small{{display:block;font-family:"Pop";font-weight:600;font-size:20px;letter-spacing:4px;color:{P2};direction:ltr;text-align:right}}
.eq{{position:absolute;left:60px;right:140px;top:290px;display:flex;flex-direction:column;align-items:center;gap:6px;direction:rtl}}
.ch{{background:#fff;color:{PD};font-family:"Aslam";font-size:70px;line-height:1.3;padding:14px 40px 4px;border-radius:18px;box-shadow:0 12px 28px rgba(0,0,0,.4)}}
.pc{{background:{P};color:#fff;font-family:"Pop";font-weight:800;font-size:60px;line-height:1.4;padding:12px 40px;direction:ltr}}
.pl{{font-family:"Pop";font-weight:800;font-size:60px;color:#fff;text-shadow:0 4px 12px rgba(0,0,0,.6);line-height:1}}
.big{{position:absolute;left:0;right:60px;top:300px;text-align:center;font-family:"Aslam";font-size:130px;line-height:1.3;color:#fff;text-shadow:0 8px 0 {PD},0 0 30px rgba(0,0,0,.5);direction:rtl}}
.dim{{position:absolute;inset:0;background:rgba(246,238,244,.9)}}
.hon{{position:absolute;left:0;right:0;top:330px;text-align:center;direction:rtl}}
.hy{{font-family:"Noori";font-size:60px;color:{P2}}} .h1{{font-family:"Aslam";font-size:100px;line-height:1.25;color:{PD}}} .h2{{font-family:"Aslam";font-size:130px;line-height:1.25;color:{P}}}
.h3{{position:relative;display:inline-block;font-family:"Aslam";font-size:96px;line-height:1.3;color:#777;margin-top:30px}} .h3 i{{position:absolute;left:-10px;right:-10px;top:52%;height:12px;background:{RED};border-radius:6px;transform-origin:100% 50%}}
.h4{{font-family:"Aslam";font-size:110px;line-height:1.2;color:{RED}}}
.fade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(74,18,64,.9) 8%,rgba(74,18,64,.55) 30%,transparent 46%)}}
.end{{position:absolute;left:0;right:0;top:250px;text-align:center}}
.wm2{{font-family:"Pop";font-weight:800;font-size:110px;color:#fff;letter-spacing:-3px;line-height:1;text-shadow:0 8px 24px rgba(0,0,0,.5)}}
.e2{{display:inline-block;margin-top:24px;background:#fff;color:{P};font-family:"Aslam";font-size:66px;line-height:1.3;padding:14px 36px 4px;border-radius:18px;direction:rtl;white-space:nowrap}}
.en4{{font-family:"Pop";font-weight:800;font-size:24px;letter-spacing:6px;color:#fff;margin-top:16px}}
.cap{{position:absolute;left:60px;right:140px;top:1250px;z-index:12;text-align:center}}
.cu{{display:inline-block;font-family:"Noori";font-size:52px;line-height:1.55;color:#fff;background:rgba(40,6,32,.78);border-radius:18px;padding:10px 26px 2px;direction:rtl}}
.ce{{display:table;margin:10px auto 0;font-family:"Pop";font-weight:500;font-style:italic;font-size:28px;line-height:1.35;color:#fff;background:rgba(40,6,32,.62);border-radius:12px;padding:6px 18px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{imgs}<div class="vig"></div><div class="leak"></div>{grps}{caps}{aud}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(tw)}
window.__timelines["main"]=tl;
</script></body></html>'''
open('index.html','w').write(html)
