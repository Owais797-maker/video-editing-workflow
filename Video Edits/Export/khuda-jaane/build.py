import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R="Video Edits/Reference/khuda-jaane/"; W="Video Edits/Export/khuda-jaane/work/"
A=R+"Pinterest-579416308344703439.mp4"; B=R+"Pinterest-777363585713969409.mp4"
# (src, start, srclen, outlen)
S=[(B,1.0,2.8,2.8),(A,0.0,1.85,2.8),(A,5.75,1.7,2.5),(A,7.55,1.35,2.4),(A,11.4,2.9,2.9),(A,24.35,1.3,2.8),(A,28.1,3.5,3.5),(A,33.6,3.8,3.8)]
G="eq=contrast=1.12:saturation=0.22:brightness=-0.06:gamma=0.92,unsharp=5:5:0.6"
L=[]
for i,(src,ss,sl,ol) in enumerate(S):
    o=f"{W}seg/s{i}.mp4"; f=ol/sl
    mi=f",minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,setpts={f:.4f}*PTS" if f>1.05 else ""
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",str(ss),"-t",str(sl),"-i",src,"-an","-vf",
      f"scale=1080:1920:flags=lanczos{mi},fps=30,{G},trim=duration={ol},setpts=PTS-STARTPTS","-c:v","libx264","-crf","14","-preset","fast",o],check=True)
    L.append(o)
open(W+"seg/list.txt","w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in L))
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",W+"seg/list.txt","-c","copy",W+"montage.mp4"],check=True)
# colour leak + vignette overlay 4K
w,h=2160,3840
lk=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(lk)
d.ellipse((-1300,1700,700,4600),fill=(150,20,20,170)); d.ellipse((1500,-900,3300,1900),fill=(10,90,110,150))
d.ellipse((1600,2600,3200,4400),fill=(130,25,25,110)); d.ellipse((-1000,-800,600,1400),fill=(10,80,100,120))
lk=lk.filter(ImageFilter.GaussianBlur(320))
vg=Image.new("L",(w,h),0); ImageDraw.Draw(vg).ellipse((-500,-300,w+500,h+300),fill=255); vg=vg.filter(ImageFilter.GaussianBlur(500))
dark=Image.new("RGBA",(w,h),(0,0,0,255)); dark.putalpha(vg.point(lambda v:int((255-v)*0.85)))
lk=Image.alpha_composite(dark,lk); lk.save(W+"leak.png")
# lyric PNGs
UF=ImageFont.truetype("fonts/Urdu Fonts/JameelNooriNastaleeq-400.ttf",120,layout_engine=ImageFont.Layout.RAQM)
EF=ImageFont.truetype("fonts/Sans Fonts/BarlowCondensed-800i.ttf",118)
LY=[("خدا جانے کہ طیبہ کو","Khuda Jaane Ke Taiba Ko"),("ہمارا کب سفر ہوگا","Hamara Kab Safar Hoga"),("مدینے کو ہزاروں قافلے","Madine Ko Hazaron Qafile"),("ہر سال جاتے ہیں","Har Saal Jaate Hain")]
for i,(u,e) in enumerate(LY):
    im=Image.new("RGBA",(w,560),(0,0,0,0)); dd=ImageDraw.Draw(im)
    dd.text((w/2,190),u,font=UF,fill=(255,255,255,255),anchor="mm",direction="rtl",language="ur")
    dd.text((w/2,380),e,font=EF,fill=(246,226,60,255),anchor="mm")
    sh=Image.new("RGBA",im.size,(0,0,0,0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(18)).point(lambda v:min(255,int(v*1.6))))
    out=Image.alpha_composite(sh,im); out.save(f"{W}ly{i}.png")
