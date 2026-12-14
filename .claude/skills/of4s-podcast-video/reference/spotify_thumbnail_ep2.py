# Spotify E02 thumbnail. args: G_frame J_frame big_text line1 line2 out
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/path/to/scratchpad/spotify/th/'
K='/root/.claude/plugins/synced/1c3cb124-006f-43b4-b729-0b4d886b5b57_0e970276-4e86-469c-b689-07d76361e2c3/of4s-podcast-video~g2/skills/of4s-podcast-video/assets/'
W,H=1920,1080
gf,jf,big,l1,l2,out=sys.argv[1:7]
def studio(base=(8,16,32),lit=(30,56,92),cx=0.5,cy=0.32,rad=0.8,vig=0.6):
    y,x=np.mgrid[0:H,0:W]; r=np.sqrt(((x/W-cx))**2+((y/H-cy)*0.9)**2); t=np.clip(r/rad,0,1)[...,None]**1.6
    a=np.array(lit)*(1-t)+np.array(base)*t
    v=np.clip((np.sqrt((x/W-0.5)**2+(y/H-0.5)**2)-0.45)/0.35,0,1)[...,None]**1.5*vig; a=a*(1-v)
    a+=np.random.default_rng(0).normal(0,0.6,a.shape)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
def bbox(c):
    A=np.asarray(c.split()[3])>128; ys=np.where(A.any(1))[0]; xs=np.where(A.any(0))[0]; return xs[0],ys[0],xs[-1],ys[-1]
def face_mean(c,top,headh):
    a=np.asarray(c).astype(np.float32); reg=a[top+int(headh*0.35):top+int(headh*0.8)]; sel=reg[...,3]>200
    return reg[...,:3][sel].mean(0)
HC={}
def place(c,head_w_target,side):
    x0,y0,x1,y1=bbox(c); A=np.asarray(c.split()[3])>128
    hx=np.where(A[y0+60:y0+110].any(0))[0]; hw=hx[-1]-hx[0]; s=head_w_target/hw; hc=(hx[0]+hx[-1])/2-x0
    c=c.crop((x0,y0,x1+1,y1+1)); c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    HC[side]=hc*s; return c
G=Image.open(D+f'cut_G_{gf}.png'); J=Image.open(D+f'cut_J_{jf}.png')
HW=float(sys.argv[7]) if len(sys.argv)>7 else 300
GK=float(sys.argv[8]) if len(sys.argv)>8 else 1.0
G=place(G,HW*GK,'r'); J=place(J,HW,'l')
# relight: match brightness of faces (within ~10%), desaturate George 10%
def adj(img,mul=None,sat=1.0):
    a=np.asarray(img).astype(np.float32); rgb=a[...,:3]
    if mul is not None: rgb=rgb*np.array(mul)
    g=rgb.mean(-1,keepdims=True); rgb=g+(rgb-g)*sat; a[...,:3]=np.clip(rgb,0,255); return Image.fromarray(a.astype(np.uint8))
fg=face_mean(G,0,G.width*0.6); fj=face_mean(J,0,J.width*0.6)
G=adj(G,sat=0.9); fg=face_mean(G,0,G.width*0.6)
k=fj.mean()/fg.mean()
if abs(k-1)>0.08: G=adj(G,mul=[k]*3)
print('faceG',fg.round(),'faceJ',fj.round(),'k',round(k,2))
def feather(part,side,n=200):
    a=np.asarray(part.split()[3]).astype(np.float32); xs=np.arange(part.width)
    r=np.clip(xs/n,0,1) if side=='l' else np.clip((part.width-1-xs)/n,0,1)
    part.putalpha(Image.fromarray((a*r[None,:]**1.3).astype(np.uint8))); return part
im=studio()
# J on left (faces right), G on right (faces left)
TOP=int(sys.argv[9]) if len(sys.argv)>9 else 200
jx=int(290-HC['l']); jy=TOP; gx=int(W-290-HC['r']); gy=TOP+int(sys.argv[10]) if len(sys.argv)>10 else TOP
print('headtops',jy,gy)
J=feather(J,'l'); G=feather(G,'r')
for part,(x,y) in ((J,(jx,jy)),(G,(gx,gy))):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); blk=Image.new('RGBA',part.size,(0,0,0,255)); blk.putalpha(part.split()[3].point(lambda v:int(v*0.55)))
    sh.alpha_composite(blk,(max(x,0),y),(max(-x,0),0))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(40)))
    tmp=Image.new('RGBA',im.size,(0,0,0,0)); tmp.alpha_composite(part,(max(x,0),y),(max(-x,0),0)); im=Image.alpha_composite(im,tmp)
g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
for y in range(640,H): gd.line([(0,y),(W,y)],fill=(8,16,32,int(255*min(1,((y-640)/400))**1.3)))
im=Image.alpha_composite(im,g)
anton=K+'fonts/Anton-Regular.ttf'; osw=K+'fonts/Oswald-Variable.ttf'; Y=(251,211,87)
def ctext(d,txt,font,y,fill,cx=W//2,track=0):
    w=d.textlength(txt,font=font)+track*(len(txt)-1); x=cx-w/2
    for ch in txt: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+track
T=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(T)
sz=300
while True:
    fA=ImageFont.truetype(anton,sz)
    if d.textlength(big,font=fA)<=880 or sz<=150: break
    sz-=10
fO=ImageFont.truetype(osw,92); fO.set_variation_by_axes([500])
ctext(d,big,fA,165+int((300-sz)*1.25),Y)
ctext(d,l1,fO,515,(255,255,255),track=3)
if l2: ctext(d,l2,fO,620,(255,255,255),track=3)
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(T.split()[3].point(lambda v:int(v*0.6))); sh=sh.filter(ImageFilter.GaussianBlur(18))
im=Image.alpha_composite(im,sh); im=Image.alpha_composite(im,T)
d=ImageDraw.Draw(im); fS=ImageFont.truetype(anton,64); fN=ImageFont.truetype(osw,30); fN.set_variation_by_axes([400])
ctext(d,'IN THE CHAIR',fS,885,Y,track=2); ctext(d,'WITH GEORGE DARGHAM',fN,968,(255,255,255),track=6)
lg=Image.open(K+'hyperframes/logoend/assets/of4s-mark.png').convert('RGBA'); w=200; lg=lg.resize((w,int(lg.height*w/lg.width)),Image.LANCZOS); im.alpha_composite(lg,((W-w)//2,70))
im.convert('RGB').save(out,quality=94)
