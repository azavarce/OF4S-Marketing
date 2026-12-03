import sys, json, numpy as np
from faster_whisper import WhisperModel
from scipy.io import wavfile
m=WhisperModel(sys.argv[2], device="cpu", compute_type="int8", cpu_threads=4)
_,a=wavfile.read(sys.argv[1]); a=a.astype(np.float32)/32768
kw=dict(word_timestamps=True, vad_filter=True, beam_size=5, language='en', condition_on_previous_text=False)
if len(sys.argv)>4 and sys.argv[4]=='disfl': kw['initial_prompt']="Um, uh, I, I mean, you know, so, so, like, um, the the, uh."
segs,info=m.transcribe(a, **kw)
out=[]
for s in segs:
    out.append({"start":s.start,"end":s.end,"text":s.text.strip(),"words":[[w.start,w.end,w.word] for w in s.words]})
    print(f"[{s.start:7.2f}] {s.text.strip()}", flush=True)
json.dump({"lang":info.language,"segments":out},open(sys.argv[3],"w"))
print("DONE")
