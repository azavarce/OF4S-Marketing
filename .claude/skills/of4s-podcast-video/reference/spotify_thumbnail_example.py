# Example only: builds the Spotify 16:9 episode thumbnail (In the Chair look). Inputs: the published YouTube thumbnail, its people mask and George cutouts (cut_G_<frame>.png). Run: python spotify_thumbnail_example.py <george_frame>
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/path/to/scratchpad/'  # set to your working folder
K2='/home/user/OF4S-Marketing/.claude/skills/of4s-podcast-video/assets/'
W,H=1920,1080
def studio(base=(8,16,32),lit=(30,56,92),cx=0.5,cy=0.32,rad=0.8,vig=0.6):
    y,x=np.mgrid[0:H,0:W]; r=np.sqrt(((x/W-cx)/1.0)**2+((y/H-cy)*0.9)**2); t=np.clip(r/rad,0,1)[...,None]**1.6
    a=np.array(lit)*(1-t)+np.array(base)*t
    v=np.clip((np.sqrt((x/W-0.5)**2+(y/H-0.5)**2)-0.45)/0.35,0,1)[...,None]**1.5*vig; a=a*(1-v)
    a+=np.random.default_rng(0).normal(0,0.6,a.shape)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
pub=Image.open(D+'thumbdl/epgd.jpg').convert('RGB').resize((W,H),Image.LANCZOS)
m=Image.open(D+'thumbg/pubmask.png').resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
ppl=pub.convert('RGBA'); ppl.putalpha(m)
# split people, push to edges
L=ppl.crop((0,0,W//2-60,H)); R=ppl.crop((W//2-60,0,W,H))
def feather(part,side,n=220):
    a=np.asarray(part.split()[3]).astype(np.float32); r=np.clip(np.arange(part.width)/n,0,1) if side=='l' else np.clip((part.width-1-np.arange(part.width))/n,0,1)
    part.putalpha(Image.fromarray((a*r[None,:]**1.3).astype(np.uint8))); return part
import sys, scipy.ndimage as nd
T_=sys.argv[1] if len(sys.argv)>1 else None
if T_:
    A0=np.asarray(L.split()[3])>128; rows=np.where(A0.any(1))[0]; gtop=rows[0]; hx=np.where(A0[gtop:gtop+180].any(0))[0]; gw=hx[-1]-hx[0]; gcx=(hx[0]+hx[-1])/2
    oldG=np.asarray(L.convert('RGB')).astype(np.float32)[A0].mean(0)
    c=Image.open(D+f'thumbg/cut_G_{T_}.png'); A=np.asarray(c.split()[3])>128; ct=np.where(A.any(1))[0][0]; sc=0.4
    for _ in range(5):
        band=int(180/sc); xs=np.where(A[ct:ct+band].any(0))[0]; sc=gw/(xs[-1]-xs[0])
    scx=(xs[0]+xs[-1])/2; cs=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
    arr=np.asarray(cs).astype(np.float32); sel=arr[...,3]>128; arr[...,:3]=np.clip(arr[...,:3]*(oldG/arr[...,:3][sel].mean(0)),0,255)
    cs=Image.fromarray(arr.astype(np.uint8)); L=Image.new('RGBA',L.size,(0,0,0,0)); L.alpha_composite(cs,(0,0),(max(0,-int(gcx-scx*sc)),max(0,-int(gtop-ct*sc)))) if False else None
    tmp=Image.new('RGBA',(L.width+4000,L.height+4000),(0,0,0,0)); tmp.alpha_composite(cs,(2000+int(round(gcx-scx*sc)),2000+int(round(gtop-ct*sc)))); L=tmp.crop((2000,2000,2000+L.width,2000+L.height))
if T_:
    la=np.asarray(L).astype(np.float32); rgb=la[...,:3]*np.array([0.83,0.87,0.90]); m_=rgb[la[...,3]>128].mean(0)
    la[...,:3]=np.clip((rgb-m_)*1.10+m_,0,255); L=Image.fromarray(la.astype(np.uint8))
L=feather(L,'r'); R=feather(R,'l')
im=studio()
# soft shadow behind people
for part,x in ((L,-150),(R,W//2-60+150)):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); a=part.split()[3].point(lambda v:int(v*0.55))
    blk=Image.new('RGBA',part.size,(0,0,0,255)); blk.putalpha(a); sh.alpha_composite(blk,(max(0,x)+0,0) if x>=0 else (0,0)) if x>=0 else sh.alpha_composite(blk.crop((-x,0,part.width,H)),(0,0))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(40)))
    if x<0: im.alpha_composite(part.crop((-x,0,part.width,H)),(0,0))
    else: im.alpha_composite(part.crop((0,0,min(part.width,W-x),H)),(x,0))
# bottom fade for depth
g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
for y in range(700,H): gd.line([(0,y),(W,y)],fill=(8,16,32,int(170*((y-700)/380)**1.4)))
im=Image.alpha_composite(im,g)
F=D+'fonts/'
import glob
anton=glob.glob(D+'**/Anton-Regular.ttf',recursive=True)[0]; osw=(glob.glob(D+'**/Oswald-Variable.ttf',recursive=True)+glob.glob(D+'**/Oswald[[]wght].ttf',recursive=True))[0]
Y=(251,211,87)
def ctext(d,txt,font,y,fill,cx=W//2,track=0):
    w=d.textlength(txt,font=font)+track*(len(txt)-1); x=cx-w/2
    for ch in txt: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+track
T=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(T)
fA=ImageFont.truetype(anton,300); fO=ImageFont.truetype(osw,92); fO.set_variation_by_axes([500])
ctext(d,'$250K',fA,165,Y)
ctext(d,'INTERNET CONTRACT',fO,515,(255,255,255),track=3)
ctext(d,'MISTAKE',fO,620,(255,255,255),track=3)
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(T.split()[3].point(lambda v:int(v*0.6))); sh=sh.filter(ImageFilter.GaussianBlur(18))
im=Image.alpha_composite(im,sh); im=Image.alpha_composite(im,T)
# show lockup bottom centre + logo
d=ImageDraw.Draw(im); fS=ImageFont.truetype(anton,64); fN=ImageFont.truetype(osw,30); fN.set_variation_by_axes([400])
ctext(d,'IN THE CHAIR',fS,885,Y,track=2)
ctext(d,'WITH GEORGE DARGHAM',fN,968,(255,255,255),track=6)
lg=Image.open(K2+'hyperframes/logoend/assets/of4s-mark.png').convert('RGBA'); w=200; lg=lg.resize((w,int(lg.height*w/lg.width)),Image.LANCZOS); im.alpha_composite(lg,((W-w)//2,70))
im.convert('RGB').save(D+f'spthumb/InTheChair_E01_Spotify_thumbnail{"_G"+T_ if T_ else ""}.jpg',quality=94)
im.convert('RGB').resize((480,270),Image.LANCZOS).save(D+'spthumb/small.png')
