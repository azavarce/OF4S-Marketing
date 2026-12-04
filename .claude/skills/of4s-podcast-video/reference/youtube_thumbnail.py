import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageFont,ImageEnhance
S='/tmp/claude-0/-home-user-OF4S-Marketing/915db505-5c90-5c27-94f4-cf4a8187b153/scratchpad'
FD='/home/user/OF4S-Marketing/.claude/skills/of4s-podcast-video/assets/fonts/'
W,H=1280,720; NAVY=(21,39,63); GOLD=(246,181,96)
LINES=sys.argv[1].split('|'); out=sys.argv[4]
# background: client office photo, blurred + darkened toward navy, vignette
bg=Image.open(S+'/photos_dl/conf.jpg').convert('RGB')
r=max(W/bg.width,H/bg.height); bg=bg.resize((int(bg.width*r)+1,int(bg.height*r)+1)).crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(18))
a=np.asarray(bg).astype(float)*0.28+np.array([8,14,26])*0.72
yy,xx=np.mgrid[0:H,0:W]; v=1-0.55*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2; a*=np.clip(v,0.35,1)[...,None]
im=Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA')
def person(f,sc,anchor_x,side,top):
    p=Image.open(f).convert('RGBA'); p=p.resize((int(p.width*sc),int(p.height*sc)),Image.LANCZOS)
    p=ImageEnhance.Brightness(p).enhance(1.08); p=ImageEnhance.Contrast(p).enhance(1.06)
    al=np.asarray(p)[...,3]; ys,xs=np.where(al>128); y0=ys.min()
    # anchor on the face side: right edge of the head for the left person, left edge for the right person
    rows=al[y0:y0+int(0.35*(ys.max()-y0))]; hx=np.where(rows.max(0)>128)[0]
    x=anchor_x-hx.max() if side=='L' else anchor_x-hx.min()
    im.alpha_composite(p,(int(x),int(top-y0)))
A=[float(x) for x in sys.argv[5:9]] if len(sys.argv)>8 else [1.0,430,1.0,850]
person('j332_cut.png',A[0],A[1],'L',70)
person('g967_cut.png',A[2],A[3],'R',70)
d=ImageDraw.Draw(im); f=ImageFont.truetype(FD+'schibsted-grotesk-latin-800-normal.woff',100)
def shadow_text(xy,t,fill):
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text(xy,t,font=f,fill=(0,0,0,200)); sh=sh.filter(ImageFilter.GaussianBlur(8)); im.alpha_composite(sh)
    ImageDraw.Draw(im).text(xy,t,font=f,fill=fill)
lines=LINES; y=(H-124*len(lines))/2-14
for l in lines:
    tw=d.textlength(l,font=f); x=(W-tw)/2; bb=d.textbbox((x,y),l,font=f)
    if l.startswith('['):
        l=l.strip('[]'); tw=d.textlength(l,font=f); x=(W-tw)/2; bb=d.textbbox((x,y),l,font=f)
        im.alpha_composite(Image.new('RGBA',(int(tw+44),int(bb[3]-bb[1]+30)),GOLD+(255,)),(int(x-22),int(bb[1]-15)))
        ImageDraw.Draw(im).text((x,y),l,font=f,fill=NAVY)
    else: shadow_text((x,y),l,(255,255,255))
    y+=124
im.convert('RGB').save(out,quality=95); print(out)
