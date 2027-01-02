# Gulzar Textile dispatch (Huzaifa Gulzar sahab): 8 Heavy Gold pouches + Coppraid copper capsules + Buttery Milk.
# Editorial kinetic typography: each product on its own colour canvas (pack colours), counter, shimmer sweep,
# word slams for Muzammil bhai, strike-through honest line. Urdu Aslam/Noori + English Poppins. No KT branding added.
D=31.6
NV='#14245E'; GO='#F5C518'; RED='#D7232E'; CG='#1E9A3A'; CY='#F2D21B'; BR='#D7232E'; BG2='#1E8A3A'; CR='#FFF8EC'
def v(i,a,b,m): return f'<div class="vw"><video id="v{i}" class="clip" src="assets/v/clip.mp4" muted data-start="{a}" data-duration="{round(b-a,2)}" data-media-start="{m}" data-track-index="{i%2}"></video></div>'
V=[(0,3.08,.8),(3.08,5.4,11),(14.28,19.3,6.0),(19.3,21.96,12),(27.4,D,18.4)]
vids=''.join(v(i,*x) for i,x in enumerate(V))
CH=''.join(f'<span class="chp" id="ch{k}">{t}</span>' for k,t in enumerate(['BYPASS FAT','YEAST','VITAMINS','MINERALS','D.C.P']))
G=[('g1',0,3.08,f'''<div class="hook"><div class="wp" id="h1">اتنے سارے ہیوی گولڈ کے پاؤچ…</div><div class="rp" id="h2">یہ مال کس کا؟</div><div class="enh" id="h3">WHOSE ORDER IS THIS?</div></div>'''),
('g2',3.08,5.4,f'''<div class="cust" id="cu"><div class="ck">ORDER FOR</div><div class="cn" id="cn">حذیفہ گلزار صاحب</div><div class="cr"></div><div class="cc" id="cc">GULZAR TEXTILE</div></div>'''),
('g3',5.4,9.18,f'''<div class="bg hgbg"></div><div class="rays"></div><img class="pp" id="pp" src="assets/img/hg.png"/>
<div class="hgt"><div class="big8"><b id="n8">0</b><span>×</span></div><div class="k1" id="k1">POUCHES</div><div class="ur1" id="u1">ہیوی گولڈ</div><div class="ur2" id="u2">طاقت اور تندرستی کا<br/>مکمل پیکج</div></div><div class="chips">{CH}</div>'''),
('g4',9.18,12.2,'''<div class="bg cpbg"></div><div class="cstripe"></div><img class="jar" id="jr" src="assets/img/jar.png"/>
<div class="cpt"><div class="k2" id="k2">COPPER CAPSULES</div><div class="ur3" id="u3">کاپر کیپسول</div><div class="shine" id="u4">کھال پر چمک</div><div class="k3" id="k3">SHINE THAT STOPS EYES</div></div><div class="spark s1">✦</div><div class="spark s2">✦</div><div class="spark s3">✦</div>'''),
('g5',12.2,14.28,'''<div class="bg bmbg"></div><img class="bmb" id="bb" src="assets/img/bm.png"/>
<div class="bmt"><div class="ur4" id="u5">بٹر ملک</div><div class="wt" id="u6"><span>وزن</span><i>▲</i></div><div class="k4" id="k4">FAST WEIGHT GAIN MILK</div></div>'''),
('g6',14.28,19.3,'''<div class="mz" id="mz"><div class="mk">THE MAN BEHIND EVERY ORDER</div><div class="mn">مزمل بھائی</div></div>
<div class="steps"><div class="st" id="s1"><i>1</i><b>پیکنگ</b></div><div class="ar" id="a1">←</div><div class="st" id="s2"><i>2</i><b>چیکنگ</b></div><div class="ar" id="a2">←</div><div class="st" id="s3"><i>3</i><b>ڈسپیچ</b></div></div>'''),
('g7',19.3,21.96,'''<div class="slam"><div class="sw" id="w1"><b>محنتی</b><small>HARDWORKING</small></div><div class="sw" id="w2"><b>مخلص</b><small>SINCERE</small></div><div class="sw hl" id="w3"><b>وفادار</b><small>LOYAL</small></div></div>'''),
('g8',21.96,27.4,'''<div class="bg cream"></div><div class="hon"><div class="hy" id="y0">یاد رہے</div><div class="y1" id="y1">سپلیمنٹ چیزوں کو</div><div class="y2" id="y2">بہتر کرتا ہے</div>
<div class="y3" id="y3"><span>الہ دین کا چراغ</span><i id="strk"></i></div><div class="y4" id="y4">نہیں</div><div class="y5" id="y5">اچھی خوراک اور دیکھ بھال کے ساتھ</div><div class="ke" id="y6">BETTER, NOT MAGIC.</div></div>'''),
('g9',27.4,D,'''<div class="fade"></div><div class="end"><div class="e1" id="e1">تھوک میں مال، ایک جیسا معیار</div><div class="e2" id="e2">بڑے فارمرز اور ری سیلرز کا بھروسا</div><div class="e3" id="e3">WHOLESALE · SAME QUALITY · EVERY TIME</div>
<div class="trio" id="e4"><img src="assets/img/hg.png"/><img src="assets/img/jar.png"/><img src="assets/img/bm.png"/></div></div>''')]
CAP=[(3.08,5.4,'گلزار ٹیکسٹائل والے حذیفہ گلزار صاحب کا!','For Huzaifa Gulzar sahab of Gulzar Textile!'),
(5.4,9.18,'ہیوی گولڈ کے پورے آٹھ پاؤچ، طاقت اور تندرستی کا مکمل پیکج','8 pouches of Heavy Gold: strength &amp; health in one pack'),
(9.18,12.2,'ساتھ میں کاپر کیپسول، کھال پر ایسی چمک کہ دیکھنے والا رک جائے','Plus copper capsules for a coat that turns heads'),
(12.2,14.28,'اور بٹر ملک، تیزی سے وزن بڑھانے والا دودھ','And Buttery Milk for fast weight gain'),
(14.28,19.3,'پیکنگ سے ڈسپیچ تک، ہر آرڈر ایسے سنبھالتے ہیں جیسے اپنا ہو','From packing to dispatch, every order handled like his own'),
(19.3,21.96,'محنتی، مخلص، اور اپنے کام سے پورے وفادار','Hardworking, sincere and loyal to his work'),
(21.96,27.4,'سپلیمنٹ چیزوں کو بہتر کرتا ہے، الہ دین کا چراغ نہیں','A supplement makes things better. It is not a magic lamp.'),
(27.4,D,'بڑے فارمرز اور ری سیلرز کا بھروسا','Trusted by big farmers and resellers')]
caps=''.join(f'<div class="cap clip" id="q{k}" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="4"><div class="cu">{u}</div><div class="ce">{e}</div></div>' for k,(a,b,u,e) in enumerate(CAP))
up=('opacity:0,y:30','opacity:1,y:0,duration:.4,ease:"power3.out"')
blur=('opacity:0,filter:"blur(14px)",y:20','opacity:1,filter:"blur(0px)",y:0,duration:.5,ease:"power2.out"')
pop=('opacity:0,scale:.4','opacity:1,scale:1,duration:.35,ease:"back.out(2.2)"')
wipe=('clipPath:"inset(0 0 0 100%)"','clipPath:"inset(0 0 0 0%)",duration:.45,ease:"power3.out"')
mask=('opacity:0,y:70,clipPath:"inset(0 0 100% 0)"','opacity:1,y:0,clipPath:"inset(0 0 0% 0)",duration:.5,ease:"power3.out"')
slam=('opacity:0,scale:2.2','opacity:1,scale:1,duration:.3,ease:"power4.out"')
IN={'h1':(0,('scale:1.06','scale:1,duration:.25')),'h2':(0,('scale:1.18','scale:1,duration:.35,ease:"back.out(2)"')),'h3':(0,('scale:1.06','scale:1,duration:.25')),
'cu':(3.1,('opacity:0,x:-120','opacity:1,x:0,duration:.45,ease:"power3.out"')),'cn':(3.3,mask),'cc':(3.9,wipe),
'pp':(5.42,('opacity:0,y:260,rotation:8','opacity:1,y:0,rotation:-5,duration:.6,ease:"power3.out"')),'k1':(5.9,up),'u1':(5.7,mask),'u2':(7.1,blur),
'jr':(9.2,('opacity:0,scale:.6,rotation:-10','opacity:1,scale:1,rotation:4,duration:.55,ease:"back.out(1.7)"')),'k2':(9.3,up),'u3':(9.35,mask),'u4':(10.3,blur),'k3':(10.8,up),
'bb':(12.22,('opacity:0,x:300','opacity:1,x:0,duration:.45,ease:"power3.out"')),'u5':(12.3,mask),'u6':(12.9,pop),'k4':(13.3,up),
'mz':(14.35,('opacity:0,x:-100','opacity:1,x:0,duration:.45,ease:"power3.out"')),'s1':(16.0,pop),'a1':(16.5,up),'s2':(17.0,pop),'a2':(17.5,up),'s3':(18.0,pop),
'w1':(19.35,slam),'w2':(20.05,slam),'w3':(20.75,slam),
'y0':(22.0,up),'y1':(22.15,mask),'y2':(23.0,mask),'y3':(24.1,blur),'y4':(24.75,pop),'y5':(25.2,blur),'y6':(26.0,up),
'e1':(27.5,blur),'e2':(28.8,wipe),'e3':(29.3,up),'e4':(29.6,('opacity:0,y:80','opacity:1,y:0,duration:.5,ease:"power3.out"'))}
tw=[f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});' for k,(t,(a,b)) in IN.items()]
tw+=[f'tl.fromTo("#ch{k}",{{{pop[0]}}},{{{pop[1]}}},{7.3+0.3*k:.2f});' for k in range(5)]
tw+=[f'tl.fromTo("#q{k} .cu",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.25}},{a});tl.fromTo("#q{k} .ce",{{opacity:0}},{{opacity:1,duration:.3}},{a+0.12:.2f});' for k,(a,b,u,e) in enumerate(CAP)]
tw+=['const c8={v:0};tl.to(c8,{v:8,duration:1.1,ease:"power2.out",onUpdate:()=>{document.getElementById("n8").textContent=Math.round(c8.v)}},5.6);',
'tl.fromTo("#strk",{scaleX:0},{scaleX:1,duration:.35,ease:"power2.out"},24.5);',
'tl.fromTo("#g3 .rays",{rotation:0},{rotation:20,duration:3.8,ease:"none"},5.4);',
'tl.fromTo("#u4",{backgroundPosition:"200% 0"},{backgroundPosition:"-100% 0",duration:1.4,ease:"power1.inOut"},10.5);',
'tl.fromTo("#g4 .spark",{opacity:0,scale:0},{opacity:1,scale:1,duration:.3,stagger:.2,ease:"back.out(3)",yoyo:true,repeat:1},10.4);',
'tl.fromTo("#pp",{y:0},{y:-16,duration:1.2,yoyo:true,repeat:1,ease:"sine.inOut"},6.1);',
'tl.fromTo("#w3 b",{backgroundSize:"0% 100%"},{backgroundSize:"100% 100%",duration:.35,ease:"power3.out"},20.95);']
for i,(a,b,m) in enumerate(V): tw.append(f'tl.fromTo("#v{i}",{{scale:1.12}},{{scale:1.0,duration:{min(b-a,3):.2f},ease:"power2.out"}},{a});')
for i,s,e,h in G[:-1]: tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.15}},{round(e-.15,2)});')
BARS=[5.4,9.18,12.2,21.96]
bars=''.join(f'<div class="cb clip" id="cb{k}" data-start="{round(t-.2,2)}" data-duration=".45" data-track-index="8"><i style="background:{c1}"></i><i style="background:{c2}"></i><i style="background:{c3}"></i></div>' for k,(t,(c1,c2,c3)) in enumerate(zip(BARS,[(NV,GO,'#fff'),(CG,CY,'#fff'),(BR,BG2,'#fff'),(CR,NV,GO)])))
tw+=[f'tl.fromTo("#cb{k} i",{{xPercent:-105}},{{xPercent:105,duration:.45,stagger:.05,ease:"power3.inOut"}},{t-.2:.2f});' for k,t in enumerate(BARS)]
SFX=[('imp',0,.45),('whoosh',3.06,.25),('pop',3.3,.25),('whoosh',5.2,.3),('imp',5.45,.3)]+[('tick',5.6+0.13*i,.25) for i in range(8)]+[('pop',7.3+0.3*k,.22) for k in range(5)]+\
 [('whoosh',8.98,.3),('pop',9.25,.28),('ding',10.5,.25),('whoosh',12.0,.3),('pop',12.9,.28),('whoosh',14.26,.25),('tick',16.0,.3),('tick',17.0,.3),('tick',18.0,.3),
  ('imp',19.35,.3),('imp',20.05,.3),('imp',20.75,.35),('whoosh',21.76,.3),('tick',24.5,.35),('whoosh',27.38,.25),('ding',28.8,.3),('pop',29.6,.25)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{round(s,2)}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud='<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="30.6" data-track-index="5"></audio>'
aud+=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{round(t,2)}" data-duration="1.5" data-track-index="{6+n%2}" data-volume="{vv}"></audio>' for n,(f,t,vv) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-600.ttf"); font-weight:600; }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-800.ttf"); font-weight:800; }}
@font-face {{ font-family:"Pop"; src:url("assets/fonts/Poppins-500i.ttf"); font-weight:500; font-style:italic; }}
html,body{{margin:0;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.vw{{position:absolute;inset:0;overflow:hidden}} .vw video{{width:100%;height:100%;object-fit:cover}}
.vig{{position:absolute;inset:0;z-index:5;background:linear-gradient(180deg,rgba(0,0,0,.4) 0%,transparent 22%,transparent 55%,rgba(5,10,30,.75) 100%)}}
.grp{{position:absolute;inset:0;z-index:10}} .bg{{position:absolute;inset:0}}
.cb{{position:absolute;inset:0;z-index:30;overflow:hidden}} .cb i{{position:absolute;left:0;right:0;height:34%;display:block}} .cb i:nth-child(1){{top:0}} .cb i:nth-child(2){{top:33%}} .cb i:nth-child(3){{top:66%}}
.en,.enh,.ck,.cc,.k1,.k2,.k3,.k4,.mk,.ke,.e3{{font-family:"Pop";font-weight:800;direction:ltr}}
.hook{{position:absolute;left:0;right:60px;top:280px;display:flex;flex-direction:column;align-items:center;gap:20px;direction:rtl}}
.wp,.rp{{width:fit-content;white-space:nowrap;border-radius:20px;font-family:"Aslam";line-height:1.3;padding:18px 42px 6px;box-shadow:0 14px 34px rgba(0,0,0,.5)}}
.wp{{background:#fff;color:{NV};font-size:62px}} .rp{{background:{RED};color:#fff;font-size:124px}}
.enh{{font-size:30px;letter-spacing:9px;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.8)}}
.cust{{position:absolute;left:60px;right:160px;top:290px;background:{NV};border-left:14px solid {GO};border-radius:10px 26px 26px 10px;padding:26px 40px 24px;box-shadow:0 20px 44px rgba(0,0,0,.5)}}
.ck{{font-size:24px;letter-spacing:8px;color:{GO}}} .cn{{font-family:"Aslam";font-size:104px;line-height:1.3;color:#fff;direction:rtl;text-align:right;white-space:nowrap}}
.cr{{height:3px;background:linear-gradient(90deg,{GO},transparent);margin:8px 0 14px}} .cc{{font-size:46px;letter-spacing:12px;color:#fff}}
.hgbg{{background:radial-gradient(circle at 30% 45%,#2A43A8 0%,{NV} 55%,#0A1238 100%)}}
.rays{{position:absolute;left:-600px;top:-300px;width:2000px;height:2000px;border-radius:50%;background:repeating-conic-gradient(rgba(245,197,24,.07) 0 7deg,transparent 7deg 18deg)}}
.pp{{position:absolute;left:40px;top:330px;height:860px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.55))}}
.hgt{{position:absolute;left:560px;right:110px;top:300px;text-align:center}}
.big8 b{{font-family:"Anton";font-weight:400;font-size:300px;line-height:1;color:{GO};text-shadow:0 10px 0 #0A1238}} .big8 span{{font-family:"Pop";font-weight:800;font-size:110px;color:#fff;vertical-align:120px;margin-left:6px}}
.k1{{font-size:40px;letter-spacing:12px;color:#fff;margin-top:6px}}
.ur1{{white-space:nowrap;font-family:"Aslam";font-size:92px;line-height:1.3;color:#fff;margin-top:26px;direction:rtl}} .ur2{{font-family:"Noori";font-size:50px;line-height:1.6;color:{GO};direction:rtl}}
.chips{{position:absolute;left:40px;right:120px;top:1140px;flex-wrap:nowrap;display:flex;flex-wrap:wrap;justify-content:center;gap:12px}}
.chp{{font-family:"Pop";font-weight:800;font-size:21px;letter-spacing:2px;color:{NV};background:{GO};border-radius:40px;padding:9px 16px}}
.cpbg{{background:linear-gradient(135deg,{CG} 0%,#137A2C 60%,#0C5A20 100%)}} .cstripe{{position:absolute;left:0;top:0;bottom:0;width:210px;background:{CY}}}
.jar{{position:absolute;left:30px;top:480px;height:600px;filter:drop-shadow(0 34px 34px rgba(0,0,0,.45))}}
.cpt{{position:absolute;left:450px;right:80px;top:420px;text-align:center}} .k2{{font-size:28px;letter-spacing:7px;color:{CY}}}
.ur3{{font-family:"Aslam";font-size:84px;line-height:1.3;color:#fff;direction:rtl;white-space:nowrap}}
.shine{{display:inline-block;margin-top:20px;font-family:"Aslam";font-size:96px;line-height:1.3;direction:rtl;white-space:nowrap;color:transparent;-webkit-background-clip:text;background-clip:text;background-image:linear-gradient(100deg,#E8A24A 0%,#FFE7A8 40%,#FFFFFF 50%,#FFE7A8 60%,#C87A2E 100%);background-size:200% 100%;filter:drop-shadow(0 6px 0 #0C5A20)}}
.k3{{font-size:24px;letter-spacing:6px;color:#fff;margin-top:6px}}
.spark{{position:absolute;color:#FFF3C4;font-size:60px;text-shadow:0 0 20px #fff}} .s1{{left:290px;top:520px}} .s2{{left:150px;top:760px;font-size:44px}} .s3{{left:880px;top:820px;font-size:50px}}
.bmbg{{background:radial-gradient(circle at 70% 40%,#F04A52 0%,{BR} 50%,#8E1016 100%)}}
.bmb{{position:absolute;right:40px;top:420px;height:700px;filter:drop-shadow(0 34px 34px rgba(0,0,0,.45))}}
.bmt{{position:absolute;left:50px;width:470px;top:460px;text-align:center}}
.ur4{{font-family:"Aslam";font-size:100px;line-height:1.3;color:#fff;direction:rtl;white-space:nowrap;text-shadow:0 8px 0 #8E1016}}
.wt{{display:inline-block;margin-top:18px;background:#fff;color:{BR};border-radius:20px;padding:14px 36px 4px;direction:rtl}} .wt span{{font-family:"Aslam";font-size:90px;line-height:1.3}} .wt i{{font-style:normal;font-family:"Pop";font-size:64px;color:{BG2};margin-right:16px;vertical-align:14px}}
.k4{{font-size:24px;letter-spacing:5px;color:#fff;margin-top:20px}}
.mz{{position:absolute;left:60px;top:290px;background:#fff;border-radius:24px;padding:18px 36px 10px;box-shadow:0 16px 34px rgba(0,0,0,.45);border-bottom:10px solid {GO}}}
.mk{{font-size:20px;letter-spacing:5px;color:#777}} .mn{{font-family:"Aslam";font-size:96px;line-height:1.3;color:{NV};direction:rtl;text-align:right}}
.steps{{position:absolute;left:60px;right:140px;top:620px;display:flex;align-items:center;justify-content:center;gap:10px;direction:rtl}}
.st{{display:flex;align-items:center;gap:12px;background:{NV};border-radius:60px;padding:10px 26px 4px 14px}} .st i{{width:50px;height:50px;border-radius:50%;background:{GO};color:{NV};font-style:normal;font-family:"Anton";font-size:32px;display:flex;align-items:center;justify-content:center}}
.st b{{font-family:"Aslam";font-weight:400;font-size:52px;line-height:1.3;color:#fff}} .ar{{font-family:"Pop";font-weight:800;font-size:46px;color:{GO};text-shadow:0 3px 10px rgba(0,0,0,.7)}}
.slam{{position:absolute;left:0;right:60px;top:280px;display:flex;flex-direction:column;align-items:center;gap:8px}}
.sw{{text-align:center}} .sw b{{display:inline-block;font-family:"Aslam";font-weight:400;font-size:150px;line-height:1.25;color:#fff;text-shadow:0 8px 0 {NV},0 0 30px rgba(0,0,0,.6);padding:6px 30px 0}}
.sw small{{display:block;font-family:"Pop";font-weight:800;font-size:26px;letter-spacing:10px;color:{GO};text-shadow:0 2px 8px rgba(0,0,0,.8)}}
.sw.hl b{{color:{NV};text-shadow:none;background-image:linear-gradient({GO},{GO});background-repeat:no-repeat;background-size:0% 100%;border-radius:16px}}
.cream{{background:radial-gradient(ellipse at 50% 40%,#FFFFFF 0%,{CR} 60%,#F1E4CC 100%)}}
.hon{{position:absolute;left:0;right:0;top:300px;text-align:center;direction:rtl}}
.hy{{font-family:"Noori";font-size:58px;color:{RED}}} .y1{{font-family:"Aslam";font-size:100px;line-height:1.25;color:{NV}}} .y2{{font-family:"Aslam";font-size:136px;line-height:1.25;color:#1B3BA0}}
.y3{{position:relative;display:inline-block;font-family:"Aslam";font-size:92px;line-height:1.3;color:#8A8A8A;margin-top:24px}} .y3 i{{position:absolute;left:-10px;right:-10px;top:52%;height:12px;background:{RED};border-radius:6px;transform-origin:100% 50%}}
.y4{{font-family:"Aslam";font-size:110px;line-height:1.2;color:{RED}}} .y5{{font-family:"Noori";font-size:50px;line-height:1.6;color:{NV};margin-top:16px}}
.ke{{font-size:28px;letter-spacing:9px;color:{NV};margin-top:10px}}
.fade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,56,.9) 6%,rgba(10,18,56,.55) 34%,transparent 52%)}}
.end{{position:absolute;left:0;right:60px;top:250px;text-align:center;direction:rtl}}
.e1{{font-family:"Aslam";font-size:74px;line-height:1.3;color:#fff;white-space:nowrap}}
.e2{{display:inline-block;margin-top:14px;background:{GO};color:{NV};font-family:"Aslam";font-size:70px;line-height:1.3;padding:14px 36px 4px;border-radius:18px;white-space:nowrap;box-shadow:0 14px 30px rgba(0,0,0,.45)}}
.e3{{font-size:22px;letter-spacing:6px;color:#fff;margin-top:16px}}
.trio{{display:flex;justify-content:center;align-items:flex-end;gap:18px;margin-top:30px;direction:ltr}} .trio img{{height:250px;filter:drop-shadow(0 18px 20px rgba(0,0,0,.5))}}
.cap{{position:absolute;left:60px;right:140px;top:1250px;z-index:12;text-align:center}}
.cu{{display:inline-block;font-family:"Noori";font-size:52px;line-height:1.55;color:#fff;background:rgba(10,18,56,.8);border-radius:18px;padding:10px 26px 2px;direction:rtl}}
.ce{{display:table;margin:10px auto 0;font-family:"Pop";font-weight:500;font-style:italic;font-size:28px;line-height:1.35;color:#fff;background:rgba(10,18,56,.62);border-radius:12px;padding:6px 18px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{vids}<div class="vig"></div>{grps}{caps}{bars}{aud}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(tw)}
window.__timelines["main"]=tl;
</script></body></html>'''
open('index.html','w').write(html)
