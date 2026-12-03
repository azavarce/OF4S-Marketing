# close-up of the cup blur on a reel's reference frames (before | after) for each camera
import sys, runpy, numpy as np
from PIL import Image
S, RN = sys.argv[1], sys.argv[2]
sys.argv = ['x', S, RN, 'none']; g = runpy.run_path(S + '/tools/sfdn_reel_builder.py')
tiles = []
for cam in ('T', 'G'):
    seg = next((s for s in g['segs'] if s['v']['cam'] == cam), None)
    if not seg: continue
    cb = g['cups_for'](cam, seg['st'])
    if not cb: continue
    fr = g['ref_frame'](seg['v'], seg['st'] + 0.2); bl = next(g['CupBlur'](cb['tpl'], cb['box'], band=cb['band'], shape=cb['shape']).run(iter([fr.copy()])))
    x, y, w, h = cb['box']; X0, Y0, X1, Y1 = max(0, x - 80), max(0, y - 60), min(1080, x + w + 80), min(1920, y + h + 60)
    for a in (fr, bl): tiles.append(Image.fromarray(a[Y0:Y1, X0:X1]))
H = max(t.height for t in tiles); out = Image.new('RGB', (sum(t.width for t in tiles) + 10 * len(tiles), H), (21, 39, 63)); x = 0
for t in tiles: out.paste(t, (x, 0)); x += t.width + 10
out.save(S + f'/nr/{RN}/cup_closeup.jpg', quality=90); print('ok')
