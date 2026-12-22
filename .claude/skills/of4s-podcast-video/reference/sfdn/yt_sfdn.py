# SFDN x OF4S — YouTube full episode (16:9), adapted from reference/martinezcid/youtube_builder.py.
# Joanne's choices (Dec 15): framing v4 (yt_frames.L, heads ~13%), TV-cable patch on Tyre's single, keep the wine gift,
# cold open = her 8 lines (no word ever trimmed to fit the music: the music is placed around the voice), music A
# (nastelbom cinematic, hit on the title card), title card B, topics "How donation works x Donation myths x His transplant story",
# name tags Tyre Gray (verified on sfldonor.org/leadership) and George Dargham, show intro/end music = the podcast intro track.
# Steps: python3 -I yt_sfdn.py <scratchpad> [plan|video|compose|audio|mux|srt|all]
import json, os, sys, subprocess, numpy as np
from scipy.io import wavfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = sys.argv[1]; STEP = sys.argv[2] if len(sys.argv) > 2 else 'all'
sys.path.insert(0, S + '/tools'); import yt_frames as YF
Y = S + '/yt'; R = Y + '/build_nz'; os.makedirs(R, exist_ok=True)   # v5 no-zoom build
FPS = 30; SR = 48000; SPF = SR // FPS
TYR = S + '/src/IMG_2538.MOV'; GEO = S + '/src/IMG_9230.MOV'; OG = lambda t: t + 1.7026e-5 * t - 1.2519
def run(c): subprocess.run(c, check=True)
def nfr(p): return int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', p]).strip())
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30']
TM = YF.TM; GR = YF.GR
sm, A = wavfile.read(S + '/long/a1_dc.wav'); A = A.astype(np.float32)
if A.ndim > 1: A = A.mean(1)
_n = int(.01 * sm); LV = lambda t: 20 * np.log10(np.sqrt(np.mean(A[int(t * sm):int(t * sm) + _n] ** 2)) + 1e-9)
def tighten(s, e, minp, keep):
    lv = np.array([LV(t) for t in np.arange(s, e, 0.01)]); q = lv < -42; out = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * 0.01 > minp and i > 0 and j < len(q): out.append((s + i * 0.01 + keep / 2, s + j * 0.01 - keep / 2))
            i = j
        else: i += 1
    pts = [s] + [x for c in out for x in c] + [e]; return [(pts[k], pts[k + 1]) for k in range(0, len(pts), 2)]

# ---------- framing v5 (Joanne, Dec 16): NO ZOOM for Tyre (1:1 source px), George zoomed a little (1680 wide, so the bookshelf on the
# left never shows) and CENTRED (head at 50%); original camera lighting + light sharpen; cups back in frame -> Starbucks text blurred
# (CupBlur, as in the reels; the clear SFDN cup is the client's brand and stays); TV cables painted out with the approved v3 plate ----------
import cv2, ytcup
from cupblur import CupBlur
YF.GR.clear(); YF.GR.update({'T': 'unsharp=5:5:0.4:5:5:0', 'G': 'unsharp=5:5:0.4:5:5:0'}); GR = YF.GR
T1 = (121, 953, 1920, 1080); T2 = (455, 951, 960, 1080)          # Tyre single / Tyre half of the two-shot (1:1)
G1 = (457, 1427, 1680, 945); G2 = (721, 1409, 960, 1080)          # George at dx=dy=0 (single: 1680 -> 1920, head at 50%; half: 1:1)
GREF = (1179.5, 1297, 1550)
_GH = json.load(open(Y + '/ghead.json'))   # [[t, dx, dy], ...] smoothed head offset (source px)
_gt = np.array([r[0] for r in _GH]); _gdx = np.array([r[1] for r in _GH]); _gdy = np.array([r[2] for r in _GH])
def goff(t): return float(np.interp(t, _gt, _gdx)), float(np.interp(t, _gt, _gdy))
_HOLD = {}
def gcrop(base, t, single):
    dx, dy = _HOLD.get(round(t, 3), goff(t)); x0, y0, w, h = base
    x0 = int(min(max(x0 + dx, 215 if single else 0), 2160 - w))      # single: never left of x 215 (bookshelf + outlet)
    y0 = int(min(max(y0 + dy, 0), 3840 - h)); return (x0, y0, w, h)
# TV-cable plate (approved v3, built on the T1 crop; it lives in source px, so it fits any 1:1 Tyre crop by offset)
_PL = np.load(Y + '/cableC_P.npy'); _ML = np.load(Y + '/cableC_M.npy')
def _plate_for(crop, W, H):
    dx, dy = crop[0] - T1[0], crop[1] - T1[1]; ys0, xs0 = max(0, -dy), max(0, -dx); ye, xe = min(H, 1080 - dy), min(W, 1920 - dx)
    m = _ML[ys0 + dy:ye + dy, xs0 + dx:xe + dx]; yy, xx = np.nonzero(m > 1e-3)
    if not len(yy): return None
    a, b, c, d = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1
    return (ys0 + a, ys0 + b, xs0 + c, xs0 + d, m[a:b, c:d][..., None], _PL[ys0 + dy + a:ys0 + dy + b, xs0 + dx + c:xs0 + dx + d])
PLT = {'T1': _plate_for(T1, 1920, 1080), 'T2': _plate_for(T2, 960, 1080)}
def cable(fr, k):
    pl = PLT[k]
    if pl is None: return fr
    y0, y1, x0, x1, m, P = pl; fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - m) + P * m).astype(np.uint8); return fr
# Starbucks text: template from one clean reference frame per cup position period, box from the cup's source position
CUPREF = {('T', 0): 905.0, ('T', 1): 1400.0, ('G', 0): 300.0, ('G', 1): 700.0}
_TPL = {}
def cup_tracker(cam, t, crop, W, H):
    pr = int(t >= (1330 if cam == 'T' else 447)); X, Y_, w, h = ytcup.cup_src(cam, t); x0, y0, cw, ch = crop; sc = W / cw
    key = (cam, pr, round(sc, 4))
    if key not in _TPL:   # reference region around the cup, same scale + grade as the piece
        rx, ry = X - 40, Y_ - 40; rw, rh = min(w + 80, 2160 - rx), min(h + 80, 3840 - ry)
        rw, rh = rw - rw % 2, rh - rh % 2; img = YF.grab(cam, CUPREF[(cam, pr)], (rx, ry, rw, rh), 2 * int(round(rw * sc / 2)), 2 * int(round(rh * sc / 2))); _TPL[key] = (img, rx, ry)   # even sizes for yuv420p
    img, rx, ry = _TPL[key]
    x, y = (X - x0) * sc, (Y_ - y0) * sc; bw, bh = w * sc, h * sc
    bx0, by0, bx1, by1 = int(max(0, x)), int(max(0, y)), int(min(W, x + bw)), int(min(H, y + bh))
    if bx1 - bx0 < 20 or by1 - by0 < 20: return None
    ox, oy = int(round((x0 - rx) * sc)), int(round((y0 - ry) * sc)); tpl = img[by0 + oy:by1 + oy, bx0 + ox:bx1 + ox].copy()
    if tpl.shape[0] != by1 - by0 or tpl.shape[1] != bx1 - bx0: return None
    cw_, ch_ = bx1 - bx0, by1 - by0; b0, b1 = ytcup.BAND[cam]; L0, L1, R0, R1 = ytcup.SHAPE[cam]
    band = ((y + b0 * bh - by0) / ch_, (y + b1 * bh - by0) / ch_)
    shape = ((x + L0 * bw - bx0) / cw_, (x + L1 * bw - bx0) / cw_, 0.0 if x + bw > W else R0 * bw / cw_, 0.0 if x + bw > W else R1 * bw / cw_)
    return CupBlur(tpl, (bx0, by0, cw_, ch_), band=band, shape=shape, sigma=5 * sc)
CUPLOG = []
def frames(src, ss, d, crop, W, H, nf, cam):
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-t', f'{d:.3f}', '-i', src, '-vf', f"fps=30,{vf(cam, crop, W, H)},format=bgr24",
                            '-frames:v', str(nf), '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    for _ in range(nf):
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    dec.stdout.close(); dec.wait()
def blurred(gen, tr):
    return tr.run(gen) if tr else gen
def vf(cam, crop, W, H): x0, y0, w, h = crop; return f"crop={w}:{h}:{x0}:{y0},scale={W}:{H}:flags=lanczos,{TM},{GR[cam]}"
def piece(name, st, en, lay):
    nf = round((en - st) * FPS); p = f"{R}/{name}.mp4"
    if os.path.exists(p) and nfr(p) == nf: return p, nf
    d = nf / FPS + 0.4
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '30', '-i', '-'] + ENC + [p], stdin=subprocess.PIPE)
    if lay == 'T':
        tr = cup_tracker('T', st, T1, 1920, 1080)
        out = blurred((cable(f, 'T1') for f in frames(TYR, st, d, T1, 1920, 1080, nf, 'T')), tr)
    elif lay == 'G':
        c = gcrop(G1, st, True); tr = cup_tracker('G', st, c, 1920, 1080)
        out = blurred(frames(GEO, OG(st), d, c, 1920, 1080, nf, 'G'), tr)
    else:
        c = gcrop(G2, st, False); trT = cup_tracker('T', st, T2, 960, 1080); trG = cup_tracker('G', st, c, 960, 1080)
        tg = blurred((cable(f, 'T2') for f in frames(TYR, st, d, T2, 960, 1080, nf, 'T')), trT)
        gg = blurred(frames(GEO, OG(st), d, c, 960, 1080, nf, 'G'), trG)
        def hs():
            for a, b in zip(tg, gg):
                fr = np.hstack([a, b]); fr[:, 957:963] = (63, 39, 21); yield fr     # navy divider 0x15273f (BGR)
        out = hs(); tr = None
    n = 0
    for fr in out: enc.stdin.write(fr.tobytes()); n += 1
    enc.stdin.close(); enc.wait()
    assert nfr(p) == nf, (p, n, nf)
    return p, nf

# ---------- 1) cold open: Joanne's 8 lines, whole (never trimmed to the beat) ----------
CO_LINES = [tuple(map(float, l.split())) for l in open(Y + '/coldopen_lines.txt')]
HOLD_AFTER = 0.25    # picture holds on him a beat after each line (voice muted there)
COS = []; CO_MUTE = []
for k, (s, e) in enumerate(CO_LINES):
    COS.append((f"co{k}", s, e + HOLD_AFTER, 'T', s, e)); CO_MUTE.append((e, e + HOLD_AFTER + 0.05))
# ---------- 2) body: the whole conversation (wine gift kept), crew talk and fillers cut ----------
KEEP = [(8.00, 68.30), (181.26, 1536.20)]       # starts on "Well, hello, Tyree"; cuts the restart (first answer, "start over" crew talk, name banter) -> resumes "we were talking a little bit about your background"
CUTS = json.load(open(Y + '/cuts.json'))          # [start, end] removed: uh/um, stutters (energy-snapped, checked in the gate)
SPK = json.load(open(Y + '/speaker.json'))        # per 0.1 s: 'G' George, 'T' Tyre, '-' silence (stereo balance, 96.4% vs the reel scripts)
LOOKDOWN = [tuple(x) for x in json.load(open(Y + '/lookdown.json'))]   # George reading notes / looking down -> two-shot, never Tyre alone
def spk(t): i = int(round(t * 10)); return SPK[i] if 0 <= i < len(SPK) else '-'
_RL = [0] * len(SPK); _s0 = 0
for _k in range(1, len(SPK) + 1):
    if _k == len(SPK) or SPK[_k] != SPK[_s0]:
        for _q in range(_s0, _k): _RL[_q] = (_k - _s0) / 10
        _s0 = _k
def runlen(t): i = int(round(t * 10)); return _RL[i] if 0 <= i < len(_RL) else 0
def lay_at(t, run_start):
    sp = spk(t)
    if t < KEEP[0][0] + 7.0: return 'S'                                   # opening showcase: side by side with name tags
    if runlen(t) < 2.0: return 'S'                                       # short interjections / doubtful spots: show both
    if sp == 'G': return 'S' if any(a <= t < b for a, b in LOOKDOWN) else 'G'
    if sp == 'T':
        k = t - run_start
        return 'S' if k >= 12 and ((k - 12) % 20) < 4 else 'T'           # long answers: a 4 s two-shot every ~20 s
    return 'S'
def segs_of(a, b):
    out = []; cur = a
    for c0, c1 in sorted(CUTS):
        if c1 <= a or c0 >= b: continue
        out.append((cur, max(cur, c0))); cur = c1
    out.append((cur, b)); return [(x, y) for x, y in out if y - x > 0.05]
BODY = []
for a, b in KEEP:
    for s0, e0 in segs_of(a, b):
        for s, e in tighten(s0, e0, 0.55, 0.30):
            t = s; st = s; cur = None; rs = s
            while t < e - 1e-6:
                if cur is None: cur = lay_at(t, rs)
                l = lay_at(t, rs)
                if spk(t) != spk(t - 0.1): rs = t
                if l != cur and e - t >= 0.4 and (t - st >= 1.2 or runlen(t) >= 2.0):
                    if t - st < 0.4: cur = l
                    else: BODY.append([st, t, cur]); st = t; cur = l
                t += 0.1
            BODY.append([st, e, cur])
BODY = [tuple(x) for x in BODY if x[1] - x[0] > 0.05]
# George's framing only changes at a camera switch: hold his median offset across each run of G/S pieces
_i = 0
while _i < len(BODY):
    _j = _i
    while _j + 1 < len(BODY) and BODY[_j + 1][2] == BODY[_i][2]: _j += 1
    if BODY[_i][2] in ('G', 'S'):
        _ts = np.arange(BODY[_i][0], BODY[_j][1], 0.5); _v = (float(np.median([goff(t)[0] for t in _ts])), float(np.median([goff(t)[1] for t in _ts])))
        for _k in range(_i, _j + 1): _HOLD[round(BODY[_k][0], 3)] = _v
    _i = _j + 1
from collections import Counter
print('cold open pieces', len(COS), 'body pieces', len(BODY), 'layouts', dict(Counter(x[2] for x in BODY)),
      'body %.1f s' % sum(e - s for s, e, _ in BODY), flush=True)
if STEP == 'plan':
    json.dump(BODY, open(R + '/body_plan.json', 'w')); sys.exit()

if STEP == 'test':   # one piece per layout (cups + cable + framing check before the long render)
    done = set()
    for s_, e_, l_ in BODY:
        if l_ in done or e_ - s_ < 3: continue
        done.add(l_); print('test', l_, s_, e_, piece(f"test_{l_}_{s_:.2f}", s_, s_ + 3.0, l_), flush=True)
    for k in [('T', 905), ('G', 700)]: pass
    sys.exit()
if STEP in ('all', 'video'):
    parts = []
    for nm, s, e, lay, _, _ in COS: parts.append(piece(nm, s, e, lay))
    for i, (s, e, l) in enumerate(BODY):
        parts.append(piece(f"b_{s:.3f}_{e:.3f}_{l}", s, e, l))   # named by content, never by index (a cut shifts indices)
        if i % 50 == 0: print('body', i, '/', len(BODY), flush=True)
    json.dump([[p, n] for p, n in parts], open(R + '/parts.json', 'w'))

# ---------- timeline ----------
nCO = len(COS); coF = [round((b - a) * FPS) for _, a, b, _, _, _ in COS]; CO_F = sum(coF)
TITLEF = 90; END_F = 600; SHOWF = 198
bodyF = [round((e - s) * FPS) for s, e, _ in BODY]; BODY_F = sum(bodyF)
T0_TITLE = CO_F; T0_BODY = CO_F + TITLEF; T0_END = T0_BODY + BODY_F; TOTALF = T0_END + END_F
print('cold open %.1fs  body %.1fs  total %.1fs' % (CO_F / FPS, BODY_F / FPS, TOTALF / FPS), flush=True)

# ---------- fonts / colours ----------
FS = S + '/fonts/schibsted-grotesk-latin-%d-normal.woff'; FG = S + '/fonts/geist-sans-latin-%d-normal.woff'
fonts = {}
def F(path, wt, sz):
    k = (path, wt, sz)
    if k not in fonts: fonts[k] = ImageFont.truetype(path % wt, sz)
    return fonts[k]
N300 = (143, 169, 199); N800 = (21, 39, 63); N900 = (15, 29, 51); WHITE = (250, 248, 244); GOLD = (246, 181, 96)
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3

# ---------- cold-open captions: transcribed LINE BY LINE (one pass over joined clips invents words) ----------
def co_words():
    p = R + '/co_words.json'
    if os.path.exists(p): return json.load(open(p))
    from faster_whisper import WhisperModel; import scipy.signal as ss
    m = WhisperModel('large-v3', device='cpu', compute_type='int8'); W = []; f0 = 0
    for (nm, a, b, _, va, vb), n in zip(COS, coF):
        x = A[int(va * sm):int(vb * sm)]; y = ss.resample_poly(np.concatenate([x, np.zeros(sm // 2)]), 16000, sm).astype(np.float32); y = y / max(1e-6, np.abs(y).max()) * 0.5
        sg, _ = m.transcribe(y, beam_size=5, language='en', word_timestamps=True, condition_on_previous_text=False)
        for z in sg:
            for w in z.words: W.append([f0 / FPS + (va - a) + w.start, f0 / FPS + (va - a) + w.end, w.word.strip()])
        f0 += n
    json.dump(W, open(p, 'w')); return W
HLP = ["invincible", "14th year", "organ donor", "after death", "15 people", "eight lives", "life and death", "grief and gratitude"]
def co_groups():
    W = co_words(); norm = lambda x: ''.join(c for c in x.lower() if c.isalnum() or c == "'")
    toks = [norm(w[2]) for w in W]; gold = set()
    for ph in HLP:
        m = [norm(x) for x in ph.split()]
        for n in range(len(W)):
            if toks[n:n + len(m)] == m: gold |= set(range(n, n + len(m))); break
    G = []; cur = []
    def flush():
        if cur: G.append(dict(t0=W[cur[0]][0], t1=W[cur[-1]][1], ws=list(cur)))
    for i, w in enumerate(W):
        brk = cur and (w[0] - W[cur[-1]][1] > 0.45 or W[cur[-1]][2][-1] in ',.?!' or len(cur) >= 3 or ((i in gold) != (cur[-1] in gold)))
        if brk: flush(); cur = []
        cur.append(i)
    flush()
    for k, g in enumerate(G):
        g['gold'] = all(i in gold for i in g['ws']); g['text'] = ' '.join(W[i][2] for i in g['ws']).strip(' ,.')
        nxt = G[k + 1]['t0'] if k + 1 < len(G) else 1e9; g['t1'] = min(g['t1'] + 0.35, nxt)
        if k == 0 or W[G[k - 1]['ws'][-1]][2][-1:] in '.?!': g['text'] = g['text'][:1].upper() + g['text'][1:]
    return G
def cap16(g, sc=1.0):
    W, H = 1920, 1080; lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sz = int((88 if g['gold'] else 60) * sc); f = F(FS, 700, sz); txt = g['text']; tw = d.textlength(txt, font=f)
    if tw > W * 0.6: f = F(FS, 700, int(sz * W * 0.6 / tw)); tw = d.textlength(txt, font=f)
    x = (W - tw) / 2; y = H * 0.80 - f.size / 2
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x, y + 5), txt, font=f, fill=(0, 0, 0, 170)); sh = sh.filter(ImageFilter.GaussianBlur(9))
    d.text((x, y), txt, font=f, fill=(GOLD if g['gold'] else WHITE) + (255,)); return Image.alpha_composite(sh, lay)

# ---------- title card (Joanne picked B) ----------
TITLE1 = 'Behind the Scenes of Organ Donation'; TITLE2 = 'in South Florida'
SUB = 'with Tyre Gray, Chief Administrative & Legal Officer, South Florida Donor Network'
def title_frame():
    W, H = 1920, 1080; y = np.linspace(0, 1, H)[:, None, None]; bg = (np.array(N900) * (1 - y) + np.array(N800) * y) * np.ones((1, W, 1))
    im = Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
    f1 = F(FS, 700, 62); f2 = F(FG, 400, 26); fm = F(FS, 700, 58)
    for k, l in enumerate([TITLE1, TITLE2]):
        tw = d.textlength(l, font=f1); d.text(((W - tw) / 2, 330 + k * 78), l, font=f1, fill=WHITE)
    d.rectangle([W / 2 - 60, 520, W / 2 + 60, 523], fill=N300)
    tw = d.textlength(SUB, font=f2); d.text(((W - tw) / 2, 548), SUB, font=f2, fill=(200, 210, 224))
    parts_ = [('OF', WHITE), ('4', N300), ('S', WHITE)]; ws = [d.textlength(p, font=fm) for p, _ in parts_]; x = (W - sum(ws) + 2 * 0.03 * 58) / 2
    for (p, c), w in zip(parts_, ws): d.text((x, 690), p, font=fm, fill=c); x += w - 0.03 * 58
    return im.convert('RGB')

# ---------- showcase: name tags (Tyre left = his side of the two-shot) + IN THIS EPISODE ----------
TOPICS = ['How donation works', 'Donation myths', 'His transplant story']
TAGS = [('Tyre Gray', 'Chief Administrative & Legal Officer, South Florida Donor Network', 60), ('George Dargham', 'CEO, OfficeFurniture4Sale', 1020)]
def showcase(t):
    W, H = 1920, 1080; lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    out = 1 - ease((t - (SHOWF / FPS - 0.35)) / 0.35) if t > SHOWF / FPS - 0.35 else 1
    for k, (nm, ti, x0) in enumerate(TAGS):
        a = ease((t - 0.3 - k * 0.25) / 0.35) * out
        if a <= 0: continue
        fn = F(FS, 700, 52); ft = F(FG, 400, 30)
        if d.textlength(ti, font=ft) > 760: ft = F(FG, 400, 26)                     # long SFDN title: keep the box inside its half
        w = min(860, max(660, max(d.textlength(nm, font=fn), d.textlength(ti, font=ft)) + 110)); dx = int(-40 * (1 - a))
        y0 = 712; bh_ = 148; d.rectangle([x0 + dx, y0, x0 + dx + w, y0 + bh_], fill=N800 + (int(235 * a),)); d.rectangle([x0 + dx, y0, x0 + dx + 8, y0 + bh_], fill=N300 + (int(255 * a),))
        d.text((x0 + dx + 40, y0 + 18), nm, font=fn, fill=WHITE + (int(255 * a),)); d.text((x0 + dx + 40, y0 + 92), ti, font=ft, fill=(200, 210, 224, int(255 * a)))
    a = ease((t - 2.4) / 0.35) * out
    if a > 0:
        bw, bh = 1100, 96; bx = (W - bw) // 2; by = 900; d.rounded_rectangle([bx, by, bx + bw, by + bh], 14, fill=N900 + (int(230 * a),))
        fe = F(FG, 500, 15); e = 'IN THIS EPISODE'; d.text(((W - d.textlength(e, font=fe)) / 2, by + 12), e, font=fe, fill=N300 + (int(255 * a),))
        ft = F(FS, 700, 30); items = [(tp, ease((t - 2.8 - k * 0.35) / 0.25) * out) for k, tp in enumerate(TOPICS)]
        sep = '  ×  '; full = sep.join(tp for tp, _ in items); x = (W - d.textlength(full, font=ft)) / 2
        for k, (tp, ak) in enumerate(items):
            if k: d.text((x, by + 42), sep, font=ft, fill=N300 + (int(255 * ak),)); x += d.textlength(sep, font=ft)
            d.text((x, by + 42), tp, font=ft, fill=WHITE + (int(255 * ak),)); x += d.textlength(tp, font=ft)
    return lay

ENDSCREEN = '/home/user/OF4S-Marketing/.claude/skills/of4s-podcast-video/assets/rendered/of4s_endscreen_16x9.mp4'
if STEP in ('all', 'compose'):
    parts = json.load(open(R + '/parts.json'))
    open(R + '/co_list.txt', 'w').write(''.join(f"file '{p}'\n" for p, n in parts[:nCO]))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', R + '/co_list.txt', '-c', 'copy', R + '/co_raw.mp4'])
    G = co_groups(); blank = bytes(1920 * 1080 * 4)
    pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', R + '/co_raw.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1920x1080', '-r', '30', '-i', '-', '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto[v]', '-map', '[v]', '-frames:v', str(CO_F)] + ENC + [R + '/co.mp4'], stdin=subprocess.PIPE)
    for fi in range(CO_F):
        t = fi / FPS; g = next((g for g in G if g['t0'] <= t < g['t1']), None)
        if g is None: pp.stdin.write(blank); continue
        sc = 1 + 0.10 * max(0, 1 - (t - g['t0']) / 0.10) if g['gold'] else 1
        pp.stdin.write(cap16(g, sc).tobytes())
    pp.stdin.close(); pp.wait()
    tf = title_frame(); pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-frames:v', str(TITLEF)] + ENC + [R + '/title.mp4'], stdin=subprocess.PIPE)
    for fi in range(TITLEF): pp.stdin.write(tf.tobytes())
    pp.stdin.close(); pp.wait()
    body_ok = os.path.exists(R + '/body.mp4') and nfr(R + '/body.mp4') == BODY_F   # body unchanged -> reuse it
    if not body_ok:
     open(R + '/b_list.txt', 'w').write(''.join(f"file '{p}'\n" for p, n in parts[nCO:]))
     run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', R + '/b_list.txt', '-c', 'copy', R + '/body_raw.mp4'])
     pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', R + '/body_raw.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1920x1080', '-r', '30', '-i', '-', '-filter_complex', '[1:v]setpts=PTS-STARTPTS[o];[0:v][o]overlay=0:0:eof_action=pass:format=auto[v]', '-map', '[v]', '-frames:v', str(BODY_F)] + ENC + [R + '/body.mp4'], stdin=subprocess.PIPE)
     for fi in range(SHOWF): pp.stdin.write(showcase(fi / FPS).tobytes())
     pp.stdin.close(); pp.wait()
    run(['ffmpeg', '-v', 'error', '-y', '-i', ENDSCREEN, '-vf', 'fps=30,scale=1920:1080,format=yuv420p', '-frames:v', str(END_F), '-an'] + ENC + [R + '/end.mp4'])
    open(R + '/all.txt', 'w').write(''.join(f"file '{R}/{n}.mp4'\n" for n in ['co', 'title', 'body', 'end']))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', R + '/all.txt', '-c', 'copy', R + '/picture.mp4'])
    print('picture frames', nfr(R + '/picture.mp4'), 'expected', TOTALF, flush=True)

def load(path, ss=0, dur=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path] + (['-t', str(dur)] if dur else []) + ['-ac', '2', '-ar', '48000', '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def lufs(x):
    wavfile.write(R + '/_m.wav', SR, x.astype(np.float32))
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', R + '/_m.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])
if STEP in ('all', 'audio'):
    N = TOTALF * SPF; voice = np.zeros((N, 2), np.float32); a1 = load(S + '/long/a1_dc.wav')
    def lay_voice(segs, f0, mute=None):
        f = f0; XF = int(0.02 * SR); r = int(0.012 * SR)
        for j, (s, e) in enumerate(segs):
            n = round((e - s) * FPS) * SPF
            prev_c = j > 0 and abs(segs[j - 1][1] - s) < 1e-3; next_c = j + 1 < len(segs) and abs(segs[j + 1][0] - e) < 1e-3
            pa = XF if (j > 0 and not prev_c) else 0; pb = XF if (j + 1 < len(segs) and not next_c) else 0
            i0 = int(s * SR) - pa; x = a1[i0:i0 + n + pa + pb].copy()
            if pa: x[:2 * pa] *= np.sin(np.linspace(0, np.pi / 2, 2 * pa))[:, None]
            elif not prev_c: x[:r] *= np.linspace(0, 1, r)[:, None]
            if pb: x[-2 * pb:] *= np.cos(np.linspace(0, np.pi / 2, 2 * pb))[:, None]
            elif not next_c: x[-r:] *= np.linspace(1, 0, r)[:, None]
            for m0, m1 in (mute or []):
                q0 = max(0, int((m0 - (s - pa / SR)) * SR)); q1 = min(len(x), int((m1 - (s - pa / SR)) * SR)); rr = int(0.015 * SR)
                if q1 > q0:
                    x[q0:q1] = 0
                    if q0 >= rr and m0 > s: x[q0 - rr:q0] *= np.linspace(1, 0, rr)[:, None]
            voice[f * SPF - pa:f * SPF - pa + len(x)] += x[:len(voice) - (f * SPF - pa)]; f += round((e - s) * FPS)
    # cold open: each line is its own clip; the voice never crossfades into the next line (pa/pb only fade 12 ms at its own edges)
    f = 0
    for (nm, a, b, _, va, vb), n in zip(COS, coF):
        lay_voice([(a, b)], f, [(vb, b + 0.05)]); f += n
    lay_voice([(s, e) for s, e, _ in BODY], T0_BODY)
    VL = lufs(voice[T0_BODY * SPF:(T0_BODY + 60 * FPS) * SPF]); mix = np.zeros_like(voice)
    def put(x, t, gdb):
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[:max(0, N - i)]; mix[i:i + len(x)] += x * 10 ** (gdb / 20)
    def env(x, pts):
        t_ = np.arange(len(x)) / SR; return x * np.interp(t_, [p for p, _ in pts], [10 ** (g / 20) for _, g in pts])[:, None]
    # cold-open music (Joanne picked A): its hit (33.25 s) lands on the title card, after the last word has fully ended
    tr = load(S + '/music/nastelbom-motivation-motivation-cinematic-617063.mp3'); HIT = 33.25; tstart = T0_TITLE / FPS - HIT
    g_tr = VL - 20 - lufs(tr[int(2 * SR):int(28 * SR)])
    trx = env(tr[:int((HIT + 3.0) * SR)], [(0, 0), (HIT - 0.2, 0), (HIT, 8), (HIT + 2.6, -1), (HIT + 3.0, -60)])
    if tstart < 0: trx = trx[int(-tstart * SR):]; q = int(0.5 * SR); trx[:q] *= np.linspace(0, 1, q)[:, None]; tstart = 0
    put(trx, tstart, g_tr)
    # podcast intro music (same track every episode): starts on the showcase, ducks under the conversation, fades out
    nw = load(S + '/music/bombinsound-podcast-music-intro-ridingx27-617282.mp3'); g_nw = VL - 14 - lufs(nw[int(1 * SR):int(20 * SR)])
    nwx = env(nw[:int(40 * SR)], [(0, -60), (0.3, 0), (8.5, 0), (10.5, -10), (28, -10), (34, -60), (40, -60)])
    put(nwx, T0_TITLE / FPS, g_nw)
    nwe = env(nw[int(30 * SR):int(51 * SR)], [(0, -60), (1.0, 0), (18.5, 0), (20.5, -60), (21, -60)]); put(nwe, T0_END / FPS, g_nw + 2)
    wh = load(S + '/sfx/whoosh_ds.mp3'); vpk = np.percentile(np.abs(voice[T0_BODY * SPF:]), 99.9); G_ = lambda x, r: 20 * np.log10(r * vpk / (np.abs(x).max() + 1e-9))
    put(wh, T0_END / FPS - 0.9, G_(wh, 0.22))
    ck = load(S + '/sfx/click.mp3')
    for g in co_groups():
        if g['gold']: put(ck, g['t0'] - 0.08, G_(ck, 0.25))
    y = voice + mix; I = lufs(y[T0_BODY * SPF:]); y *= 10 ** ((-14 - I) / 20)
    wavfile.write(R + '/mix.wav', SR, y.astype(np.float32))
    run(['ffmpeg', '-v', 'error', '-y', '-i', R + '/mix.wav', '-af', 'alimiter=limit=0.68:attack=1:release=60:level=false', '-c:a', 'pcm_s16le', R + '/mix_final.wav'])
    print('music: cold open from', round(tstart, 2), 'hit/title at', round(T0_TITLE / FPS, 2), 'last cold-open word ends', round((CO_F - HOLD_AFTER * FPS) / FPS, 2), flush=True)

OUT = S + '/deliverables/SFDN_08_YouTube_FullEpisode_v2.mp4'
if STEP in ('all', 'mux'):
    run(['ffmpeg', '-v', 'error', '-y', '-i', R + '/picture.mp4', '-i', R + '/mix_final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
         '-bsf:v', 'h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1', '-movflags', '+faststart', OUT])
    print('OUT', OUT, flush=True)

if STEP in ('all', 'srt'):
    from faster_whisper import WhisperModel
    def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h:02d}:{m:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    sr16, a16 = wavfile.read(S + '/long/a1_16k.wav'); a16 = a16.astype(np.float32) / (32768 if a16.dtype == np.int16 else 1)
    y = np.concatenate([a16[int(s * 16000):int(s * 16000) + round((e - s) * FPS) * 16000 // FPS] for s, e, _ in BODY])
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
    sg, _ = m.transcribe(y, beam_size=5, language='en', word_timestamps=True, condition_on_previous_text=False)
    W = [[w.start, w.end, w.word.strip()] for z in sg for w in z.words]
    json.dump(W, open(R + '/body_words.json', 'w'))
    import re
    def fix(s):
        for a, b in [(r'\bTyree\b', 'Tyre'), (r'\bTyrese\b', 'Tyre'), (r'[Oo]ffice [Ff]urniture (for|4) [Ss]ale', 'OfficeFurniture4Sale'), (r"South Florida'?s? [Oo]wner [Nn]etwork", 'South Florida Donor Network'),
                     (r'South Florida,? Dona and Eckberg', 'South Florida Donor Network'), (r'South Florida [Dd]onor [Nn]etwork', 'South Florida Donor Network'), (r'\bSFDN\b', 'SFDN')]:
            s = re.sub(a, b, s)
        return s
    cues = []; cur = []
    for w in W:
        if cur and (len(' '.join(x[2] for x in cur + [w])) > 84 or w[0] - cur[-1][1] > 0.8 or cur[-1][2][-1] in '.?!' and len(' '.join(x[2] for x in cur)) > 30): cues.append(cur); cur = []
        cur.append(w)
    if cur: cues.append(cur)
    off = T0_BODY / FPS; out = []; prev_end = 0
    for i, c in enumerate(cues):
        txt = fix(' '.join(x[2] for x in c))
        if len(txt) > 42: sp = txt.rfind(' ', 0, len(txt) // 2 + 8); txt = txt[:sp] + '\n' + txt[sp + 1:]
        t0 = max(c[0][0] + off, prev_end + 0.001); t1 = max(t0 + 0.3, c[-1][1] + off + 0.2)
        if i + 1 < len(cues): t1 = min(t1, cues[i + 1][0][0] + off)          # never overlap the next cue (Martínez-Cid had 196 overlaps)
        out.append(f"{i + 1}\n{ts(t0)} --> {ts(t1)}\n{txt}\n"); prev_end = t1
    open(S + '/deliverables/SFDN_08_YouTube_FullEpisode_v1_captions.srt', 'w').write('\n'.join(out))
    print('srt cues', len(out), flush=True)
