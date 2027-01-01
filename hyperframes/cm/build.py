# Calsol-D 1 L dispatch to an elite farmer in Model Town (name private). Purple product palette,
# bilingual captions (Urdu Noori + small English Poppins), kinetic typography: counter, vitamin chips, tick rows,
# redaction-bar privacy card, strike-through honest line, milking b-roll on the milk line.
D=36.6
P='#8E1F6E'; P2='#B23A8E'; PD='#4A1240'; RED='#D4203A'; LI='#F6EEF4'
def v(i,src,a,b,m): return f'<div class="vw" id="w{i}"><video id="v{i}" class="clip" src="assets/v/{src}.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%3}"></video></div>'
V=[('pack',0,2.68,3.6),('pack',2.68,4.94,6.0),('bot',14.52,17.68,1.6),('milk1',17.68,19.2,4.0),('milk2',19.2,20.72,3.0),('pack',20.72,23.6,7.5),('cows',26.48,30.12,3.5),('bot',33.42,D,2.2)]
vids=''.join(v(i,*x) for i,x in enumerate(V))
VIT=''.join(f'<div class="vt" id="vt{k}"><b>{t}</b></div>' for k,t in enumerate(['A','D3','E','B1','B3']))
LOCK='<svg viewBox="0 0 24 24" class="lock"><rect x="4" y="10" width="16" height="11" rx="2.5" fill="#fff"/><path d="M8 10V7a4 4 0 0 1 8 0v3" stroke="#fff" stroke-width="2.6" fill="none"/></svg>'
PIN='<svg viewBox="0 0 40 52" class="pin"><path d="M20 2C10 2 3 9.5 3 19c0 12 17 31 17 31s17-19 17-31C37 9.5 30 2 20 2z" fill="#D4203A"/><circle cx="20" cy="19" r="7" fill="#fff"/></svg>'
G=[('g1',0,4.94,'''<div class="hook"><div id="h1" class="pp">اتنی زبردست بوتلیں</div><div id="h2" class="wp">کس کی جا رہی ہیں؟</div><div id="h3" class="en">WHOSE BOTTLES ARE THESE?</div></div>
<div class="who" id="mz"><span class="dot"></span><b>مزمل بھائی</b><small>MUZAMMIL BHAI · PACKING</small></div>'''),
('g2',4.94,7.96,'''<div class="bg purple"></div><div class="rays"></div><img id="bt2" class="bt2" src="assets/img/bottle.png"/>
<div class="brand"><div class="wm" id="wm">CALSOL<i>-D</i></div><div class="tagp" id="tp">کیلشیم <span>+</span> وٹامنز</div><div class="en2" id="e2">CALCIUM + VITAMINS · 1 LITRE</div></div>'''),
('g3',7.96,14.52,'''<div class="bg lilac"></div><div class="grid"></div><img id="bt3" class="bt3" src="assets/img/bottle.png"/>
<div class="cnt"><div class="k" id="k0">EVERY 100 ML</div><div class="num"><b id="nm">0</b><span>mg</span></div><div class="ur" id="k1">ٹرائی کیلشیم</div></div>
<div class="vits"><div class="vh" id="vh">VITAMINS</div><div class="vrow">'''+VIT+'''</div></div>'''),
('g4',14.52,17.68,'''<div class="ticks"><div class="tk" id="t1"><i>✓</i><div><b>ملک فیور سے بچاؤ</b><small>MILK FEVER SUPPORT</small></div></div>
<div class="tk" id="t2"><i>✓</i><div><b>فوری کیلشیم اور طاقت</b><small>INSTANT CALCIUM &amp; STRENGTH</small></div></div></div>'''),
('g5',17.68,20.72,'''<div class="milk"><div class="mw" id="m1"><b>دودھ</b><span class="up">▲</span></div><div class="en3" id="m2">MILK YIELD</div>
<div class="mw2" id="m3">گابھن ہونے میں مددگار</div><div class="en3" id="m4">SUPPORTS CONCEPTION</div></div>'''),
('g6',20.72,23.6,f'''<div class="loc" id="lc">{PIN}<div><b>ماڈل ٹاؤن</b><small>MODEL TOWN</small></div></div><div class="elite" id="el">ELITE CLASS FARMER</div>'''),
('g7',23.6,26.48,f'''<div class="bg lilac"></div><div class="grid"></div>
<div class="pv" id="pv"><div class="pl">CUSTOMER</div><div class="nmrow"><span class="fake">Haji ••••• Sahab</span><i class="bar" id="bar"></i></div>
<div class="pl">DESTINATION</div><div class="nmrow2">Model Town</div></div>
<div class="lockc" id="lk">{LOCK}</div><div class="pvt"><div class="ur2" id="pt1">نام نہیں بتائیں گے</div><div class="en4" id="pt2">PRIVACY FIRST. ALWAYS.</div></div>'''),
('g8',26.48,30.12,'''<div class="cows"><div class="c45" id="c1"><b>4–5</b><span>گائیں</span></div><div class="en3" id="c2">ONLY 4–5 COWS</div>
<div class="best" id="c3">شوق ایسا: <b>صرف بہترین</b></div><div class="en3" id="c4">BUT NOTHING LESS THAN THE BEST</div></div>'''),
('g9',30.12,33.42,'''<div class="bg lilac"></div><div class="grid"></div><div class="hon"><div class="hy" id="y0">یاد رہے</div><div class="h1" id="y1">سپلیمنٹ چیزوں کو</div><div class="h2" id="y2">بہتر کرتا ہے</div>
<div class="h3" id="y3"><span>الہ دین کا چراغ</span><i id="strk"></i></div><div class="h4" id="y4">نہیں</div><div class="en4 dk" id="y5">BETTER, NOT MAGIC.</div></div>'''),
('g10',33.42,D,'''<div class="fade"></div><div class="end"><div class="e1" id="e1">چھوٹا فارم ہو یا بڑا</div><div class="e2" id="e2b">بھروسا ایک جیسا</div><div class="en4" id="e3">SMALL FARM OR BIG · SAME TRUST</div><div class="wm2" id="e4">CALSOL<i>-D</i></div></div>''')]
CAP=[(4.94,7.96,'یہ ہے CALSOL-D، کیلشیم اور وٹامنز کی زبردست بوتل','This is Calsol-D, a power bottle of calcium &amp; vitamins'),
(7.96,11.02,'ہر سو ایم ایل میں نو ہزار ملی گرام ٹرائی کیلشیم','9000 mg tricalcium in every 100 ml'),
(11.02,14.52,'ساتھ وٹامن اے، ڈی تھری، ای، بی ون اور بی تھری','Plus vitamins A, D3, E, B1 &amp; B3'),
(14.52,17.68,'ملک فیور سے بچاؤ میں مددگار، فوری کیلشیم اور طاقت','Helps against milk fever · instant calcium &amp; strength'),
(17.68,20.72,'دودھ بڑھانے میں بھی کام آتی ہے، اور گابھن ہونے میں بھی مددگار','Supports milk yield and conception'),
(20.72,23.6,'یہ جا رہی ہیں ماڈل ٹاؤن، ایک ایلیٹ کلاس فارمر کے پاس','Heading to Model Town, to an elite-class farmer'),
(23.6,26.48,'نام نہیں بتائیں گے، ہم کسٹمر کی پرائیویسی کا پورا خیال رکھتے ہیں','No names. We respect our customers’ privacy.'),
(26.48,30.12,'گائیں صرف چار پانچ ہیں، لیکن شوق ایسا کہ ہر چیز بہترین چاہیے','Only 4–5 cows, but only the best will do'),
(30.12,33.42,'یاد رہے، سپلیمنٹ چیزوں کو بہتر کرتا ہے، الہ دین کا چراغ نہیں','A supplement makes things better. It is not a magic lamp.')]
caps=''.join(f'<div class="cap clip" id="q{k}" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="4"><div class="cu">{u}</div><div class="ce">{e}</div></div>' for k,(a,b,u,e) in enumerate(CAP))
up=('opacity:0,y:30','opacity:1,y:0,duration:.4,ease:"power3.out"')
blur=('opacity:0,filter:"blur(12px)",y:20','opacity:1,filter:"blur(0px)",y:0,duration:.5,ease:"power2.out"')
pop=('opacity:0,scale:.4','opacity:1,scale:1,duration:.35,ease:"back.out(2.2)"')
wipe=('clipPath:"inset(0 100% 0 0)"','clipPath:"inset(0 0% 0 0)",duration:.45,ease:"power3.out"')
mask=('opacity:0,y:60,clipPath:"inset(0 0 100% 0)"','opacity:1,y:0,clipPath:"inset(0 0 0% 0)",duration:.5,ease:"power3.out"')
IN={'h1':(0,('scale:1.06','scale:1,duration:.25')),'h2':(0,('scale:1.06','scale:1,duration:.25')),'h3':(0,('scale:1.06','scale:1,duration:.25')),
'mz':(2.72,('opacity:0,x:-80','opacity:1,x:0,duration:.45,ease:"power3.out"')),
'bt2':(4.96,('opacity:0,y:300,rotation:6','opacity:1,y:0,rotation:-4,duration:.7,ease:"power3.out"')),'wm':(5.1,mask),'tp':(5.7,wipe),'e2':(6.1,up),
'bt3':(7.98,('opacity:0,x:-200','opacity:1,x:0,duration:.5,ease:"power3.out"')),'k0':(8.1,up),'k1':(9.3,blur),'vh':(11.0,up),
't1':(14.6,wipe),'t2':(16.2,wipe),'m1':(17.75,mask),'m2':(18.1,up),'m3':(19.25,blur),'m4':(19.6,up),
'lc':(20.8,('opacity:0,y:40,scale:.9','opacity:1,y:0,scale:1,duration:.45,ease:"back.out(1.8)"')),'el':(21.5,('opacity:0,scaleX:1.4','opacity:1,scaleX:1,duration:.7,ease:"power2.out"')),
'pv':(23.65,('opacity:0,y:60,rotation:-3','opacity:1,y:0,rotation:-2,duration:.5,ease:"power3.out"')),'lk':(24.8,pop),'pt1':(24.3,blur),'pt2':(24.9,up),
'c1':(26.55,mask),'c2':(26.9,up),'c3':(28.0,blur),'c4':(28.4,up),
'y0':(30.15,up),'y1':(30.3,mask),'y2':(30.8,mask),'y3':(32.3,blur),'y4':(33.0,pop),'y5':(33.1,up),
'e1':(33.5,blur),'e2b':(34.4,wipe),'e3':(34.8,up),'e4':(35.1,mask)}
tw=[f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});' for k,(t,(a,b)) in IN.items()]
tw+=[f'tl.fromTo("#vt{k}",{{{pop[0]}}},{{{pop[1]}}},{11.3+0.55*k:.2f});' for k in range(5)]
tw+=[f'tl.fromTo("#q{k} .cu",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.25}},{a});tl.fromTo("#q{k} .ce",{{opacity:0}},{{opacity:.92,duration:.3}},{a+0.12:.2f});' for k,(a,b,u,e) in enumerate(CAP)]
tw+=['const ct={v:0};tl.to(ct,{v:9000,duration:1.5,ease:"power2.out",onUpdate:()=>{document.getElementById("nm").textContent=Math.round(ct.v).toLocaleString("en-US")}},8.2);',
'tl.fromTo("#bar",{scaleX:0},{scaleX:1,duration:.5,ease:"power3.inOut"},24.0);','tl.fromTo("#strk",{scaleX:0},{scaleX:1,duration:.35,ease:"power2.out"},32.8);',
'tl.fromTo("#g2 .rays",{rotation:0},{rotation:25,duration:3,ease:"none"},4.94);','tl.fromTo("#g2 .bg",{opacity:0},{opacity:1,duration:.25},4.94);',
'tl.fromTo("#bt2",{y:0},{y:-14,duration:1.2,yoyo:true,repeat:1,ease:"sine.inOut"},5.7);']
for i,(s,a,b,m) in enumerate(V):
    tw.append(f'tl.fromTo("#v{i}",{{scale:1.1}},{{scale:1.0,duration:{min(b-a,3):.2f},ease:"power2.out"}},{a});')
for i,s,e,h in G[:-1]: tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.15}},{round(e-.15,2)});')
tw.append('tl.to("#h1,#h2,#h3",{opacity:0,duration:.2},2.6);')
SFX=[('imp',0,.45),('pop',2.72,.3),('whoosh',4.92,.3),('imp',5.1,.3),('whoosh',7.94,.25)]+[('tick',8.2+0.12*i,.25) for i in range(12)]+[('ding',9.3,.25)]+[('pop',11.3+0.55*k,.28) for k in range(5)]+\
 [('whoosh',14.5,.25),('tick',14.6,.35),('tick',16.2,.35),('whoosh',17.66,.25),('pop',19.25,.25),('whoosh',20.7,.25),('pop',20.8,.3),('whoosh',23.58,.25),('tick',24.0,.35),('ding',24.8,.25),
  ('whoosh',26.46,.25),('imp',26.55,.3),('whoosh',30.1,.25),('tick',32.8,.35),('whoosh',33.4,.25),('ding',34.4,.3)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{round(s,2)}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud='<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="35.6" data-track-index="5"></audio>'
aud+=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{round(t,2)}" data-duration="1.5" data-track-index="{6+n%4}" data-volume="{vv}"></audio>' for n,(f,t,vv) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-400.ttf"); font-weight:400; }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-600.ttf"); font-weight:600; }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-800.ttf"); font-weight:800; }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-500i.ttf"); font-weight:500; font-style:italic; }}
html,body{{margin:0;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.vw{{position:absolute;inset:0;overflow:hidden}} .vw video{{width:100%;height:100%;object-fit:cover}}
.vig{{position:absolute;inset:0;z-index:5;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,transparent 20%,transparent 55%,rgba(20,0,15,.72) 100%)}}
.grp{{position:absolute;inset:0;z-index:10}}
.bg{{position:absolute;inset:0}} .purple{{background:radial-gradient(circle at 40% 40%,{P2} 0%,{P} 45%,{PD} 100%)}}
.lilac{{background:radial-gradient(ellipse at 50% 40%,#FFFFFF 0%,{LI} 60%,#E6D6E1 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(142,31,110,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(142,31,110,.07) 1px,transparent 1px);background-size:60px 60px}}
.rays{{position:absolute;left:-460px;top:-300px;width:2000px;height:2000px;background:repeating-conic-gradient(rgba(255,255,255,.06) 0 8deg,transparent 8deg 20deg);border-radius:50%}}
.hook{{position:absolute;left:0;right:0;top:300px;display:flex;flex-direction:column;align-items:center;gap:22px;direction:rtl}}
.pp,.wp{{width:fit-content;white-space:nowrap;border-radius:22px;font-family:"Aslam";line-height:1.3;padding:18px 44px 6px;box-shadow:0 14px 34px rgba(0,0,0,.45)}}
.pp{{background:{P};color:#fff;font-size:96px}} .wp{{background:#fff;color:{P};font-size:84px}}
.en{{direction:ltr;font-family:"Pop";font-weight:800;font-size:34px;letter-spacing:8px;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.7)}}
.who{{position:absolute;left:70px;top:330px;display:flex;align-items:center;gap:18px;background:#fff;border-radius:60px;padding:14px 34px 10px 22px;box-shadow:0 14px 30px rgba(0,0,0,.4);direction:rtl}}
.who b{{font-family:"Aslam";font-weight:400;font-size:64px;color:{P};line-height:1.2}} .who small{{font-family:"Pop";font-weight:600;font-size:22px;letter-spacing:3px;color:#555;direction:ltr}}
.dot{{width:22px;height:22px;border-radius:50%;background:{RED};box-shadow:0 0 0 6px rgba(212,32,58,.25)}}
.bt2{{position:absolute;left:90px;top:250px;height:1050px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.5))}}
.brand{{position:absolute;left:450px;right:120px;top:520px;text-align:left}}
.wm{{white-space:nowrap;font-family:"Pop";font-weight:800;font-size:96px;line-height:1;color:#fff;letter-spacing:-3px}} .wm i{{font-style:normal;color:#FFC6E6}}
.tagp{{white-space:nowrap;display:inline-block;margin-top:34px;background:#fff;color:{P};font-family:"Aslam";font-size:70px;line-height:1.3;padding:14px 34px 4px;border-radius:18px;direction:rtl}} .tagp span{{color:{RED}}}
.en2{{margin-top:26px;font-family:"Pop";font-weight:600;font-size:22px;letter-spacing:3px;white-space:nowrap;color:#F8D9EC}}
.bt3{{position:absolute;left:60px;top:260px;height:900px;filter:drop-shadow(0 30px 30px rgba(74,18,64,.35))}}
.cnt{{position:absolute;left:380px;right:110px;top:270px;text-align:center}}
.cnt .k{{font-family:"Pop";font-weight:600;font-size:28px;letter-spacing:6px;color:{P2}}}
.num b{{font-family:"Anton";font-weight:400;font-size:230px;line-height:1.05;color:{P}}} .num span{{font-family:"Pop";font-weight:800;font-size:70px;color:{RED};margin-left:8px}}
.cnt .ur{{display:inline-block;background:{P};color:#fff;font-family:"Aslam";font-size:72px;line-height:1.3;padding:14px 34px 4px;border-radius:18px;margin-top:8px}}
.vits{{position:absolute;left:380px;right:100px;top:780px;text-align:center}} .vh{{font-family:"Pop";font-weight:800;font-size:30px;letter-spacing:10px;color:{PD};margin-bottom:22px}}
.vrow{{display:flex;flex-wrap:wrap;gap:18px;justify-content:center}}
.vt{{width:132px;height:132px;border-radius:50%;background:linear-gradient(145deg,{P2},{PD});display:flex;align-items:center;justify-content:center;box-shadow:0 14px 26px rgba(74,18,64,.35);border:5px solid #fff}}
.vt b{{font-family:"Pop";font-weight:800;font-size:56px;color:#fff}}
.ticks{{position:absolute;left:70px;right:140px;top:290px;display:flex;flex-direction:column;gap:22px;direction:rtl}}
.tk{{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.95);border-radius:24px;padding:18px 28px 12px;box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.tk i{{flex:none;width:76px;height:76px;border-radius:50%;background:{P};color:#fff;font-style:normal;font-size:46px;display:flex;align-items:center;justify-content:center}}
.tk b{{display:block;font-family:"Aslam";font-weight:400;font-size:66px;line-height:1.3;color:{PD}}} .tk small{{display:block;font-family:"Pop";font-weight:600;font-size:22px;letter-spacing:4px;color:{P2};direction:ltr;text-align:right}}
.milk{{position:absolute;left:0;right:0;top:300px;text-align:center;direction:rtl}}
.mw b{{font-family:"Aslam";font-weight:400;font-size:190px;line-height:1.2;color:#fff;text-shadow:0 8px 0 {PD},0 0 30px rgba(0,0,0,.5)}} .mw .up{{font-family:"Pop";font-size:90px;color:#FFC6E6;margin-right:16px;vertical-align:40px}}
.en3{{direction:ltr;font-family:"Pop";font-weight:800;font-size:32px;letter-spacing:9px;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.7);margin:4px 0 20px}}
.mw2{{display:inline-block;background:{P};color:#fff;font-family:"Aslam";font-size:74px;line-height:1.3;padding:14px 36px 4px;border-radius:18px;margin-top:40px}}
.loc{{position:absolute;left:60px;top:320px;display:flex;align-items:center;gap:20px;background:#fff;border-radius:28px;padding:18px 36px 12px 24px;box-shadow:0 16px 34px rgba(0,0,0,.4);direction:rtl}}
.pin{{width:64px;height:84px}} .loc b{{display:block;font-family:"Aslam";font-weight:400;font-size:80px;line-height:1.2;color:{P}}} .loc small{{display:block;font-family:"Pop";font-weight:600;font-size:24px;letter-spacing:6px;color:#666;direction:ltr;text-align:right}}
.elite{{position:absolute;left:60px;top:560px;font-family:"Pop";font-weight:800;font-size:56px;letter-spacing:6px;color:#fff;background:linear-gradient(90deg,{P},{P2});padding:12px 30px;border-radius:14px;transform-origin:0 50%;box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.pv{{position:absolute;left:150px;right:190px;top:360px;background:#fff;border-radius:30px;padding:40px 46px;box-shadow:0 30px 60px rgba(74,18,64,.25);border:2px solid #EBD9E6}}
.pl{{font-family:"Pop";font-weight:600;font-size:24px;letter-spacing:6px;color:#999;margin-bottom:6px}}
.nmrow{{position:relative;font-family:"Pop";font-weight:800;font-size:60px;color:#222;margin-bottom:30px;width:fit-content}} .bar{{position:absolute;left:-10px;right:-10px;top:8px;bottom:4px;background:{PD};border-radius:8px;transform-origin:0 50%}}
.nmrow2{{font-family:"Pop";font-weight:800;font-size:60px;color:{P}}}
.lockc{{position:absolute;left:820px;top:310px;width:130px;height:130px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center;box-shadow:0 14px 30px rgba(212,32,58,.4)}} .lock{{width:66px;height:66px}}
.pvt{{position:absolute;left:0;right:0;top:860px;text-align:center}}
.ur2{{display:inline-block;font-family:"Aslam";font-size:100px;line-height:1.3;color:{P};direction:rtl}}
.en4{{direction:ltr;font-family:"Pop";font-weight:800;font-size:30px;letter-spacing:8px;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.6);margin-top:10px}} .pvt .en4,.en4.dk{{color:{PD};text-shadow:none}}
.cows{{position:absolute;left:0;right:0;top:290px;text-align:center;direction:rtl}}
.c45 b{{display:inline-block;direction:ltr;unicode-bidi:isolate;font-family:"Anton";font-weight:400;font-size:210px;line-height:1;color:#fff;text-shadow:0 8px 0 {PD},0 0 30px rgba(0,0,0,.5)}} .c45 span{{font-family:"Aslam";font-size:110px;color:#fff;margin-right:20px;text-shadow:0 6px 0 {PD}}}
.best{{display:inline-block;background:#fff;color:{PD};font-family:"Aslam";font-size:72px;line-height:1.3;padding:14px 36px 4px;border-radius:18px;margin-top:40px}} .best b{{color:{P};font-weight:400}}
.hon{{position:absolute;left:0;right:0;top:330px;text-align:center;direction:rtl}}
.hy{{font-family:"Noori";font-size:60px;color:{P2}}} .h1{{font-family:"Aslam";font-size:100px;line-height:1.25;color:{PD}}} .h2{{font-family:"Aslam";font-size:130px;line-height:1.25;color:{P}}}
.h3{{position:relative;display:inline-block;font-family:"Aslam";font-size:96px;line-height:1.3;color:#777;margin-top:30px}} .h3 i{{position:absolute;left:-10px;right:-10px;top:52%;height:12px;background:{RED};border-radius:6px;transform-origin:100% 50%}}
.h4{{font-family:"Aslam";font-size:110px;line-height:1.2;color:{RED}}}
.fade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(74,18,64,.1) 20%,rgba(74,18,64,.85) 70%)}}
.end{{position:absolute;left:0;right:0;top:760px;text-align:center;direction:rtl}}
.e1{{font-family:"Aslam";font-size:96px;line-height:1.3;color:#fff;text-shadow:0 6px 0 {PD}}}
.e2{{display:inline-block;background:#fff;color:{P};font-family:"Aslam";font-size:96px;line-height:1.3;padding:16px 44px 4px;border-radius:22px;margin-top:20px;box-shadow:0 16px 36px rgba(0,0,0,.4)}}
.wm2{{font-family:"Pop";font-weight:800;font-size:80px;color:#fff;letter-spacing:-2px;margin-top:20px;direction:ltr}} .wm2 i{{font-style:normal;color:#FFC6E6}}
.cap{{position:absolute;left:60px;right:140px;top:1250px;z-index:12;text-align:center}}
.cu{{display:inline-block;font-family:"Noori";font-size:52px;line-height:1.55;color:#fff;background:rgba(40,6,32,.78);border-radius:18px;padding:10px 26px 2px;direction:rtl}}
.ce{{display:table;margin:10px auto 0;font-family:"Pop";font-weight:500;font-style:italic;font-size:28px;line-height:1.35;color:#fff;background:rgba(40,6,32,.62);border-radius:12px;padding:6px 18px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}<div class="vig"></div>{grps}{caps}{aud}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(tw)}
window.__timelines["main"]=tl;
</script></body></html>'''
open('index.html','w').write(html)
