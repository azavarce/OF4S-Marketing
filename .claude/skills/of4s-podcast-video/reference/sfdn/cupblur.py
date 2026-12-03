"""Soft tracked blur for a branded item (SFDN podcast, Nov 2026: the Starbucks cups).

Used inside the reel builder's segment render: ffmpeg decodes + crops + grades the 4K source and pipes raw RGB
frames (1080x1920) through CupBlur.run(), which blurs the cup and pipes the frames on to the encoder.

How it works
- A template of the cup (taken from a clean reference frame rendered with the SAME crop and grade) is matched in
  every frame at half resolution inside a search window around the last position (TM_CCOEFF_NORMED).
- A match below `min_score` (hand in front of the cup, cup lifted) keeps the last good box; those frames are
  counted in `self.low` so the final gate can look at them.
- The box centre is smoothed over ~0.5 s (centred moving average, 8-frame lookahead) so the blur glides with the
  cup and never jitters.
- Blur ONLY the printed band (text + logo + sleeve), Gaussian sigma 9 px at 1080 wide, feathered mask (10 px) a little
  wider than the cup. v1 blurred the whole cup at sigma 20 and Joanne said it was too blurry (Nov 30).
"""
import collections, numpy as np, cv2


class CupBlur:
    def __init__(self, tpl_rgb, box, sigma=4, feather=3, search=60, min_score=0.55, look=8, band=(0.0, 1.0), shape=(0.06, 0.15, 0.05, 0.15)):
        """tpl_rgb: HxWx3 crop of the cup; box: (x, y, w, h) where it sits in the reference frame (output coords).
        band: (top, bottom) fraction of the cup height to blur: ONLY the printed text/logo band.
        shape: (left inset at top, left inset at bottom, right inset at top, right inset at bottom) as fractions of the
        box width, so the mask follows the tapered outline of the cup and the blur never leaves the cup.
        Joanne (Nov 30): whole-cup sigma-20 blur 'too blurry'; then 'blur with the borders of the cup and make it very
        subtle so it's not obvious' -> cup-shaped mask, sigma 5, 3 px feather inside the edge; then 'decrease the blur a bit: unreadable but not showing we blurred' -> sigma 4 (2.5-3 left 'That first sip feeling' readable)."""
        self.tg = cv2.cvtColor(cv2.resize(tpl_rgb, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
        self.x, self.y, self.w, self.h = box
        self.sigma, self.feather, self.search, self.min_score, self.look, self.band = sigma, feather, search, min_score, look, band
        self.low = 0; self.n = 0; self.track = []
        W, H = int(self.w), int(self.h); m = np.zeros((H, W), np.float32)
        L0, L1, R0, R1 = shape; y0, y1 = max(0, int(band[0] * H)), min(H, int(band[1] * H))   # band can run past a frame-cut cup
        for yy in range(y0, y1):
            f = yy / H; l = int(W * (L0 + (L1 - L0) * f)) + feather; r = int(W * (1 - (R0 + (R1 - R0) * f))) - feather
            if r > l: m[yy, l:r] = 1.0
        m = cv2.GaussianBlur(m, (0, 0), feather)
        self.mask = m[..., None]; self.pw, self.ph = W, H

    def locate(self, fr):
        g = cv2.cvtColor(cv2.resize(fr, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
        th, tw = self.tg.shape; s = self.search // 2
        x0 = max(0, int(self.x / 2) - s); y0 = max(0, int(self.y / 2) - s)
        x1 = min(g.shape[1], int(self.x / 2) + tw + s); y1 = min(g.shape[0], int(self.y / 2) + th + s)
        win = g[y0:y1, x0:x1]
        if win.shape[0] < th or win.shape[1] < tw: self.low += 1; return self.x, self.y
        r = cv2.matchTemplate(win, self.tg, cv2.TM_CCOEFF_NORMED); _, mx, _, loc = cv2.minMaxLoc(r)
        if mx < self.min_score: self.low += 1; return self.x, self.y
        self.x, self.y = (x0 + loc[0]) * 2, (y0 + loc[1]) * 2
        return self.x, self.y

    def blur(self, fr, cx, cy):
        H, W = fr.shape[:2]
        bx = int(round(cx)); by = int(round(cy))
        ax0, ay0 = max(0, bx), max(0, by); ax1, ay1 = min(W, bx + self.pw), min(H, by + self.ph)
        if ax1 <= ax0 or ay1 <= ay0: return fr
        m = self.mask[ay0 - by:ay1 - by, ax0 - bx:ax1 - bx]
        # blur a larger area so the kernel has real context at the edges
        e = int(3 * self.sigma) + 1; ex0, ey0, ex1, ey1 = max(0, ax0 - e), max(0, ay0 - e), min(W, ax1 + e), min(H, ay1 + e)
        bl = cv2.GaussianBlur(fr[ey0:ey1, ex0:ex1], (0, 0), self.sigma)[ay0 - ey0:ay1 - ey0, ax0 - ex0:ax1 - ex0]
        roi = fr[ay0:ay1, ax0:ax1].astype(np.float32)
        fr[ay0:ay1, ax0:ax1] = (roi * (1 - m) + bl.astype(np.float32) * m).astype(np.uint8)
        return fr

    def run(self, frames):
        """frames: iterator of HxWx3 uint8 RGB (writable). Yields blurred frames, same count and order."""
        buf = collections.deque(); pos = collections.deque(maxlen=2 * self.look + 1); out_i = 0; hist = []
        for fr in frames:
            hist.append(self.locate(fr)); buf.append(fr); self.n += 1
            if len(buf) > self.look:
                f0 = buf.popleft(); a = max(0, out_i - self.look); b = min(len(hist), out_i + self.look + 1)
                cx, cy = np.mean(hist[a:b], 0); self.track.append((cx, cy)); yield self.blur(f0, cx, cy); out_i += 1
        while buf:
            f0 = buf.popleft(); a = max(0, out_i - self.look); b = min(len(hist), out_i + self.look + 1)
            cx, cy = np.mean(hist[a:b], 0); self.track.append((cx, cy)); yield self.blur(f0, cx, cy); out_i += 1
