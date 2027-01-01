# Heavy Gold story: "Do bhai, do bachhre". Storybook illustrations (Ken Burns + soft dissolves), Urdu subtitles,
# red/white hook plates on frame 1, paper chapter tags, HG cutout + feature chips, honest-supplement card, gold end plate.
D=61.0
RED='#C8102E'; GD='#E9B949'; BR='#2A1708'
SC=[(0,6.7),(6.7,11.42),(11.42,15.98),(15.98,23.84),(23.84,27.36),(27.36,30.24),(30.24,34.92),(34.92,39.32),(39.32,42.3),(42.3,51.8),(51.8,55.7),(55.7,D)]
X=0.35  # dissolve overlap
MOV=[('scale:1.0,x:0,y:0','scale:1.09,x:0,y:-40'),('scale:1.1,x:40,y:0','scale:1.0,x:-20,y:0'),('scale:1.0,x:0,y:0','scale:1.08,x:-40,y:20'),
('scale:1.06,x:0,y:0','scale:1.0,x:0,y:0'),('scale:1.0,x:0,y:0','scale:1.1,x:30,y:-30'),('scale:1.1,x:-30,y:0','scale:1.02,x:20,y:0'),
('scale:1.0,x:0,y:0','scale:1.07,x:0,y:30'),('scale:1.12,x:0,y:40','scale:1.0,x:0,y:0'),('scale:1.0,x:0,y:0','scale:1.1,x:30,y:-50'),
('scale:1.08,x:0,y:0','scale:1.0,x:0,y:0'),('scale:1.0,x:-30,y:0','scale:1.08,x:30,y:-20'),('scale:1.0,x:0,y:0','scale:1.0,x:0,y:0')]
imgs=''
tw=[]
for i,(a,b) in enumerate(SC):
    s=max(0,a-X) if i else 0
    e=b
    n=f'{i+1:02d}'
    imgs+=f'<div class="sc clip" id="p{n}" data-start="{round(s,2)}" data-duration="{round(e-s,2)}" data-track-index="{i%2}"><img id="i{n}" src="assets/img/s{n}.jpg"/></div>'
    f,t=MOV[i]
    tw.append(f'tl.fromTo("#i{n}",{{{f}}},{{{t},duration:{round(e-s,2)},ease:"none"}},{round(s,2)});')
    if i: tw.append(f'tl.fromTo("#p{n}",{{opacity:0}},{{opacity:1,duration:{X},ease:"none"}},{round(s,2)});')
# subtitles (corrected text), hidden where a big card says it
SUB=[(0.0,1.9,'گاؤں کے دو بھائی، اکرم اور اسلم'),(1.9,3.84,'ابا جی نے دونوں کو ایک جیسا بچھڑا دیا'),(3.84,6.7,'اور کہا: چھ مہینے بعد دیکھیں گے، کس کا بچھڑا تگڑا ہے'),
(6.7,9.28,'اکرم نے چارپائی پر لیٹے لیٹے تھوڑا سا چارہ پھینکا'),(9.28,11.42,'اور بولا: اس میں کیا ہے؟ چارہ ڈالو، بس!'),
(11.42,13.84,'اسلم سیدھا کراچی کی ہول سیل مارکیٹ پہنچا'),(13.84,15.98,'اور پوچھا: بچھڑے کو تگڑا کیسے کریں؟'),
(15.98,19.3,'جواب ملا: اچھی خوراک، صاف پانی، اور ساتھ ہیوی گولڈ'),(19.3,23.84,'فائیو اِن ون: بائی پاس فیٹ، یسٹ، وٹامنز، منرلز، جاپان والا ڈی سی پی'),
(23.84,27.36,'اسلم روز وقت پر کھلاتا، صاف پانی دیتا، اور ساتھ ہیوی گولڈ'),(27.36,30.24,'اکرم دیوار پر کھڑا ہنستا: بھائی، پیسے ضائع کر رہے ہو!'),
(30.24,33.16,'تیسرا مہینہ: ایک طرف چمکتا، بھرا ہوا بچھڑا'),(33.16,34.92,'دوسری طرف کمزور، سستی میں کھڑا'),
(34.92,37.58,'پھر آیا منڈی کا دن۔ لوگ اسلم کے بیل کے گرد جمع'),(37.58,39.32,'بیوپاری بولی پر بولی لگا رہے ہیں'),
(39.32,42.3,'اور اکرم؟ اپنے کمزور بچھڑے کے ساتھ ایک کونے میں، خاموش'),(42.3,44.5,'اکرم نے سر جھکا کر پوچھا: بھائی، راز کیا ہے؟'),
(44.5,46.0,'اسلم مسکرایا: راز کوئی نہیں'),(46.0,48.44,'خوراک، دیکھ بھال، اور صحیح سپلیمنٹ'),
(51.8,55.7,'اگلے دن دونوں بھائی ساتھ ہول سیل مارکیٹ میں، کندھوں پر ہیوی گولڈ'),(55.7,57.52,'اور اگلی منڈی میں؟ دونوں کے بیل تگڑے')]
subs=''.join(f'<div class="sub clip" id="t{k}" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="4"><span>{t}</span></div>' for k,(a,b,t) in enumerate(SUB))
for k,(a,b,t) in enumerate(SUB):
    tw.append(f'tl.fromTo("#t{k} span",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.22,ease:"power2.out"}},{a});')
# overlay groups
G=[('g0',0,3.9,'<div class="hook"><div id="h1" class="rp">ایک جیسے بچھڑے،</div><div id="h2" class="wp">6 مہینے بعد کس کا تگڑا؟</div></div>'),
('g1',11.6,15.9,'<div class="tag" id="tg1">کراچی، ہول سیل مارکیٹ</div>'),
('g2',16.1,23.84,'''<div class="chips"><div class="ch" id="c1">بائی پاس فیٹ</div><div class="ch" id="c2">یسٹ</div><div class="ch" id="c3">وٹامنز</div><div class="ch" id="c4">منرلز</div><div class="ch red" id="c5">DCP جاپان والا</div></div>'''),
('g3',30.3,34.9,'<div class="tag" id="cal">تیسرا مہینہ</div>'),
('g4',35.0,39.3,'<div class="tag" id="tg4">منڈی کا دن</div>'),
('g5',48.44,51.8,'<div class="honest" id="hn"><div class="l1">سپلیمنٹ چیزوں کو <b>بہتر</b> کرتا ہے</div><div class="l2">الہ دین کا چراغ نہیں</div></div>'),
('g6',51.9,55.7,'<div class="tag" id="tg6">اگلے دن</div>'),
('g7',57.4,D,'<div class="endc"><div id="en" class="ename">ہیوی گولڈ</div><div id="ep" class="gplate">بڑے فارمرز کا بھروسا</div></div>')]
up=('opacity:0,y:30','opacity:1,y:0,duration:.4,ease:"power3.out"')
pop=('opacity:0,scale:.6','opacity:1,scale:1,duration:.35,ease:"back.out(2)"')
tagin=('opacity:0,rotation:-14,y:-40','opacity:1,rotation:-3,y:0,duration:.55,ease:"back.out(1.6)"')
IN={'h1':(0,('scale:1.06','scale:1,duration:.25')),'h2':(0,('scale:1.06','scale:1,duration:.25')),
'tg1':(11.7,tagin),
'c1':(19.85,pop),'c2':(20.75,pop),'c3':(21.35,pop),'c4':(22.05,pop),'c5':(22.7,pop),
'cal':(30.35,tagin),'tg4':(35.05,tagin),
'hn':(48.5,('opacity:0,scale:.85,filter:"blur(10px)"','opacity:1,scale:1,filter:"blur(0px)",duration:.45,ease:"power2.out"')),'tg6':(51.95,tagin),
'en':(57.6,up),
'ep':(58.3,('opacity:0,clipPath:"inset(0 50% 0 50%)"','opacity:1,clipPath:"inset(0 0% 0 0%)",duration:.5,ease:"power3.out"'))}
tw+=[f'tl.fromTo("#{k}",{{{a}}},{{{b}}},{t});' for k,(t,(a,b)) in IN.items()]
tw+=[
'tl.fromTo("#w12",{opacity:0},{opacity:1,duration:.35,ease:"none"},55.35);','tl.fromTo("#g7 .shade",{opacity:0},{opacity:1,duration:.5},57.4);']
for i,s,e,h in G[:-1]: tw.append(f'tl.to("#{i} > *",{{opacity:0,duration:.2}},{round(e-.2,2)});')
G[-1]=(G[-1][0],G[-1][1],G[-1][2],'<div class="shade"></div>'+G[-1][3])
SFX=[('imp',0,.45)]+[('whoosh',max(0,a-X),.16) for a,b in SC[1:]]+[('pop',11.7,.3),('whoosh',19.8,.2)]+[('pop',t,.28) for t in (19.85,20.75,21.35,22.05)]+[('ding',22.7,.3),('tick',30.4,.4),('tick',30.6,.4),('pop',35.05,.3),('ding',48.5,.3),('pop',51.95,.3),('imp',57.5,.35),('ding',58.3,.35)]
grps=''.join(f'<div id="{i}" class="grp clip" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="3">{h}</div>' for i,s,e,h in G)
aud=f'<audio id="vo" class="clip" src="assets/a/vo.wav" data-start="0" data-duration="59.5" data-track-index="5" data-volume="1"></audio>'
aud+=''.join(f'<audio id="s{n}" class="clip" src="assets/a/{f}.wav" data-start="{round(t,2)}" data-duration="1.5" data-track-index="{6+n%4}" data-volume="{v}"></audio>' for n,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:"Aslam"; src:url("assets/fonts/aslam.ttf"); }}
@font-face {{ font-family:"Noori"; src:url("assets/fonts/jnn.ttf"); }}
@font-face {{ font-family:"Anton"; src:url("assets/fonts/anton.ttf"); }}
html,body{{margin:0;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.sc{{position:absolute;inset:0;overflow:hidden}} .sc img{{position:absolute;left:-54px;top:-96px;width:1188px;height:2112px}}
.vw{{position:absolute;inset:0;overflow:hidden}} .vw video{{width:100%;height:100%;object-fit:cover}}
.vig{{position:absolute;inset:0;z-index:5;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(30,15,0,.42) 100%),linear-gradient(180deg,transparent 60%,rgba(20,10,0,.55) 82%,rgba(20,10,0,.7) 100%)}}
.grp{{position:absolute;inset:0;z-index:10}}
.sub{{position:absolute;left:80px;right:150px;top:1290px;height:240px;z-index:12;display:flex;align-items:center;justify-content:center;direction:rtl}}
.sub span{{font-family:"Noori";font-size:66px;line-height:1.5;color:#fff;text-align:center;background:rgba(25,12,2,.62);border-radius:22px;padding:14px 30px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone;text-shadow:0 2px 6px rgba(0,0,0,.6)}}
.hook{{position:absolute;left:0;right:0;top:300px;display:flex;flex-direction:column;align-items:center;gap:26px;direction:rtl}}
.rp,.wp{{width:fit-content;border-radius:22px;white-space:nowrap;box-shadow:0 14px 36px rgba(0,0,0,.45);font-family:"Aslam";line-height:1.3;padding:20px 44px 6px}}
.rp{{background:{RED};color:#fff;font-size:104px}} .wp{{background:#fff;color:{RED};font-size:76px}}
.tag{{position:absolute;right:150px;top:300px;background:#F6EBD3;color:{BR};font-family:"Aslam";font-size:62px;line-height:1.3;padding:16px 38px 6px;border-radius:10px;border:3px solid #8B5A2B;box-shadow:0 12px 28px rgba(0,0,0,.4);direction:rtl;transform-origin:50% 0}}
.tag:before{{content:"";position:absolute;left:50%;top:-34px;width:3px;height:34px;background:#8B5A2B}}
.prod{{position:absolute;left:560px;top:250px;width:380px}} .prod img{{width:100%;position:relative;filter:drop-shadow(0 26px 30px rgba(0,0,0,.55))}}
.halo{{position:absolute;inset:-60px;border-radius:50%;background:radial-gradient(circle,rgba(255,220,130,.75) 0%,rgba(255,200,90,0) 68%)}}
.chips{{position:absolute;left:60px;right:150px;top:240px;display:flex;flex-wrap:wrap;gap:16px;justify-content:center;direction:rtl}}
.ch{{background:#fff;color:{BR};font-family:"Noori";font-size:58px;line-height:1.3;padding:14px 32px 6px;border-radius:40px;border:4px solid {GD};box-shadow:0 10px 24px rgba(0,0,0,.35);white-space:nowrap}}
.ch.red{{background:{RED};color:#fff;border-color:#fff}}
.cal{{position:absolute;left:390px;top:250px;width:300px;height:330px;background:#fff;border-radius:22px;box-shadow:0 18px 40px rgba(0,0,0,.45);text-align:center;overflow:hidden}}
.cal i{{display:block;height:70px;background:{RED}}} .cal b{{display:block;font-family:"Anton";font-size:160px;line-height:1;color:{BR};margin-top:12px}}
.cal small{{display:block;font-family:"Noori";font-size:44px;color:{RED};line-height:1.2}}
.honest{{position:absolute;left:90px;right:150px;top:1230px;background:rgba(246,235,211,.96);border:4px solid {GD};border-radius:26px;padding:26px 30px 14px;text-align:center;direction:rtl;box-shadow:0 18px 40px rgba(0,0,0,.5)}}
.honest .l1{{font-family:"Aslam";font-size:60px;line-height:1.3;color:{BR}}} .honest .l1 b{{color:{RED};font-weight:400}}
.honest .l2{{font-family:"Noori";font-size:52px;line-height:1.4;color:#7a4a1e}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,10,0,0) 30%,rgba(20,10,0,.75) 75%)}}
.endc{{position:absolute;left:0;right:0;top:1170px;display:flex;flex-direction:column;align-items:center;direction:rtl}}
.endc img{{width:330px;filter:drop-shadow(0 24px 30px rgba(0,0,0,.6))}}
.ename{{font-family:"Aslam";font-size:110px;line-height:1.3;color:#fff;text-shadow:0 6px 0 {BR},0 0 24px rgba(0,0,0,.7);margin-top:4px}}
.gplate{{background:linear-gradient(90deg,#D9A93A,#F6DC8E,#D9A93A);color:{BR};font-family:"Aslam";font-size:72px;line-height:1.3;padding:16px 46px 6px;border-radius:18px;box-shadow:0 14px 30px rgba(0,0,0,.5)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{imgs}<div class="vw" id="w12"><video id="v12" class="clip" src="assets/v/end.mp4" muted data-start="55.35" data-duration="4.0" data-media-start="0" data-track-index="2"></video></div><div class="vig"></div>{grps}{subs}{aud}
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(tw)}
window.__timelines["main"]=tl;
</script></body></html>'''
open('index.html','w').write(html)
