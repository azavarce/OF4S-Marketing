# George's shots every 0.5 s with the reel's real crop: find arms reaching / cut by the frame edge
import sys, runpy, numpy as np, subprocess
from PIL import Image, ImageDraw
S, RN = sys.argv[1], sys.argv[2]
sys.argv = ['x', S, RN, 'none']; g = runpy.run_path(S + '/tools/sfdn_reel_builder.py')
tiles = []
for s in g['segs']:
    if s['v']['cam'] != 'G': continue
    for t in np.arange(s['st'], s['en'], 0.5):
        fr = g['ref_frame'](s['v'], t); im = Image.fromarray(fr).resize((180, 320)); ImageDraw.Draw(im).text((4, 4), f'{t:.1f}', fill=(255, 0, 0)); tiles.append(im)
W = 12; sh = Image.new('RGB', (W * 180, ((len(tiles) + W - 1) // W) * 320))
for i, im in enumerate(tiles): sh.paste(im, ((i % W) * 180, (i // W) * 320))
sh.save(S + f'/stills/arms_{RN}.jpg', quality=80); print(RN, len(tiles))
