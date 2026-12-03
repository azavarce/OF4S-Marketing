from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
F='../fonts/fontsource-schibsted-grotesk-5.3.0/files/schibsted-grotesk-latin-700-normal.woff'
name,a,b,out,D=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5])
def half(p,cx,lo=0,hi=1920):
    im=Image.open(p).convert('RGB'); w=min(1215,hi-lo-8); h=int(w*960/1080); x0=max(lo+8 if lo else 0,min(hi-w,cx-w//2))
    return ImageEnhance.Brightness(im.crop((x0,0,x0+w,h)).resize((1080,960),Image.LANCZOS)).enhance(1.04)
W,H=1080,1920; c=Image.new('RGB',(W,H))
GP=sys.argv[6] if len(sys.argv)>6 else 'g.png'; GX=int(sys.argv[7]) if len(sys.argv)>7 else 1152
LO=int(sys.argv[8]) if len(sys.argv)>8 else 0
c.paste(half(GP,GX,LO),(0,0))
J=half('j.png',880)
top=J.crop((0,0,1080,max(D,1))).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(6))
c.paste(top,(0,960)); c.paste(J.crop((0,0,1080,960-D)),(0,960+D))
d=ImageDraw.Draw(c); d.rectangle((0,955,W,963),fill=(21,39,63))
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
for y in range(963,1420): sd.line((0,y,W,y),fill=(21,39,63,int(120*max(0,1-(y-963)/457))))
c=Image.alpha_composite(c.convert('RGBA'),sh)
X=84
# name: small caps, wide tracking
fn=ImageFont.truetype(F,44); x=X; y=1002
def shadow_text(c,xy,t,f,col,r=8,a=150):
    sl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sl).text(xy,t,font=f,fill=(0,0,0,a))
    c=Image.alpha_composite(c,sl.filter(ImageFilter.GaussianBlur(r))); ImageDraw.Draw(c).text(xy,t,font=f,fill=col); return c
for ch in name.upper():
    c=shadow_text(c,(x,y),ch,fn,(226,230,236),6,120); x+=fn.getlength(ch)+6
# title: big, sized so the longer line fits ~ 840 px
sz=126
while max(ImageFont.truetype(F,sz).getlength(t) for t in (a,b))>910: sz-=2
ft=ImageFont.truetype(F,sz); print('title size',sz)
c=shadow_text(c,(X-4,1068),a,ft,(250,248,244),10,140)
c=shadow_text(c,(X-4,1068+int(sz*1.0)),b,ft,(246,181,96),10,140)
c=c.convert('RGB'); c.save(out,quality=95)
ref=Image.open('../../images/1.webp').convert('RGB').resize((540,960)); m=c.resize((540,960))
s=Image.new('RGB',(1100,960),'white'); s.paste(ref,(0,0)); s.paste(m,(560,0)); s.save('cmp_'+out)
