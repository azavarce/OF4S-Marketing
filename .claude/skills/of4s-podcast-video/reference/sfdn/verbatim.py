# One verbatim pass over the whole episode with large-v3-turbo, prompted to keep fillers (uh, um, you know): word timings for the filler cut list.
import sys, json, numpy as np
from scipy.io import wavfile
from faster_whisper import WhisperModel
S = sys.argv[1]
sr, a = wavfile.read(S + '/long/a1_16k.wav'); a = a.astype(np.float32) / (32768 if a.dtype == np.int16 else 1)
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
P = "Um, so, uh, we, uh, worked with the, um, the team. Uh, yeah. I, I mean, you know, it's, it's great."
sg, _ = m.transcribe(a, language='en', beam_size=5, word_timestamps=True, initial_prompt=P, condition_on_previous_text=True, vad_filter=False)
W = []
for z in sg:
    for w in z.words: W.append([round(w.start, 2), round(w.end, 2), w.word.strip(), round(w.probability, 2)])
    print(f'{z.start:.0f}', flush=True) if int(z.start) % 120 < 10 else None
json.dump(W, open(S + '/long/a1_verbatim.json', 'w'))
print('words', len(W), 'fillers', sum(1 for w in W if w[2].lower().strip(',.?!') in ('uh', 'um', 'uhm', 'er')))
