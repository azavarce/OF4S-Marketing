# George's head (x centre, top) in his 2160x3840 camera, found against the plain white wall behind him (no face detector needed).
import sys, subprocess, numpy as np, json
S = sys.argv[1]; ts = [float(x) for x in sys.argv[2:]]
OG = lambda t: t + 1.7026e-5 * t - 1.2519; K = 4   # work at 540x960
def head(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{OG(t):.3f}', '-i', S + '/src/IMG_9230.MOV', '-frames:v', '1', '-vf',
                          'zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=gray,scale=540:960', '-f', 'rawvideo', '-'], capture_output=True).stdout
    g = np.frombuffer(raw, np.uint8).reshape(960, 540).astype(np.float32)
    x0, x1, y0, y1 = 200, 480, 200, 470                     # search box (src x 800-1920, y 800-1880): above the chair back and the cups
    band = g[y0:y1, x0:x1]; wall = np.median(g[y0:y1, x0:x1], axis=1, keepdims=True)   # per-row wall level (shading changes with height)
    dark = band < wall - 28
    rows = np.where(dark.sum(1) >= 6)[0]
    if len(rows) == 0: return None
    top = rows[0]; seg = dark[top:top + 15]; xs = np.where(seg.any(0))[0]
    return [int(round((x0 + xs.mean()) * K)), int((y0 + top) * K)]
out = {}
for t in ts: out[t] = head(t); print(t, out[t], flush=True)
json.dump(out, open(S + '/yt/ghead_raw.json', 'w'))
