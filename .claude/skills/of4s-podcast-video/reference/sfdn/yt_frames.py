# YouTube 16:9 framing stills (graded like the reels). Crops are in SOURCE pixels (2160x3840 vertical iPhone).
import sys, subprocess, numpy as np, cv2
S = sys.argv[1] if len(sys.argv) > 1 and __name__ == '__main__' else '/tmp/claude-0/-home-user-OF4S-Marketing/9307d0f3-0ffd-5037-901b-bb5c6d4ef557/scratchpad'
TM = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
GR = {'T': "hqdn3d=2:1.5:6:4.5,eq=brightness=0.02:contrast=1.05:saturation=1.04,curves=m='0/0 0.08/0.09 0.22/0.29 0.42/0.54 0.72/0.83 1/1',colorbalance=rm=0.03:bm=-0.02",
      'G': "eq=contrast=1.05:saturation=1.10:brightness=0.02,curves=m='0/0 0.2/0.23 0.5/0.56 0.8/0.84 1/1',colorbalance=rm=0.02:bm=-0.02"}
SRC = {'T': S + '/src/IMG_2538.MOV', 'G': S + '/src/IMG_9230.MOV'}
OG = lambda t: t + 1.7026e-5 * t - 1.2519
def grab(cam, t, crop, W, H):
    x0, y0, w, h = crop; ts = t if cam == 'T' else OG(t)
    out = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f'{ts:.3f}', '-i', SRC[cam], '-frames:v', '1', '-vf',
        f"crop={w}:{h}:{x0}:{y0},scale={W}:{H}:flags=lanczos,{TM},{GR[cam]},format=bgr24", '-f', 'rawvideo', '-'])
    return np.frombuffer(out, np.uint8).reshape(H, W, 3).copy()
L = {'T1': ('T', (299, 989, 1440, 810)),          # APPROVED v4 (Joanne Dec 15): Tyre single, head ~13% from top, ~37% across; cable patch via cable_patch_T1_at(img, ref_y947, 56)
     'G1': ('G', (433, 1445, 1440, 810)),         # George single: same crop size (zoomed out), head ~13%, at ~60% across; bottom 2255 < cup lid 2256
     'T2': ('T', (545, 978, 780, 878)),           # two-shot halves (8:9): heads ~13%; T2 bottom 1856 = cup top
     'G2': ('G', (829, 1436, 780, 878))}          # George at 60% of his half (space between them); right edge 1609 < cup 1640
# George's head moves during the shoot (e.g. +200 px right, -56 px up at 12:22): shift his crops by his tracked head offset, only at camera switches
if __name__ == '__main__':
    tT, tG = float(sys.argv[2]), float(sys.argv[3])
    a = grab(*L['T1'][:1], tT, L['T1'][1], 1920, 1080); b = grab('G', tG, L['G1'][1], 1920, 1080)
    th = np.hstack([grab('T', tG, L['T2'][1], 960, 1080), grab('G', tG, L['G2'][1], 960, 1080)]); th[:, 957:963] = (63, 39, 21)
    for n, im in (('yt_T_single', a), ('yt_G_single', b), ('yt_twoshot', th)): cv2.imwrite(f'{S}/yt/{n}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 92])

def bezel_line(ref):
    """Per column, the first row under the TV's silver bottom edge (it slopes ~25 px across the patch)."""
    g = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY).astype(np.float32); ys = []
    for x in range(0, 480):
        col = cv2.GaussianBlur(g[190:250, max(0, x - 2):x + 3], (1, 5), 0).mean(1); d = np.diff(col)
        ys.append(190 + int(np.argmin(d)) + 2)                      # strongest bright->dark step = bezel bottom
    ys = np.array(ys, np.float32); k = np.arange(480)
    a, b = np.polyfit(k, ys, 1); return lambda x: int(round(a * x + b))

def cable_patch_T1(img, ref):
    """YouTube Tyre single (crop T1 = 299,947,1440,810 -> 1920x1080). Paints out the TV cables (x 0-310, under the sloping TV edge
    down to the soundbar top at y 310, plus a loop resting on the soundbar's top edge at x 205-262).
    Wood: tiles of the clean panel at x 312-392, each column shifted so its rows start right under the TV edge (no silver copied).
    Soundbar top edge rows 300-322 for x 0-259: tiles of its clean edge at x 140-200. Always sampled from ONE clean reference frame
    (locked camera), so his hair moving near x 400 can never be copied in."""
    out = img.astype(np.float32); rf = ref.astype(np.float32); yb = bezel_line(ref)
    def blend(x0, x1, y0, y1, patch, fe=5, top_hard=False, bottom_hard=False):
        m = np.ones((y1 - y0, x1 - x0), np.float32)
        if x0 > 0: m[:, :fe] *= np.linspace(0, 1, fe)[None]
        m[:, -fe:] *= np.linspace(1, 0, fe)[None]
        if not bottom_hard: m[-fe:, :] *= np.linspace(1, 0, fe)[:, None]
        if not top_hard: m[:fe, :] *= np.linspace(0, 1, fe)[:, None]
        m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + patch * m
    # 1) wood, from the TV edge down to the soundbar top, x 0-312
    Y0, Y1, X1 = min(yb(x) for x in range(0, 313)), 313, 312; patch = out[Y0:Y1, 0:X1].copy(); src_cols = list(range(312, 392))
    for x in range(0, X1):
        xs = src_cols[(x if (x // 80) % 2 else 79 - x % 80) % 80] if False else src_cols[(x % 160) if (x % 160) < 80 else 159 - (x % 160)]
        t0 = yb(x); s0 = yb(xs)
        for y in range(max(Y0, t0), Y1): patch[y - Y0, x] = rf[min(rf.shape[0] - 1, s0 + (y - t0)), xs]
        for y in range(Y0, max(Y0, t0)): patch[y - Y0, x] = out[y, x]   # keep the TV edge itself
    # shading: the panel gets darker toward the soundbar. Fit the real wood colour as a smooth curve of y (2nd-order, per channel)
    # on uncovered pixels (lum 50-140) of the reference in x 0-312, fit the same on the source tiles, and apply the ratio of the two
    # curves (never per-row means: rows mostly covered by cable gave streaks)
    lum = rf.mean(2); ys_, xs_ = np.mgrid[Y0:Y1, 0:X1]; okm = (lum[Y0:Y1, 0:X1] > 50) & (lum[Y0:Y1, 0:X1] < 140) & (ys_ >= np.array([yb(x) for x in range(X1)])[None] + 3)
    yy = ys_[okm]; fit_t = [np.polyfit(yy, rf[Y0:Y1, 0:X1][..., c][okm], 2) for c in range(3)]
    sy, sx = np.mgrid[Y0:Y1 + 25, 312:392]; fit_s = [np.polyfit(sy.ravel(), rf[Y0:Y1 + 25, 312:392][..., c].ravel(), 2) for c in range(3)]
    for x in range(X1):
        t0 = yb(x); xs = src_cols[(x % 160) if (x % 160) < 80 else 159 - (x % 160)]; s0 = yb(xs)
        for y in range(max(Y0, t0), Y1):
            g = [np.polyval(fit_t[c], y) / max(1, np.polyval(fit_s[c], s0 + (y - t0))) for c in range(3)]
            patch[y - Y0, x] *= np.array(g, np.float32)
    blend(0, X1, Y0, Y1, patch, fe=14, top_hard=True, bottom_hard=True)   # bottom meets the rebuilt soundbar edge (no fade back to the cable ends)
    # 2) the soundbar's own top edge (highlight + dark line, rows 313-322) where the loop rests on it: x 0-262, tiles of x 140-200
    e = rf[313:323, 140:200]; reps = np.concatenate([e if k % 2 else e[:, ::-1] for k in range(6)], 1)[:, :262]
    blend(0, 262, 309, 323, np.concatenate([rf[309:313, 140:200][:, np.r_[0:60, 59:-1:-1]].repeat(3, 1)[:, :262] if False else np.concatenate([rf[309:313, 140:200] if k % 2 else rf[309:313, 140:200][:, ::-1] for k in range(6)], 1)[:, :262], reps], 0), fe=2)
    # 3) wood right of the soundbar's end, where the loop hangs: x 252-300, rows 296-328
    w = rf[296:328, 312:360]; blend(252, 300, 296, 328, w[:, ::-1], fe=10)
    return np.clip(out, 0, 255).astype(np.uint8)

def cable_patch_T1_at(img, ref_old, d):
    """Same patch when the Tyre crop is moved DOWN by d output px (crop y0 + 3d/4 source px): pad d rows on top so the patch's
    coordinates (measured on the y0=947 crop, ref_old) still line up, patch, then drop the padding."""
    tmp = np.vstack([np.zeros((d, img.shape[1], 3), np.uint8), img])
    return cable_patch_T1(tmp, ref_old)[d:d + img.shape[0]]
