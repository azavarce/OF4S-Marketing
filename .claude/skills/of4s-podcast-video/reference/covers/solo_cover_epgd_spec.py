# EPGD solo cover spec. args: frame.png name line1 line2 out [xshift] [y0]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD='/home/user/OF4S-Marketing/.claude/skills/of4s-podcast-video/assets/fonts/'
FB=FD+'schibsted-grotesk-latin-700-normal.woff'; FN=FD+'schibsted-grotesk-latin-500-normal.woff'
src,name,a,b,out=sys.argv[1:6]; xs=int(sys.argv[6]) if len(sys.argv)>6 else -60; y0=int(sys.argv[7]) if len(sys.argv)>7 else 420
W,H=1080,1920; im=Image.open(src).convert('RGB'); Z=float(sys.argv[8]) if len(sys.argv)>8 else 0.64; w=int(im.width*Z); h=int(w*H/W); x0=(im.width-w)//2+xs
c=im.crop((x0,y0,x0+w,y0+h)).resize((W,H),Image.LANCZOS).convert('RGBA')
f=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(f)
for y in range(1000,H): d.line((0,y,W,y),fill=(15,29,51,int(200*min(1,(y-1000)/520)**1.3)))
c=Image.alpha_composite(c,f)
def st(c,xy,t,font,col,track=0):
    l=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(l); x=xy[0]
    for ch in t: ld.text((x,xy[1]+5),ch,font=font,fill=(0,0,0,150)); x+=font.getlength(ch)+track
    c=Image.alpha_composite(c,l.filter(ImageFilter.GaussianBlur(14))); dd=ImageDraw.Draw(c); x=xy[0]
    for ch in t: dd.text((x,xy[1]),ch,font=font,fill=col); x+=font.getlength(ch)+track
    return c
c=st(c,(80,1265),name.upper(),ImageFont.truetype(FN,44),(221,229,238),7)
sz=100
while max(ImageFont.truetype(FB,sz).getlength(t) for t in (a,b))>920: sz-=2
ft=ImageFont.truetype(FB,sz)
c=st(c,(80,1320),a,ft,(255,255,255)); c=st(c,(80,1320+int(sz*1.02)),b,ft,(246,181,96))
c.convert('RGB').save(out,quality=95); print(out,sz)
