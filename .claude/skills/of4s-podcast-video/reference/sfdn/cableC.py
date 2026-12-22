# Cable plate for the NO-ZOOM Tyre crop C = (121,953,1920,1080), 1:1 (coords = source px - (121,953)).
# Joanne (Dec 16): keep the silver TV frame clean and whole, keep the black soundbar, don't change the wood pattern.
# Above the soundbar: real wood copied from the clean panel right of it (x 402-495), rows aligned to the TV frame's bottom edge,
# colour matched to this spot's own wood. Under the soundbar (thin cable): only the cable pixels, filled from their own column.
# Patch: out = f*(1-M) + P*M, built once from a clean reference frame (camera locked).
import cv2, numpy as np
yb = lambda x: int(round(141 + 0.055 * x))     # silver TV frame bottom edge (measured)
st = lambda x: int(round(224 + 0.045 * x))     # soundbar top edge (measured); bar ends at x 377
XB, X1, SX0, SX1 = 377, 416, 416, 500
def build(ref):
    rf = ref.astype(np.float32); g = rf.mean(2); H, W = g.shape
    bg = cv2.medianBlur(np.clip(g, 0, 255).astype(np.uint8), 31).astype(np.float32)
    P = rf.copy(); M = np.zeros((H, W), np.float32)
    # region A: TV frame -> soundbar top (x < 377), -> row 250 right of the bar (377-402)
    bot = lambda x: st(x) + 1 if x < XB else 250
    tw = SX1 - SX0; A = np.zeros((H, W), bool)
    ybf = lambda x: 141 + 0.055 * x
    MX = np.tile(np.arange(W, dtype=np.float32), (H, 1)); MY = np.tile(np.arange(H, dtype=np.float32)[:, None], (1, W))
    for x in range(X1):
        k = (x // tw) % 2; i = x % tw; xs = SX0 + (i if k == 0 else tw - 1 - i)       # mirrored tiles: no hard seams
        t0 = yb(x) - 4; A[t0:bot(x), x] = True
        MX[t0:bot(x), x] = xs; MY[t0:bot(x), x] = np.arange(t0, bot(x)) - ybf(x) + ybf(xs)   # sub-pixel: the sloped frame edge stays smooth
    Pr = cv2.remap(rf, MX, MY, cv2.INTER_CUBIC); P[A] = Pr[A]
    # colour: fit this spot's real wood (non-cable pixels) vs y, and the copied wood vs y; apply the ratio (linear in y, per channel)
    cab = A & ((g < bg - 16) | (g > bg + 22) | (g < 38))
    Aw = A.copy()
    for x in range(X1): Aw[:yb(x) + 2, x] = False          # colour-match only the wood, not the frame edge
    yy, xx = np.nonzero(Aw & ~cab); yp, xp = np.nonzero(Aw)
    for c in range(3):
        ft = np.polyfit(yy, rf[yy, xx, c], 1); fs = np.polyfit(yp, P[yp, xp, c], 1)
        r = np.polyval(ft, yp) / np.maximum(1, np.polyval(fs, yp)); w = np.clip((X1 - xp) / 140.0, 0, 1)   # next to the source panel: no correction
        P[yp, xp, c] *= 1 + (r - 1) * w
    M[A] = 1
    # region B: thin cable under the bar (x 0-200, rows 336-404): each column's OWN wood from 66 rows lower (the grain is vertical,
    # so it continues), times the bar's shadow profile s(y) measured on the clean columns under the bar's right half (x 205-370)
    B0, B1, BX, DY = 336, 404, 200, 66
    cl = g[B0:B1 + DY, 205:370]; prof = np.array([np.median(cl[i]) for i in range(cl.shape[0])], np.float32)
    prof = cv2.GaussianBlur(prof[:, None], (1, 7), 0).ravel()
    sh = prof[:B1 - B0] / np.maximum(1, prof[DY:DY + B1 - B0])
    for y in range(B0, B1): P[y, 0:BX] = rf[y + DY, 0:BX] * sh[y - B0]
    MB = np.zeros((H, W), np.float32); MB[B0:B1, 0:BX] = 1
    for y in range(B1 - 16, B1): MB[y, :BX] *= (B1 - y) / 16.0
    for x in range(BX - 16, BX): MB[B0:B1, x] *= (BX - x) / 16.0
    # the small cable curl at the bar's bottom edge (x 150-176, rows 328-346) <- same rows just right of it
    P[328:346, 150:176] = rf[328:346, 180:206]; MB[328:346, 150:176] = 1
    M = np.maximum(M, MB)
    # feather: soft at the sides and at the soundbar, HARD at the TV frame (never blur the silver edge)
    for x in range(X1 - 12, X1): M[:, x] *= (X1 - x) / 12.0
    Mb = cv2.GaussianBlur(M, (0, 0), 1.2)
    for x in range(X1): Mb[:yb(x) - 4, x] = 0; Mb[yb(x) - 4:yb(x) + 3, x] = M[yb(x) - 4:yb(x) + 3, x]
    return np.clip(P, 0, 255), Mb
