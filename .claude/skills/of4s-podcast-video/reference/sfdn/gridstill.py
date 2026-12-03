import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
S=sys.argv[1]; out=sys.argv[2]; items=sys.argv[3:]   # cam:t
tiles=[]
for it in items:
    cam,t=it.split(':'); t=float(t)
    f={'T':S+'/src/IMG_2538.MOV','G':S+'/src/IMG_9230.MOV'}[cam]; o=0 if cam=='T' else 1.7026e-5*t-1.2519
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{t+o:.3f}','-i',f,'-frames:v','1','-vf','crop=1600:1800:300:800,scale=480:540,format=rgb24','-f','rawvideo','-'],capture_output=True).stdout
    im=Image.frombytes('RGB',(480,540),raw); d=ImageDraw.Draw(im)
    for x in range(400,1900,100): X=(x-300)*0.3; d.line([(X,0),(X,540)],fill=(255,0,0) if x%500==0 else (255,200,0),width=1)
    for y in range(900,2600,100): Y=(y-800)*0.3; d.line([(0,Y),(480,Y)],fill=(255,0,0) if y%500==0 else (255,200,0),width=1)
    d.text((4,4),it,fill=(255,255,0)); tiles.append(im)
n=len(tiles); W=min(n,6); S2=Image.new('RGB',(W*480,((n+W-1)//W)*540))
for i,im in enumerate(tiles): S2.paste(im,((i%W)*480,(i//W)*540))
S2.save(out,quality=88)
