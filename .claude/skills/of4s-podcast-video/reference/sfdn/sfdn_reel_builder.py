# SFDN podcast (Nov 2026) · vertical reel builder · adapted from reference/martinezcid/reel_builder.py + reel_builder_hook_whip.py
# Usage: python3 -I sfdn_reel_builder.py <scratchpad> <reel key in sfdn_reels.json> [video|compose|audio|mux|all]
# Sources: master audio + Tyree camera = IMG_2538.MOV (master time); George camera = IMG_9230.MOV (time = OG(master)).
# New vs Martinez-Cid: fixed per-camera framing from the config (head position measured on gridded stills),
# per-camera grade, tracked soft blur on the Starbucks cups (cupblur.py) in the frame pipe, whip optional (K segment).
import json, subprocess, os, sys, numpy as np
from scipy.io import wavfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = sys.argv[1]; RN = sys.argv[2]; STEP = sys.argv[3] if len(sys.argv) > 3 else 'all'
sys.path.insert(0, S + '/tools'); from cupblur import CupBlur; from cablepatch import CablePatch
CF = json.load(open(S + '/sfdn_reels.json'))[RN]
R = S + '/nr/' + RN; os.makedirs(R, exist_ok=True)
FPS = 30; SR = 48000; SPF = SR // FPS
TYR = S + '/src/IMG_2538.MOV'; GEO = S + '/src/IMG_9230.MOV'
FIT = (1.7026491068146175e-05, -1.2518905625689525)          # George cam time = t + slope*t + icpt (25.5 ms drift over 25 min)
OG = lambda t: t + FIT[0] * t + FIT[1]
OUT = CF['out']
def run(c): subprocess.run(c, check=True)
def nfr(p): return int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', p]).strip())

# ---------- grade (HDR->SDR first, then per-camera correction; same on every reel) ----------
TM = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,"
      "tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
# Tyree: light temporal denoise BEFORE the lift, softer shadow lift, no sharpening (Joanne: brightening showed noise; picked option F)
GRADE = {'T': "hqdn3d=2:1.5:6:4.5,eq=brightness=0.02:contrast=1.05:saturation=1.04,curves=m='0/0 0.08/0.09 0.22/0.29 0.42/0.54 0.72/0.83 1/1',colorbalance=rm=0.03:bm=-0.02",
         'G': "eq=contrast=1.05:saturation=1.10:brightness=0.02,curves=m='0/0 0.2/0.23 0.5/0.56 0.8/0.84 1/1',colorbalance=rm=0.02:bm=-0.02"}   # Joanne picked option C (a bit lighter); no sharpening (matches Tyree)
# ---------- framing: ONE locked crop per camera for the whole reel ----------
HP = 0.20                                                            # head top at 20% of the frame on both cameras
# crop height per camera: Tyree 1400 (Joanne: 'too much table on the client's side'; 1700 showed ~20% table), George 1700
CHS = {'T': 1400, 'G': 1300}; CWS = {c: int(h * 9 / 16) // 2 * 2 for c, h in CHS.items()}   # George matched to Tyree (Joanne)
HEADTOP = {'T': 1093, 'G': 1550}
LOCK = {'T': dict(cam='T', cx=CF.get('tx', 860), top=HEADTOP['T']), 'G': dict(cam='G', cx=CF['gx'], top=HEADTOP['G']), 'S': dict(cam='S')}
# SPLIT SCREEN 'S' (George top, Tyree bottom, 6 px navy seam): used while George talks but looks down at the table
# (Joanne: never show Tyree while George asks). Halves are 1080x960; crops chosen so no Starbucks logo and no TV cable
# are in frame: Tyree x 560-1620 (cable is left of 560, cup below 1872); George x sgx0..sgx0+1100 (cups start at 1640).
SPLIT = {'T': (560, 905, 1060, 942), 'G': (CF.get('sgx0', 500), 1354, 1100, 978)}
def vf_half(cam):
    x0, y0, w, h = SPLIT[cam]
    return f"setpts=PTS-STARTPTS,fps=30,crop={w}:{h}:{x0}:{y0},scale=1080:960:flags=lanczos,{TM},{GRADE[cam]},format=rgb24"
def crop_xy(v):
    CH, CW = CHS[v['cam']], CWS[v['cam']]
    x0 = int(min(max(v['cx'] - CW / 2, 0), 2160 - CW)); y0 = int(min(max(v['top'] - HP * CH, 0), 3840 - CH)); return x0, y0
def vf(v):
    x0, y0 = crop_xy(v); CH, CW = CHS[v['cam']], CWS[v['cam']]
    return f"setpts=PTS-STARTPTS,fps=30,crop={CW}:{CH}:{x0}:{y0},scale=1080:1920:flags=lanczos,{TM},{GRADE[v['cam']]}{v.get('post','')},format=rgb24"
# cup boxes in SOURCE pixels (from keyframe template tracking over the whole shoot)
def cup_src(cam, t):
    if cam == 'T': return (1000, 1856, 232, 440) if t < 1330 else (1048, 1856, 232, 440)
    return (1744, 2264, 232, 440) if t < 447 else (1640, 2256, 232, 440)
# printed band of each cup (fraction of the cup box height): 'That first sip feeling' text + sleeve with the siren logo
BAND = {'T': (0.30, 0.80), 'G': (0.40, 0.83)}
# cup outline insets (fraction of box width; left top/bottom, right top/bottom), measured on close-ups
SHAPE = {'T': (0.07, 0.19, 0.05, 0.16), 'G': (0.08, 0.14, 0.0, 0.0)}
def cup_out(v, t):
    x0, y0 = crop_xy(v); sc = 1080 / CWS[v['cam']]; x, y, w, h = cup_src(v['cam'], t)
    return [(x - x0) * sc, (y - y0) * sc, w * sc, h * sc]

# ---------- timeline (master times) ----------
_sr, _a = wavfile.read(S + '/long/a1_dc.wav'); _a = _a.astype(np.float32)
if _a.ndim > 1: _a = _a.mean(1)
def _lv(s, e):
    n = int(.01 * _sr); return np.array([20 * np.log10(np.sqrt(np.mean(_a[i:i + n] ** 2)) + 1e-9) for i in range(int(s * _sr), int(e * _sr), n)])
def pauses(s, e, minp, keep):
    L = _lv(s, e); q = L < -42; out = []; i = 0
    while i < len(L):
        if q[i]:
            j = i
            while j < len(L) and q[j]: j += 1
            if (j - i) * 0.01 >= minp and i > 0 and j < len(L): out.append((s + i * 0.01 + keep / 2, s + j * 0.01 - keep / 2))
            i = j
        else: i += 1
    return out
T = []
for _b in CF['base']:
    name, st, en, cam = _b[:4]; _ex = _b[4] if len(_b) > 4 else {}
    if cam == 'K': T.append(('WHIP', 0.0, 0.3, dict(cam='K'))); continue
    if _ex.get('mute'):   # Joanne: 'add a bit of a pause' after a line: hold the shot a beat, voice muted, no captions
        T.append((f"{name}_{len(T)}", st, en, dict(LOCK['T' if cam == 'L' else cam], role=cam, mute=True, mute_after=st))); continue
    pc = [] if _ex.get('nocut') else pauses(st, en, 0.24, 0.20); pts = [st] + [x for c in pc for x in c] + [en]   # nocut: keep his natural pauses (Joanne: a trimmed line 'sounds cut')
    # cam 'L' = Tyree listening (his camera) under George's voice: covers every moment George looks down / at his hands
    for k in range(0, len(pts), 2): T.append((f"{name}_{len(T)}", round(pts[k], 3), round(pts[k + 1], 3), dict(LOCK['T' if cam == 'L' else cam], role=cam)))
# whip breathing room: hook's last word ends, hold 0.2 s (voice muted), 0.3 s whip, story speaker talks 0.1 s after he is on screen
KW = [k for k, (n, s, e, v) in enumerate(T) if v['cam'] == 'K']
if KW:
    _kw = KW[0]
    def _spk(t): return 20 * np.log10(np.sqrt(np.mean(_a[int(t * _sr):int(t * _sr) + int(.01 * _sr)] ** 2)) + 1e-9) > -38
    n_, s_, e_, v_ = T[_kw - 1]; _lw = max(t for t in np.arange(e_ - 0.6, e_ - 0.005, 0.01) if _spk(t)) + 0.01
    T[_kw - 1] = (n_, s_, round(_lw + 0.2, 3), dict(v_, mute_after=round(_lw + 0.03, 3)))
    n_, s_, e_, v_ = T[_kw + 1]; _fw = min(t for t in np.arange(s_, s_ + 0.6, 0.01) if _spk(t))   # from s_ only: earlier = previous phrase's tail
    T[_kw + 1] = (n_, round(max(s_, _fw - 0.1), 3), e_, v_)
    T[_kw] = (T[_kw][0], 0.0, 0.3, dict(cam='K', a_st=round(_lw + 0.2, 3), a_v=T[_kw - 1][3], b_st=round(_fw - 0.4, 3), b_v=T[_kw + 1][3]))
    print('whip: hook last word ends', round(_lw, 2), 'story first word', round(_fw, 2))
segs = [dict(name=n, st=s, en=e, v=v) for n, s, e, v in T]
acc = 0.0; f = 0; off = []
for s in segs:
    acc += s['en'] - s['st']; nf = round(acc * FPS) - f; s['nf'] = nf; off.append(f); f += nf
END0 = f; ENDF = 78; TOTALF = END0 + ENDF
json.dump([dict(name=s['name'], st=s['st'], en=s['en'], cam=s['v']['cam'], off=off[k] / FPS, nf=s['nf']) for k, s in enumerate(segs)], open(R + '/segs.json', 'w'))
print('timeline items', len(segs), 'voice length %.2f s' % (END0 / FPS))
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30']

def render(v, t0, nf, out, blur_log):
    """decode+crop+grade one camera from master time t0, blur the cup, encode exactly nf frames"""
    if v['cam'] == 'S': return render_split(t0, nf, out)
    src, ss = (TYR, t0) if v['cam'] == 'T' else (GEO, OG(t0))
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f"{ss:.4f}", '-t', f"{nf / FPS + 0.5:.3f}", '-i', src, '-vf', vf(v), '-frames:v', str(nf),
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-'] + ENC + [out], stdin=subprocess.PIPE)
    def frames():
        while True:
            b = dec.stdout.read(1080 * 1920 * 3)
            if len(b) < 1080 * 1920 * 3: return
            yield np.frombuffer(b, np.uint8).reshape(1920, 1080, 3).copy()
    cb = cups_for(v['cam'], t0)
    tracker = CupBlur(cb['tpl'], cb['box'], band=cb['band'], shape=cb['shape']) if cb else None
    src_frames = (CABLE.apply(f_) for f_ in frames()) if (v['cam'] == 'T' and CABLE) else frames()   # TV cable painted out (Joanne)
    n = 0
    for fr in (tracker.run(src_frames) if tracker else src_frames):
        enc.stdin.write(fr.tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    if tracker: blur_log.append((out, tracker.n, tracker.low, [round(c, 1) for c in tracker.track[0]] if tracker.track else None))
    return n

def _half_dec(cam, t0, nf):
    src, ss = (TYR, t0) if cam == 'T' else (GEO, OG(t0))
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f"{ss:.4f}", '-t', f"{nf / FPS + 0.5:.3f}", '-i', src, '-vf', vf_half(cam), '-frames:v', str(nf),
                             '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
def render_split(t0, nf, out):
    dg, dt = _half_dec('G', t0, nf), _half_dec('T', t0, nf); n = 0; HB = 1080 * 960 * 3
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-'] + ENC + [out], stdin=subprocess.PIPE)
    while True:
        a, b = dg.stdout.read(HB), dt.stdout.read(HB)
        if len(a) < HB or len(b) < HB: break
        fr = np.vstack([np.frombuffer(a, np.uint8).reshape(960, 1080, 3), np.frombuffer(b, np.uint8).reshape(960, 1080, 3)]).copy(); fr[957:963] = (21, 39, 63)
        enc.stdin.write(fr.tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dg.wait(); dt.wait(); return n

# cup template per camera for this reel: from a reference frame at the camera's first shot, same crop + grade
CUPS = {}   # (cam, period) -> template etc. A cup that is moved (Tyree ~1330 s) or a camera that is moved (George 447 s) gets its own reference
def period(cam, t): return (0 if t < 1330 else 1) if cam == 'T' else (0 if t < 447 else 1)
def cups_for(cam, t): return CUPS.get((cam, period(cam, t)))
def ref_frame(v, t):
    if v['cam'] == 'S':
        hs = []
        for cam in ('G', 'T'):
            src, ss = (TYR, t) if cam == 'T' else (GEO, OG(t))
            b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f"{ss:.3f}", '-i', src, '-vf', vf_half(cam), '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            hs.append(np.frombuffer(b, np.uint8).reshape(960, 1080, 3))
        fr = np.vstack(hs).copy(); fr[957:963] = (21, 39, 63); return fr
    src, ss = (TYR, t) if v['cam'] == 'T' else (GEO, OG(t))
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f"{ss:.3f}", '-i', src, '-vf', vf(v), '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(1920, 1080, 3).copy()
for cam in ('T', 'G'):
  for pr in (0, 1):
    cand = [s for s in segs if s['v']['cam'] == cam and period(cam, s['st']) == pr]
    if not cand: continue
    first = max(cand, key=lambda s: s['en'] - s['st'])           # longest shot: the cup is settled there (not mid-lift)
    t_ref = (first['st'] + first['en']) / 2
    x, y, w, h = cup_out(first['v'], t_ref)
    bx0, by0, bx1, by1 = max(0, x), max(0, y), min(1080, x + w), min(1920, y + h)
    if bx1 - bx0 < 20 or by1 - by0 < 20: print('cup not in frame for', cam, pr); continue
    fr = ref_frame(first['v'], t_ref)
    bx0, by0, bx1, by1 = int(bx0), int(by0), int(bx1), int(by1)
    # band/outline are fractions of the FULL cup; convert to the part inside the frame (tight crops cut the cup at the frame edge)
    cw_, ch_ = bx1 - bx0, by1 - by0; b0, b1 = BAND[cam]; L0, L1, R0, R1 = SHAPE[cam]
    band = ((y + b0 * h - by0) / ch_, (y + b1 * h - by0) / ch_)
    shape = ((x + L0 * w - bx0) / cw_, (x + L1 * w - bx0) / cw_, 0.0 if x + w > 1080 else R0 * w / cw_, 0.0 if x + w > 1080 else R1 * w / cw_)
    CUPS[(cam, pr)] = dict(tpl=fr[by0:by1, bx0:bx1].copy(), box=(bx0, by0, cw_, ch_), band=band, shape=shape)
    Image.fromarray(fr).resize((540, 960)).save(f"{R}/ref_{cam}{pr}.jpg"); print('cup', cam, pr, round(t_ref, 1), (bx0, by0, bx1 - bx0, by1 - by0))
CABLE = None
_ft = next((s for s in segs if s['v']['cam'] == 'T'), None)
if _ft: CABLE = CablePatch(ref_frame(_ft['v'], _ft['st'] + 0.2))   # static patch, built once per reel from Tyree's locked crop

if STEP == 'sheet':      # pre-render check: one graded + cup-blurred frame per shot (framing, lighting, blur)
    tiles = []
    for k, s in enumerate(segs):
        if s['v']['cam'] == 'K': continue
        if k > 0 and segs[k - 1]['en'] == s['st'] and segs[k - 1]['v']['cam'] == s['v']['cam']: continue
        fr = ref_frame(s['v'], (s['st'] + s['en']) / 2); cb = cups_for(s['v']['cam'], s['st'])
        if s['v']['cam'] == 'T' and CABLE: fr = CABLE.apply(fr)
        if cb: fr = next(CupBlur(cb['tpl'], cb['box'], band=cb['band'], shape=cb['shape']).run(iter([fr])))
        im = Image.fromarray(fr).resize((270, 480)); ImageDraw.Draw(im).text((6, 6), f"{s['name']} {s['st']:.1f}", fill=(255, 255, 0)); tiles.append(im)
    W = 8; sh = Image.new('RGB', (W * 270, ((len(tiles) + W - 1) // W) * 480))
    for i, im in enumerate(tiles): sh.paste(im, ((i % W) * 270, (i // W) * 480))
    sh.save(R + '/sheet_pre.jpg', quality=85); print('sheet', R + '/sheet_pre.jpg'); sys.exit(0)

if STEP in ('all', 'video'):
    parts = []; blog = []
    for k, s in enumerate(segs):
        p = f"{R}/v{k:02d}.mp4"
        if s['v']['cam'] == 'K':   # 0.3 s whip: hook shot slides out left, story shot slides in, horizontal motion blur (in RGB: yuv gave a green edge)
            v = s['v']; n = s['nf']; pa = f"{R}/wa.mp4"; pb = f"{R}/wb.mp4"
            render(v['a_v'], v['a_st'], n, pa, blog); render(v['b_v'], v['b_st'], n, pb, blog)
            run(['ffmpeg', '-v', 'error', '-y', '-i', pa, '-i', pb, '-filter_complex',
                 f"[0:v]format=gbrp[a];[1:v]format=gbrp[b];[a][b]xfade=transition=slideleft:duration={n / FPS - 1 / FPS:.4f}:offset=0,gblur=sigma=22:sigmaV=0.01,format=yuv420p,fps=30[v]",
                 '-map', '[v]', '-frames:v', str(n)] + ENC + [p])
        elif not (os.path.exists(p) and nfr(p) == s['nf']):
            got = render(s['v'], s['st'], s['nf'], p, blog)
            assert got == s['nf'] and nfr(p) == s['nf'], (p, got)
        parts.append(p); print('seg', k, s['name'], s['nf'], flush=True)
    json.dump(blog, open(R + '/cupblur_log.json', 'w'))
    run(['ffmpeg', '-v', 'error', '-y', '-i', S + '/of4s_endcard_vertical.mp4', '-frames:v', str(ENDF)] + ENC + [R + '/end.mp4'])   # approved OF4S end card
    open(R + '/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts + [R + '/end.mp4']))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', R + '/list.txt', '-c', 'copy', R + '/body.mp4'])
    assert nfr(R + '/body.mp4') == TOTALF; print('body frames', TOTALF, flush=True)

# ---------- captions (from the reel's own voice track, large-v3) ----------
t_of = lambda k, src: off[k] / FPS + (src - segs[k]['st'])
_vt = R + '/voice_words.json'
_sig = json.dumps([(s['st'], s['en'], s['nf']) for s in segs])
if not (os.path.exists(_vt) and json.load(open(_vt)).get('sig') == _sig):
    _s16, _b = wavfile.read(S + '/long/a1_16k.wav'); _b = _b.astype(np.float32) / 32768
    _y = np.zeros(int(END0 / FPS * 16000) + 16000, np.float32)
    for k, s in enumerate(segs):
        if s['v']['cam'] == 'K': continue
        i0 = int(s['st'] * 16000); n_ = int(s['nf'] / FPS * 16000); m_ = s['v'].get('mute_after')
        x = _b[i0:i0 + n_].copy()
        if m_: x[int((m_ - s['st']) * 16000):] = 0
        _y[int(off[k] / FPS * 16000):int(off[k] / FPS * 16000) + len(x)] = x
    from faster_whisper import WhisperModel
    _m = WhisperModel('large-v3', device='cpu', compute_type='int8')
    _sg, _ = _m.transcribe(_y, beam_size=5, language='en', word_timestamps=True, condition_on_previous_text=False)
    json.dump({'sig': _sig, 'w': [[w.start, w.end, w.word.strip()] for z in _sg for w in z.words]}, open(_vt, 'w'))
_VW = json.load(open(_vt))['w']
# Caption text from the punctuated, checked full-episode transcript, mapped onto the cuts (the reel-voice transcriber
# sometimes returns no punctuation/lowercase). Words whose middle falls inside a kept segment are used; the reel's
# own large-v3 transcript is still made and the finished file is re-transcribed in the gate.
if CF.get('capsrc', 'master') == 'master':
    _AW = [w for z in json.load(open(S + '/long/a1.json'))['segments'] for w in z['words']]
    _VW = []; _KS = [(k, s['st'], s['en']) for k, s in enumerate(segs) if s['v']['cam'] != 'K' and not s['v'].get('mute')]
    for w0, w1, tx in _AW:          # each word goes to the kept piece it overlaps most (word timings are rough)
        w1 = max(w1, w0 + 0.08)       # zero-length words ("I") would never overlap
        ovs = [(min(w1, e) - max(w0, a), k, a, e) for k, a, e in _KS]
        if not ovs: continue
        bo, bk, ba, be = max(ovs)
        if bo > min(0.06, 0.3 * (w1 - w0)):
            for o_, k, a, e in ovs:      # the best piece + any piece that re-uses the same source take (a hook repeated later)
                if k == bk or (o_ > 0 and abs(a - ba) < 0.3 and abs(e - be) < 0.5):
                    t0 = off[k] / FPS + max(0, w0 - a); t1 = off[k] / FPS + (min(w1, e) - a); _VW.append([t0, max(t1, t0 + 0.05), tx.strip()])
    _VW.sort()
for i, (w0, w1, tx) in enumerate(_VW):
    for f_, t_ in CF.get('fix', {}).items():
        if tx.strip(',.?') == f_: _VW[i][2] = t_ + (tx[len(tx.rstrip(',.?')):] if t_[-1] not in ',.?' else '')
_VW = [w for w in _VW if w[2].strip(',.?').lower() not in [x.lower() for x in CF.get('drop', [])]]
# phrase fixes, each checked by ear against the source (the transcriber invents/drops words at cut points):
# CF['phrases'] = [[old words...], [new words...]]; CF['lead'] = a first word dropped at t=0
_nm = lambda x: ''.join(c for c in x.lower() if c.isalnum() or c == "'").strip("'")
for old, new in CF.get('phrases', []):
    on = [_nm(x) for x in old]; i = 0
    while i <= len(_VW) - len(on):
        if [_nm(w[2]) for w in _VW[i:i + len(on)]] == on:
            t0, t1 = _VW[i][0], _VW[i + len(on) - 1][1]; d = (t1 - t0) / max(1, len(new))
            _VW[i:i + len(on)] = [[t0 + j * d, t0 + (j + 1) * d, x] for j, x in enumerate(new)]; i += len(new)
        else: i += 1
if CF.get('lead'): _VW.insert(0, [0.02, max(0.12, _VW[0][0] - 0.02), CF['lead']])
KEEPCAP = {"I", "I'm", "I've", "I'd", "I'll", "George", "Tyree", "Jason", "Joe", "Elizabeth", "Andres", "Miami", "Florida", "Nevada", "South", "San", "Diego",
           "Heat", "FSGS", "OfficeFurniture4Sale", "Office", "Furniture", "Brooklyn", "Texas", "Americans", "Donor", "Network", "February", "OPO", "OPOs", "Carolinas"}
for i in range(len(_VW) - 1):
    nx = _VW[i + 1][2]; cw = _VW[i][2]
    if nx[:1].isupper() and nx.strip(',.?!') not in KEEPCAP and cw[-1:] not in ',.?!': _VW[i][2] = cw + '.'

for k, s in enumerate(segs):
    a_ = off[k] / FPS; b_ = a_ + s['nf'] / FPS
    if s['v']['cam'] == 'K': s['w'] = []; continue
    if k > 0 and segs[k - 1]['v']['cam'] == 'K': a_ = off[k - 1] / FPS
    s['w'] = [[s['st'] + max(0, w0 - off[k] / FPS), s['st'] + (w1 - off[k] / FPS), tx] for w0, w1, tx in _VW if a_ <= (w0 + w1) / 2 < b_]
FS = S + '/fonts/schibsted-grotesk-latin-%d-normal.woff'
WHITE = (250, 248, 244); GOLD = (246, 181, 96); B = 64; K = int(B * 1.6)
HLALL = [(m.split(), sm, big, 'tier') for m, sm, big in CF['hl']]
DONE = set()
norm = lambda x: ''.join(c for c in x.lower() if c.isalnum() or c == "'").strip("'")
groups = []
# highlights are matched across the WHOLE reel (a pause cut can split "a | kidney transplant patient")
WS = [[[max(t_of(k, w[0]), off[k] / FPS + 0.02), t_of(k, w[1]), w[2]] for w in s['w']] for k, s in enumerate(segs)]
ALLW = [(k, i) for k in range(len(segs)) for i in range(len(WS[k]))]
GT = [norm(WS[k][i][2]) for k, i in ALLW]; usedg = [False] * len(ALLW); HLG = {}
for hi, (m, sm, big, sty) in enumerate(HLALL):
    m = [norm(x) for x in m]; smt = [norm(x) for x in sm.split()]; nsm = len(smt)
    for n in range(len(ALLW)):
        a0 = n - nsm
        if a0 >= 0 and GT[n:n + len(m)] == m and GT[a0:n] == smt and not any(usedg[a0:n + len(m)]):
            for q in range(a0, n + len(m)): usedg[q] = True
            HLG[a0] = (a0, n + len(m), sm, big, sty); break
gidx = {kk: g for g, kk in enumerate(ALLW)}
def plain_run(rn, k, s):
    ch = []; cur = []
    for w in rn:
        if cur and (w[0] - cur[-1][1] > 0.5 or cur[-1][2][-1] in ',.?!' or len(cur) >= 3): ch.append(cur); cur = []
        cur.append(w)
    if cur: ch.append(cur)
    i = 0
    while i < len(ch):
        if len(ch) > 1 and len(ch[i]) == 1:
            if i + 1 < len(ch) and len(ch[i + 1]) <= 3 and ch[i][0][2][-1] not in '.?!': ch[i] = ch[i] + ch.pop(i + 1); continue
            if i > 0 and len(ch[i - 1]) <= 4 and ch[i - 1][-1][2][-1] not in '.?!': ch[i - 1] = ch[i - 1] + ch.pop(i); continue
        i += 1
    for c in ch:
        txt = ' '.join(w[2] for w in c).strip(' ,.?')
        groups.append(dict(t0=c[0][0], t1=c[-1][1], kind='plain', text=txt, seg=k, cam=s['v']['cam'], endp=c[-1][2][-1] in '.?!'))
for _hk, (_a0, _b, *_r) in HLG.items():
    for _q in range(_a0 + 1, _b): usedg[_q] = 'H'
for k, s in enumerate(segs):
    ws = WS[k]; n = 0; wr = []
    while n < len(ws):
        g = gidx[(k, n)]
        if g in HLG:
            if wr: plain_run(wr, k, s); wr = []
            a, b, sm, big, sty = HLG[g]; wl = [WS[kk][ii] for kk, ii in ALLW[a:b]]; kb = ALLW[b - len(big.split())][0]
            groups.append(dict(t0=wl[0][0], tbig=wl[-len(big.split())][0], t1=wl[-1][1], kind=sty if sm else 'big', small=sm, big=big, seg=kb, cam=segs[kb]['v']['cam'], endp=wl[-1][2][-1] in '.?!'))
            # skip the highlight's words in this and the following segments
            for kk, ii in ALLW[a:b]: usedg[gidx[(kk, ii)]] = 'H'
            n += 1; continue
        if usedg[g] == 'H': n += 1; continue
        wr.append(ws[n]); n += 1
    if wr: plain_run(wr, k, s)
groups.sort(key=lambda g: g['t0'])
i = 0
while i + 1 < len(groups):
    g, nx = groups[i], groups[i + 1]
    if g['kind'] == 'plain' and not g['endp'] and len(g['text'].split()) == 1 and nx['kind'] == 'plain' and nx['t0'] - g['t1'] < 0.8 and len((g['text'] + ' ' + nx['text']).split()) <= 4:
        nx['text'] = g['text'] + ' ' + nx['text']; nx['t0'] = g['t0']; groups.pop(i); continue
    i += 1
i = 1
while i < len(groups):   # a lone word left after a pause cut joins the chunk before it (same camera, same sentence)
    g, pv = groups[i], groups[i - 1]
    if g['kind'] == 'plain' and len(g['text'].split()) == 1 and pv['kind'] == 'plain' and pv['cam'] == g['cam'] and not pv['endp'] and len(pv['text'].split()) <= 4 and g['t0'] - pv['t1'] < 0.8:
        pv['text'] = pv['text'] + ' ' + g['text']; pv['t1'] = g['t1']; pv['endp'] = g['endp']; groups.pop(i); continue
    i += 1
for i, g in enumerate(groups):
    if i + 1 < len(groups) and groups[i + 1]['t0'] <= g['t0'] + 0.25: groups[i + 1]['t0'] = g['t0'] + 0.25
for i, g in enumerate(groups):
    segend = (off[g['seg']] + segs[g['seg']]['nf']) / FPS
    e = min(max(g['t1'], g['t0'] + 0.3) + 0.45, segend if g['seg'] + 1 < len(segs) and segs[g['seg'] + 1]['st'] - segs[g['seg']]['en'] > 0.05 else 1e9)
    if i + 1 < len(groups): e = min(e, groups[i + 1]['t0'])
    g['t1'] = min(e, END0 / FPS)
av = _a
def onset(src):
    sg = av[int((src - 0.35) * _sr):int((src + 0.15) * _sr)]; n = int(0.01 * _sr)
    L = np.array([20 * np.log10(np.sqrt(np.mean(sg[q:q + n] ** 2)) + 1e-9) for q in range(0, len(sg) - n, n)])
    pk = L[25:].max(); base = np.percentile(L[:20], 20); q = 35
    while q > 0 and L[q - 1] > base + 0.5 * (pk - base): q -= 1
    return src - 0.35 + q * 0.01
for g in groups:
    if g['kind'] != 'plain':
        k = g['seg']; tb = g['tbig']; src = segs[k]['st'] + (tb - off[k] / FPS)
        g['tbig'] = max(off[k] / FPS, g['t0'], t_of(k, onset(src)) - 1 / FPS)
prev = True
for g in groups:
    if g['kind'] == 'plain' and g['text']: g['text'] = (g['text'][0].upper() + g['text'][1:]) if prev else g['text']
    elif g.get('small') and prev: g['small'] = g['small'][0].upper() + g['small'][1:]
    prev = g['endp']
for k, s in enumerate(segs):           # nothing on the whip frames
    if s['v']['cam'] == 'K':
        b0 = off[k] / FPS; b1 = b0 + s['nf'] / FPS
        for g in groups:
            if g['t0'] < b0 < g['t1']: g['t1'] = b0
        groups = [g for g in groups if not (b0 <= g['t0'] < b1)]
json.dump(groups, open(R + '/caps.json', 'w'), indent=0)

# ---------- photo cards (Joanne, Dec 2): real OF4S install photos of the client's office, from the OF4S project blog post ----------
# CF['photos'] = [{'at': 'words he says', 'paths': [...], 'each': 1.4, 'dt': 0.0}]: the first photo lands on the first word of 'at',
# the next ones snap in one after another. 4:3 paper cards (skill §7); captions move ABOVE the card; a click on each photo.
# Speaker shot: card in the lower part, below the face. Split screen: the card covers the listener's half, captions stay on the seam.
PAPER = (250, 248, 244)
def _cam_at(t):
    k = max(i for i in range(len(segs)) if off[i] / FPS <= t + 1e-6); return segs[k]['v']['cam']
CARDS = []
for ph in CF.get('photos', []):
    on = [_nm(x) for x in ph['at'].split()]
    hit = next((i for i in range(len(_VW) - len(on) + 1) if [_nm(w[2]) for w in _VW[i:i + len(on)]] == on), None)
    assert hit is not None, 'photo anchor not found: ' + ph['at']
    t = _VW[hit][0] + ph.get('dt', 0.0); each = ph.get('each', 1.4); n = len(ph['paths'])
    if ph.get('collage'):   # Joanne: 'not stacked: one on the right, one on the left... at the same time, to show the cohesion'
        hold = ph.get('hold', 1.0); POS = [(78, 990, -4), (560, 1030, 3), (300, 1146, -2)]   # (x, y, tilt): all inside the safe zone, below the chin
        for j, pth in enumerate(ph['paths']):
            x, y, r = POS[j % 3]
            CARDS.append({'t': t + j * each, 'dur': (n - j) * each + hold, 'path': pth, 'fin': True, 'fout': True, 'split': False, 'geom': (380, 285, y, x), 'rot': r})
        continue
    for j, pth in enumerate(ph['paths']):
        CARDS.append({'t': t + j * each, 'dur': each, 'path': pth, 'fin': j == 0, 'fout': j == n - 1, 'split': _cam_at(t) == 'S'})
print('photo cards', [(round(c['t'], 2), os.path.basename(c['path'])) for c in CARDS], flush=True)
# ---------- vertical B-roll (Joanne, Dec 2): her walkthrough video of the finished office, full frame, under the speaker's voice ----------
# CF['broll'] = [{'at': 'words', 'dt': 0.0, 'clips': [[path, ss, dur], ...]}]: clips play back to back from the first word of 'at';
# captions stay on top at their normal place (no face on screen); the clip's own sound is not used.
BROLL = []
for br in CF.get('broll', []):
    on = [_nm(x) for x in br['at'].split()]
    hit = next((i for i in range(len(_VW) - len(on) + 1) if [_nm(w[2]) for w in _VW[i:i + len(on)]] == on), None)
    assert hit is not None, 'broll anchor not found: ' + br['at']
    t = _VW[hit][0] + br.get('dt', 0.0)
    for pth, ss, du in br['clips']:
        out = R + '/broll_%d_%.2f_%.2f.mp4' % (len(BROLL), ss, du)
        if STEP in ('all', 'compose') and not os.path.exists(out + '.ok') or not os.path.exists(out):
            run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(du), '-i', pth, '-an', '-vf',
                 'zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,'
                 'scale=1080:1920:flags=lanczos,fps=30,eq=saturation=1.04', '-frames:v', str(int(round(du * FPS))), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out])
            open(out + '.ok', 'w').close()
        BROLL.append(dict(t0=t, t1=t + du, path=out)); t += du
print('broll', [(round(x['t0'], 2), round(x['t1'], 2)) for x in BROLL], flush=True)
class _BR:
    def __init__(self): self.cur = None; self.p = None
    def frame(self, t):
        x = next((x for x in BROLL if x['t0'] <= t < x['t1']), None)
        if x is None: return None
        if self.cur is not x:
            if self.p: self.p.kill()
            self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', x['path'], '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE); self.cur = x; self.last = None
        b = self.p.stdout.read(1080 * 1920 * 4)
        if len(b) == 1080 * 1920 * 4: self.last = Image.frombytes('RGBA', (1080, 1920), b)
        return self.last
def _ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
SAFE_BOTTOM = 1440   # skill §5: IG/TikTok safe zone = top 220, bottom 480, left 60, right 140 px (Joanne: 'make sure the pictures are within the safe zone')
def card_geom(c):   # medium cards; the paper border (14 px) ends exactly at the safe-zone bottom
    if 'geom' in c: return c['geom'][:3]
    if c['split']: pw = 420; ph = pw * 3 // 4; return pw, ph, SAFE_BOTTOM - 14 - ph      # listener's half: in the free wall space he faces (right), clear of his face
    pw = 580; ph = pw * 3 // 4; return pw, ph, SAFE_BOTTOM - 14 - ph                      # below the speaker's chin
_ci = {}
def card_frame(c, t):
    D = c['dur']
    if t < 0 or t > D: return None
    a_in = _ease(t / 0.28) if c['fin'] else 1.0; a_out = (1 - _ease((t - (D - 0.25)) / 0.25)) if (c['fout'] and t > D - 0.25) else 1.0
    a = min(a_in, a_out); dy = int(60 * (1 - a_in)); pw, ph, y1 = card_geom(c); y1 += dy; bx = 14
    x1 = c['geom'][3] if 'geom' in c else ((940 - bx - pw) if c['split'] else (1080 - pw) // 2)   # split: right edge on the safe-zone line (x 940)
    if c['path'] not in _ci:
        im = Image.open(c['path']).convert('RGB'); r = im.width / im.height
        im = im.crop(((im.width - im.height * 4 / 3) / 2, 0, (im.width + im.height * 4 / 3) / 2, im.height)) if r > 4 / 3 else im.crop((0, (im.height - im.width * 3 / 4) / 2, im.width, (im.height + im.width * 3 / 4) / 2))
        _ci[c['path']] = im
    lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    sh = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x1 - bx, y1 - bx + 16, x1 + pw + bx, y1 + ph + bx + 16], 24, fill=(0, 0, 0, int(120 * a)))
    lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(18))); d2 = ImageDraw.Draw(lay)
    d2.rounded_rectangle([x1 - bx, y1 - bx, x1 + pw + bx, y1 + ph + bx], 24, fill=PAPER + (int(255 * a),))
    pa = _ci[c['path']].resize((pw, ph), Image.LANCZOS).convert('RGBA'); m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw, ph], 14, fill=int(255 * a))
    lay.paste(pa, (x1, y1), m)
    if c.get('rot'):
        cx, cy = x1 + pw // 2, y1 + ph // 2; lay = lay.rotate(c['rot'], resample=Image.BICUBIC, center=(cx, cy))
    return lay
fonts = {}
def F(wt, sz):
    if (wt, sz) not in fonts: fonts[(wt, sz)] = ImageFont.truetype(FS % wt, sz)
    return fonts[(wt, sz)]
def layout_lines(g, show_big):
    if g['kind'] == 'plain': return [[(g['text'], B, 700, WHITE)]]
    if g['kind'] == 'big': return [[(g['big'], K, 700, GOLD)]]
    return [[(g['small'], B, 700, WHITE)]] + ([[(g['big'], K, 700, GOLD)]] if show_big else [])
_c = {}
def cap_img(g, sc, show_big, above=None):
    key = (id(g), round(sc, 3), show_big, above)
    if key in _c: return _c[key]
    W, H = 1080, 1920; lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rows = []
    full = layout_lines(g, True)
    for parts in layout_lines(g, show_big):
        parts = [(t, int(sz * sc) if c == GOLD else sz, wt, c) for t, sz, wt, c in parts]
        ws_ = [d.textlength(t, font=F(wt, sz)) for t, sz, wt, c in parts]; tw = sum(ws_)
        if tw > W * 0.70:
            q = W * 0.70 / tw; parts = [(t, int(sz * q), wt, c) for t, sz, wt, c in parts]; ws_ = [d.textlength(t, font=F(wt, sz)) for t, sz, wt, c in parts]; tw = sum(ws_)
        rows.append((parts, ws_, tw, max(p[1] for p in parts)))
    bh = sum(max(p[1] for p in r) * 1.02 for r in full)
    top = 960 - bh / 2 - 12 if g['cam'] == 'S' else min(H * 0.62 - bh / 2, H * 0.70 - bh)   # split screen: on the seam
    if above is not None and g['cam'] != 'S': top = 232   # a photo card is up on a speaker shot: no room between chin and card inside the safe zone, so the caption goes to the top (above the head), never over the card or the face
    y = top; items = []
    for parts, ws_, tw, lh in rows:
        x = (W - tw) / 2
        for (t, sz, wt, c), w in zip(parts, ws_): items.append((x, y + (lh - sz) * 0.78, t, F(wt, sz), c)); x += w
        y += lh * 1.02
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for x, yy, t, f, c in items: ds.text((x, yy + 5), t, font=f, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    for x, yy, t, f, c in items: d.text((x, yy), t, font=f, fill=c + (255,))
    im = Image.alpha_composite(sh, lay); _c[key] = im; return im

if STEP in ('all', 'compose'):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', R + '/body.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', '30', '-i', '-',
        '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto[v]', '-map', '[v]', '-frames:v', str(TOTALF), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', R + '/picture.mp4'], stdin=subprocess.PIPE)
    blank = bytes(1080 * 1920 * 4)
    _brr = _BR()
    for fi in range(TOTALF):
        t = fi / FPS; g = next((g for g in groups if g['t0'] <= t < g['t1']), None)
        up = [c for c in CARDS if c['t'] - 0.05 <= t <= c['t'] + c['dur']]
        bf = _brr.frame(t)
        if g is None and not up and bf is None: p.stdin.write(blank); continue
        im = bf.copy() if bf is not None else Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        for c in up:
            cf = card_frame(c, t - c['t'])
            if cf is not None: im = Image.alpha_composite(im, cf)
        if g is not None:
            tb = g.get('tbig', g['t0']); sb = t >= tb; age = t - tb
            sc = 1.0 + 0.12 * max(0, 1 - age / 0.10) if g['kind'] != 'plain' and sb else 1.0
            im = Image.alpha_composite(im, cap_img(g, sc, sb, (card_geom(up[0])[2] - 14) if up else None))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); assert p.returncode == 0
    assert nfr(R + '/picture.mp4') == TOTALF; print('picture ok', flush=True)

# ---------- audio ----------
def lufs(x):
    wavfile.write(R + '/_m.wav', SR, x.astype(np.float32))
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', R + '/_m.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])
def load(path, ss=0, dur=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path] + (['-t', str(dur)] if dur else []) + ['-ac', '2', '-ar', '48000', '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
if STEP in ('all', 'audio'):
    a1 = load(S + '/long/' + os.environ.get('VOICE', CF.get('voice', 'a1_fix.wav'))); N = TOTALF * SPF; voice = np.zeros((N, 2), np.float32)
    for k, s in enumerate(segs):
        if s['v']['cam'] == 'K': continue
        n = s['nf'] * SPF
        prev_c = k > 0 and abs(segs[k - 1]['en'] - s['st']) < 1e-3; next_c = k + 1 < len(segs) and abs(segs[k + 1]['st'] - s['en']) < 1e-3
        r = int(0.012 * SR); XF = int(0.02 * SR)
        # pause cuts: 40 ms equal-power crossfade between the two takes (no dip to silence); next to the whip / reel edges: short fade
        pa = XF if (k > 0 and not prev_c and segs[k - 1]['v']['cam'] != 'K') else 0
        pb = XF if (k + 1 < len(segs) and not next_c and segs[k + 1]['v']['cam'] != 'K') else 0
        i0 = int(round(s['st'] * SR)) - pa; x = a1[i0:i0 + n + pa + pb].copy()
        if 'mute_after' in s['v']:
            q = int((s['v']['mute_after'] - s['st']) * SR) + pa; x[q:q + r] *= np.linspace(1, 0, r)[:, None]; x[q + r:] = 0
        if pa: x[:2 * pa] *= np.sin(np.linspace(0, np.pi / 2, 2 * pa))[:, None]
        elif not prev_c: x[:r] *= np.linspace(0, 1, r)[:, None]
        if pb: x[-2 * pb:] *= np.cos(np.linspace(0, np.pi / 2, 2 * pb))[:, None]
        elif not next_c: x[-r:] *= np.linspace(1, 0, r)[:, None]
        p0 = max(0, off[k] * SPF - pa); x = x[(p0 - (off[k] * SPF - pa)):]
        voice[p0:p0 + len(x)] += x[:max(0, len(voice) - p0)]
    mix = np.zeros_like(voice)
    def fade(x, fi=0, fo=0):
        x = x.copy(); n = len(x)
        if fi: q = int(fi * SR); x[:q] *= np.linspace(0, 1, q)[:, None]
        if fo: q = int(fo * SR); x[n - q:] *= np.linspace(1, 0, q)[:, None]
        return x
    def put(x, t, gdb):
        i = int(round(t * SR)); x = x[:max(0, N - i)]; mix[i:i + len(x)] += x * 10 ** (gdb / 20)
    vpk = np.percentile(np.abs(voice[:END0 * SPF]), 99.9); G = lambda x, r: 20 * np.log10(r * vpk / (np.abs(x).max() + 1e-9))
    ck = load(S + '/sfx/click.mp3')
    for g in groups:
        if g['kind'] != 'plain': put(ck, g['tbig'] - 0.10, G(ck, 0.30))
    for c in CARDS: put(ck, c['t'] + 0.02, G(ck, 0.30))   # click on each photo card (Joanne)
    wh = load(S + '/sfx/whoosh_ds.mp3'); sw = load(S + '/sfx/swoosh05.mp3')
    put(wh, END0 / FPS - 0.9, G(wh, 0.22))
    if CF.get('music'):   # music: null -> no bed at all (Joanne, reel 5: 'do it without music for now')
        MUS = S + '/music/' + CF['music']
        if CF.get('music_loop'):
            ph = load(MUS, CF.get('music_ss', 0), CF['music_loop'] + 0.3); L_ = int(CF['music_loop'] * SR); xf = int(0.3 * SR)
            bed = np.zeros((N + SR, 2), np.float32); pos = 0
            while pos < len(bed):
                seg = ph[:L_ + xf].copy(); seg[:xf] *= np.linspace(0, 1, xf)[:, None] if pos else 1; seg[-xf:] *= np.linspace(1, 0, xf)[:, None]
                bed[pos:pos + len(seg)] += seg[:len(bed) - pos]; pos += L_
            bed = bed[:N]
        else:
            bed = load(MUS, CF.get('music_ss', 0))
            while len(bed) < N: bed = np.concatenate([bed, bed])
            bed = bed[:N]
        VL = lufs(voice[:END0 * SPF]); gb = VL - CF.get('beddb', 20) - lufs(bed[:20 * SR])
        t_ = np.arange(len(bed)) / SR; TE = TOTALF / FPS
        KB = [k for k, s in enumerate(segs) if s['v']['cam'] == 'K']
        # duck -5 dB once the host's question/story ends and Tyree starts answering (Joanne, Martinez-Cid)
        DT = next((off[k] / FPS for k in range(1, len(segs)) if segs[k]['v'].get('role') == 'T' and segs[k - 1]['v'].get('role') in ('G', 'L', 'S')), 0); DD = 10 ** (-5 / 20)
        if KB:
            tB = off[KB[0]] / FPS; tBe = tB + segs[KB[0]]['nf'] / FPS
            pts = [0, 0.3, tB + 0.15, tBe + 0.4] + ([DT, DT + 0.5] if DT > tBe + 0.4 else []) + [TE - 1.2, TE]
            vals = [0, 10 ** (2 / 20), 10 ** (2 / 20), 1] + ([1, DD] if DT > tBe + 0.4 else []) + [DD if DT else 1, 0]
        else:
            pts = [0, 0.4] + ([DT, DT + 0.5] if DT else []) + [TE - 1.2, TE]; vals = [0, 1] + ([1, DD] if DT else []) + [DD if DT else 1, 0]
        e = np.interp(t_, pts, vals); put(bed * e[:, None], 0, gb)
    KB = [k for k, s in enumerate(segs) if s['v']['cam'] == 'K']; tB = off[KB[0]] / FPS if KB else 0
    if KB: put(fade(sw[:int(0.45 * SR)], 0.01, 0.12), tB - 0.08, G(sw, 0.12))   # soft swoosh only on the whip (Joanne disliked whoosh+hit)
    for k in range(1, len(segs)):     # soft swoosh on each camera switch
        c0, c1 = segs[k - 1]['v']['cam'], segs[k]['v']['cam']
        if c0 != c1 and 'K' not in (c0, c1) and not {'L', 'S'} & {segs[k - 1]['v'].get('role'), segs[k]['v'].get('role')}: put(sw, off[k] / FPS - 0.18, G(sw, 0.10))
    y = voice + mix; I = lufs(y); y *= 10 ** ((-14 - I) / 20); print('mix LUFS', I, flush=True)
    wavfile.write(R + '/mix.wav', SR, y.astype(np.float32))
    run(['ffmpeg', '-v', 'error', '-y', '-i', R + '/mix.wav', '-af', 'alimiter=limit=0.72:attack=1:release=60:level=false', '-c:a', 'pcm_s16le', R + '/mix_final.wav'])
    assert len(y) == N

if STEP in ('all', 'mux'):
    out = S + '/deliverables/' + OUT; os.makedirs(os.path.dirname(out), exist_ok=True)
    run(['ffmpeg', '-v', 'error', '-y', '-i', R + '/picture.mp4', '-i', R + '/mix_final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
         '-bsf:v', 'h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1', '-movflags', '+faststart', out])
    print('OUT', out)
print('TOTAL %.2f s (%d frames), end card at %.2f' % (TOTALF / FPS, TOTALF, END0 / FPS))
