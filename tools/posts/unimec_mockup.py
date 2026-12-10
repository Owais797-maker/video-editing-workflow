#!/usr/bin/env python3
"""Unimec Plus box on a white studio background with a contact shadow. Writes 4:5 mockup + 9:16 status."""
import numpy as np
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
from pathlib import Path
R=Path(__file__).resolve().parents[2]; out=R/"Video Edits/Export/unimec-plus-mockup"; out.mkdir(parents=True,exist_ok=True)
src=Image.open(R/"Video Edits/Raw/unimec-plus/box2-clean-hd.png").convert("RGBA"); src=ImageEnhance.Contrast(src).enhance(1.03)
def make(W,H,bh,floor,name):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    r=np.sqrt(((xx-W*.5)/(W*.8))**2+((yy-H*.45)/(H*.62))**2); v=np.clip(1-r,0,1)
    base=np.array([230,232,238.]); img=Image.fromarray((base+(255-base)*v[...,None]**.7).clip(0,255).astype('uint8'))
    bw=int(src.width*bh/src.height); box=src.resize((bw,bh),Image.LANCZOS); a=np.array(box.split()[3])
    bx=(W-bw)//2+20; by=floor-bh
    cols=np.where(a.max(0)>128)[0]; pts=[(bx+c,by+np.where(a[:,c]>128)[0].max()) for c in cols[::4]]
    def band(w,blur,al,dy=0,sp=0):
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(x,y+dy) for x,y in pts]+[(x+sp,y+dy+w) for x,y in pts[::-1]],fill=al); return m.filter(ImageFilter.GaussianBlur(blur))
    s=bh/2500
    for m,col in [(band(int(320*s),110*s,150,int(-60*s),int(320*s)),(150,152,160)),(band(int(70*s),26*s,200,int(-14*s),int(60*s)),(100,102,110)),(band(max(6,int(14*s)),5,240,int(-6*s)),(55,56,62))]:
        img=Image.composite(Image.new('RGB',(W,H),col),img,m)
    img.paste(box,(bx,by),box); img=img.filter(ImageFilter.UnsharpMask(2,40,2))
    img.save(out/name,quality=95); return out/name
print(make(3000,3750,2700,3300,"unimec-plus-mockup.jpg"))
print(make(2160,3840,2500,3150,"unimec-plus-status.jpg"))
