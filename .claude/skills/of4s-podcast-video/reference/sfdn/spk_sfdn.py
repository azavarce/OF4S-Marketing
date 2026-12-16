# SFDN speaker track (who is talking every 0.1 s) from George's camera STEREO balance: his side mic hears George ~2 dB louder on R.
# L-R (dB, 0.5 s window): George -4.0 +-0.9, Tyre -2.1 +-0.6 (849 labelled windows from the 7 reel scripts). Median over 1.5 s, threshold -3.3.
import sys, json, numpy as np
from scipy.io import wavfile
S = sys.argv[1]
sr, b = wavfile.read(S + '/long/cam9230_st.wav'); b = b.astype(np.float32)
sm, m = wavfile.read(S + '/long/a1_dc.wav'); m = m.astype(np.float32)
OG = lambda t: t + 1.7026e-5 * t - 1.2519
END = len(m) / sm; T = np.arange(0, END, 0.1); D = np.full(len(T), np.nan); V = np.zeros(len(T), bool)
for i, t in enumerate(T):
    mm = m[int(t * sm):int((t + 0.1) * sm)]
    if len(mm) and 20 * np.log10(np.sqrt((mm ** 2).mean()) + 1e-9) > -40: V[i] = True
    c = b[int(OG(t - 0.2) * sr):int(OG(t + 0.3) * sr)]
    if len(c) > 10: l = 20 * np.log10(np.sqrt((c ** 2).mean(0)) + 1e-9); D[i] = l[0] - l[1]
SPK = []
for i in range(len(T)):
    if not V[i]: SPK.append('-'); continue
    w = [D[j] for j in range(max(0, i - 7), min(len(T), i + 8)) if V[j] and not np.isnan(D[j])]
    SPK.append('G' if (np.median(w) if w else 0) < -3.3 else 'T')
json.dump(''.join(SPK), open(S + '/yt/speaker.json', 'w'))
if len(sys.argv) > 2:   # check against the labelled reel lines
    C = json.load(open(S + '/sfdn_reels.json')); ok = n = 0
    for r in C.values():
        for x in r['base']:
            if x[3] in ('T', 'G', 'S') and not (len(x) > 4 and isinstance(x[4], dict)):
                want = 'T' if x[3] == 'T' else 'G'
                for t in np.arange(x[1], x[2], 0.1):
                    s = SPK[int(round(t * 10))]
                    if s != '-': n += 1; ok += s == want
    print('agreement with the checked reel lines: %.1f%% of %d voiced 0.1 s steps' % (100 * ok / n, n))
