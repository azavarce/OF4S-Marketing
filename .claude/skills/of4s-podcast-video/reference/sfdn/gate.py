# §19 final gate helper: python3 -I gate.py <scratchpad> <reel key>
import json, subprocess, sys, os, numpy as np
from PIL import Image, ImageDraw
S=sys.argv[1]; RN=sys.argv[2]; CF=json.load(open(S+'/sfdn_reels.json'))[RN]; R=S+'/nr/'+RN; F=S+'/deliverables/'+CF['out']
segs=json.load(open(R+'/segs.json'))
# 1 file
pr=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_type,nb_frames,width,height','-of','json',F]))
size=int(pr['format']['size'])/1e6; print('FILE',F,'%.1f MB'%size,'dur',pr['format']['duration'],[ (s['codec_type'],s.get('nb_frames'),s.get('width'),s.get('height')) for s in pr['streams']])
assert size<380
# 2 loudness / true peak / clipped samples
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',F,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=[l for l in r.splitlines() if l.strip().startswith('I:')][-1]; P=[l for l in r.splitlines() if 'Peak:' in l][-1]
print('LOUDNESS',I.strip(),'| TRUE PEAK',P.strip())
a2=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2); a=a2.mean(1)
print('samples >= 0.99 (stereo):',int((np.abs(a2)>=0.99).sum()),'max',float(np.abs(a2).max()))
# 3 transcript of the finished file + words around every cut
import os
if not os.environ.get('SKIP_ASR'):
  from faster_whisper import WhisperModel
  m=WhisperModel('large-v3',device='cpu',compute_type='int8')
  a16=a[::3].copy()
  sg,_=m.transcribe(a16,beam_size=5,language='en',word_timestamps=True,condition_on_previous_text=False)
  W=[(w.start,w.end,w.word.strip()) for z in sg for w in z.words]
  json.dump(W,open(R+'/final_words.json','w'))
  print('TRANSCRIPT:',' '.join(w[2] for w in W))
  cuts=sorted({round(s['off'],2) for s in segs[1:]})
  print('CUTS (output s): words within ±0.6 s')
  for c in cuts:
      near=[f"{w[2]}[{w[0]:.2f}-{w[1]:.2f}]" for w in W if c-0.6<w[1] and w[0]<c+0.6]
      print(f'  {c:7.2f}',' '.join(near))
# 4 contact sheet: middle of every distinct shot + frames around the whip + end card
ts=[]
for k,s in enumerate(segs):
    d=s['nf']/30
    if s['cam']=='K': ts+= [s['off']+d*q for q in (0.1,0.5,0.9)]
    elif k==0 or segs[k-1]['cam']!=s['cam'] or d>3: ts.append(s['off']+d/2)
tot=float(pr['format']['duration']); ts.append(tot-1.0)
tiles=[]
for t in ts:
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',F,'-frames:v','1','-vf','scale=270:480','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    im=Image.frombytes('RGB',(270,480),b); ImageDraw.Draw(im).text((5,5),f'{t:.2f}',fill=(255,255,0)); tiles.append(im)
Wn=8; sh=Image.new('RGB',(Wn*270,((len(tiles)+Wn-1)//Wn)*480))
for i,im in enumerate(tiles): sh.paste(im,((i%Wn)*270,(i//Wn)*480))
sh.save(R+'/sheet_final.jpg',quality=85)
# 5 cup check: the cup area every 1 s (full res crops) so every second of blur can be looked at
log=json.load(open(R+'/cupblur_log.json')); print('CUPBLUR (file, frames, low-score frames, first box):',[(os.path.basename(x[0]),x[1],x[2],x[3]) for x in log])
crops=[]
for t in np.arange(0.5,tot-2.6,1.0):
    k=max(i for i,s in enumerate(segs) if s['off']<=t); cam=segs[k]['cam']
    if cam=='K': continue
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',F,'-frames:v','1','-vf','crop=540:860:540:1060,scale=135:215','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    if cam=='T': b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',F,'-frames:v','1','-vf','crop=540:860:400:1060,scale=135:215','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    crops.append(Image.frombytes('RGB',(135,215),b))
Wn=16; sh=Image.new('RGB',(Wn*135,((len(crops)+Wn-1)//Wn)*215))
for i,im in enumerate(crops): sh.paste(im,((i%Wn)*135,(i//Wn)*215))
sh.save(R+'/cups_final.jpg',quality=85); print('sheets',R+'/sheet_final.jpg',R+'/cups_final.jpg')
