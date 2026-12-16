# prepend the cold open (one cue per line, from the checked co_words.json) to the episode SRT; idempotent
import json, re, sys
S = sys.argv[1]; P = S + '/deliverables/SFDN_08_YouTube_FullEpisode_v1_captions.srt'
W = json.load(open(S + '/yt/build/co_words.json'))
CO = [tuple(map(float, l.split())) for l in open(S + '/yt/coldopen_lines.txt')]
b = [0]; 
for s, e in CO: b.append(b[-1] + round((e + 0.25 - s) * 30) / 30)
def ts(t): ms = int(round(t * 1000)); return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)
def wrap(t, n=42):
    ws = t.split(); L = ['']
    for w in ws:
        if len(L[-1]) + len(w) + 1 > n and L[-1]: L.append(w)
        else: L[-1] = (L[-1] + ' ' + w).strip()
    return '\n'.join(L)
cues = []
for k in range(len(CO)):
    ws = [w for w in W if b[k] <= w[0] < b[k + 1]]
    txt = ' '.join(w[2] for w in ws); txt = txt[0].upper() + txt[1:]
    cues.append((ws[0][0], min(ws[-1][1] + 0.3, b[k + 1] - 0.01), txt))
body = open(P).read().strip().split('\n\n')
body = [c for c in body if int(c.split('\n')[1][:2]) * 3600 + int(c.split('\n')[1][3:5]) * 60 + int(c.split('\n')[1][6:8]) >= 34]  # drop old cold-open cues if re-run
out = ['%d\n%s --> %s\n%s' % (i + 1, ts(a), ts(e), wrap(t)) for i, (a, e, t) in enumerate(cues)]
for c in body:
    L = c.split('\n'); out.append('%d\n%s' % (len(out) + 1, '\n'.join(L[1:])))
open(P, 'w').write('\n\n'.join(out) + '\n'); print('\n\n'.join(out[:9]))
