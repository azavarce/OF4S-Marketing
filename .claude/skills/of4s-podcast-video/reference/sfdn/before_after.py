# before/after lighting still for Joanne (tonemap only vs final grade); cups blurred exactly like the reels
import subprocess, numpy as np, sys
sys.path.insert(0, 'tools'); from cupblur import CupBlur
from PIL import Image, ImageDraw, ImageFont
TM=("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
    "tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
src=open('tools/sfdn_reel_builder.py').read()
def grab_dict(name): i=src.index(name+' = '); return eval(src[i+len(name)+3:src.index('}',i)+1])
GRADE=grab_dict('GRADE'); BAND=grab_dict('BAND'); SHAPE=grab_dict('SHAPE')
def grab(f,t,x0,y0,post):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-vf',f'crop=956:1700:{x0}:{y0},scale=1080:1920,{TM}{post},format=rgb24','-frames:v','1','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy()
def blur(a,cam,src_box,x0,y0):
    sc=1080/956; x,y,w,h=src_box; bx,by,bw,bh=(x-x0)*sc,(y-y0)*sc,w*sc,h*sc
    X0,Y0,X1,Y1=int(max(0,bx)),int(max(0,by)),int(min(1080,bx+bw)),int(min(1920,by+bh))
    cb=CupBlur(a[Y0:Y1,X0:X1].copy(),(X0,Y0,X1-X0,Y1-Y0),band=BAND[cam],shape=SHAPE[cam]); return next(cb.run(iter([a])))
og=1.7026e-5*1310-1.2519
T=[(blur(grab('src/IMG_2538.MOV',1340,382,753,p),'T',(1048,1856,232,440),382,753),'Tyree · '+l) for p,l in (('','before'),(','+GRADE['T'],'after'))]
G=[(blur(grab('src/IMG_9230.MOV',1310.5+og,802,1210,p),'G',(1640,2256,232,440),802,1210),'George · '+l) for p,l in (('','before'),(','+GRADE['G'],'after'))]
f=ImageFont.truetype('fonts/schibsted-grotesk-latin-700-normal.woff',34)
out=Image.new('RGB',(4*540+30,960+70),(21,39,63)); d=ImageDraw.Draw(out)
for i,(a,lab) in enumerate(T+G):
    x=i*540+(30 if i>=2 else 0); out.paste(Image.fromarray(a).resize((540,960),Image.LANCZOS),(x,70)); d.text((x+16,16),lab,font=f,fill=(250,248,244))
out.save('deliverables/SFDN_lighting_before_after.jpg',quality=90); print('ok')
