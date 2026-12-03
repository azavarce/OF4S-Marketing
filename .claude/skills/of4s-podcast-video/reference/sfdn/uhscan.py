# find hidden "uh/um" inside long words or gaps: transcribe each window verbatim with a filler-heavy prompt
import sys, json, numpy as np; from scipy.io import wavfile; import scipy.signal as ss
from faster_whisper import WhisperModel
S=sys.argv[1]; lo,hi=float(sys.argv[2]),float(sys.argv[3])
sr,a=wavfile.read(S+'/long/a1_dc.wav'); a=a.astype(np.float32); a=a.mean(1) if a.ndim>1 else a
J=json.load(open(S+'/long/a1.json'))['segments']; ws=[w for x in J for w in x['words'] if lo<=w[0]<hi]
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
P="Uh, so, um, we, uh, worked, uh, with the, um, the team. Uh, yeah."
cands=[]
for i,w in enumerate(ws):
    if w[1]-w[0]>0.45: cands.append((w[0]-0.15,w[1]+0.1,w[2]))
    if i+1<len(ws) and ws[i+1][0]-w[1]>0.3: cands.append((w[1]-0.1,ws[i+1][0]+0.25,'GAP'+w[2]))
for s0,e0,lab in cands:
    x=ss.resample_poly(a[int(s0*sr):int(e0*sr)],16000,sr).astype(np.float32)
    seg,_=m.transcribe(x,language='en',word_timestamps=True,vad_filter=False,initial_prompt=P,condition_on_previous_text=False)
    print(f'{lab.strip():14s} {s0:.2f}-{e0:.2f} =>',' '.join(f'{v.word.strip()}[{v.start+s0:.2f}-{v.end+s0:.2f}]' for z in seg for v in z.words),flush=True)
