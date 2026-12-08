import random,subprocess,os
random.seed(7)
# skyline
x=0;pts=[(0,200)];W=1080;win=[]
while x<W:
    w=random.choice([14,18,22,26,30,36]);mid=abs(x-540)<260
    h=random.randint(40,120)+(random.randint(20,60) if mid else 0)
    if random.random()<.15: h=random.randint(18,35)
    pts+=[(x,200-h)]
    r=random.random()
    if r<.18 and h>90: pts+=[(x+w/2-2,200-h),(x+w/2,200-h-30),(x+w/2+2,200-h)]
    elif r<.3: pts+=[(x+3,200-h),(x+3,200-h-8),(x+w-3,200-h-8),(x+w-3,200-h)]
    pts+=[(x+w,200-h)]
    for yy in range(200-h+10,192,12):
        for xx in range(int(x)+4,int(x+w)-4,7):
            if random.random()<.45: win.append((xx,yy))
    x+=w
pts.append((W,200))
d="M"+" L".join(f"{a:.0f} {b:.0f}" for a,b in pts)
wins="".join(f'<rect x="{a}" y="{b}" width="3" height="5"/>' for a,b in win)
sky=f'<svg class="sky" viewBox="0 0 1080 200" ><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C94C" stop-opacity=".22"/><stop offset="1" stop-color="#F2C94C" stop-opacity=".03"/></linearGradient></defs><path d="{d} Z" fill="url(#sg)" stroke="#C9971C" stroke-opacity=".55" stroke-width="1.4"/><g fill="#C9971C" opacity=".35">{wins}</g><rect x="0" y="198" width="1080" height="2" fill="#C9971C" opacity=".6"/></svg>'
import sys
v=sys.argv[1] if len(sys.argv)>1 else ''
h=open(f'post{v}.tpl.html').read().replace('{{SKY}}',sky)
open('post.html','w').write(h)
subprocess.run(['node','render.js',v],check=True)
