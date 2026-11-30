import sys,json,numpy as np; from scipy.io import wavfile
from faster_whisper import WhisperModel
sr,a=wavfile.read(sys.argv[1]); a=a.astype(np.float32)
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
for spec in sys.argv[2:]:
    parts=[tuple(map(float,p.split(':'))) for p in spec.split('+')]
    y=np.concatenate([a[int(s*sr):int(e*sr)] for s,e in parts]+[np.zeros(sr//2,np.float32)])
    y16=y[::3]/max(1e-6,np.abs(y).max())*0.5
    sg,_=m.transcribe(y16,beam_size=5,language='en',word_timestamps=True,condition_on_previous_text=False)
    print(spec,'=>',' '.join(f'{w.word.strip()}[{w.start:.2f}]' for z in sg for w in z.words))
