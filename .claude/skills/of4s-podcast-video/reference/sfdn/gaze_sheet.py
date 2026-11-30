# George's head every 0.5 s over a master-time range (for the "never show George looking down" check)
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
S, out, a, b, cx = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
OG = lambda t: t + 1.7026e-5 * t - 1.2519
x0 = cx - 300; y0 = 1350
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{OG(a):.3f}', '-t', f'{b - a:.3f}', '-i', S + '/src/IMG_9230.MOV', '-vf',
                      f'fps=2,crop=600:600:{x0}:{y0},scale=160:160', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 160, 160, 3)
W = 12; sh = Image.new('RGB', (W * 160, ((len(F) + W - 1) // W) * 160))
for i, f in enumerate(F):
    im = Image.fromarray(f); ImageDraw.Draw(im).text((3, 3), f'{a + i * 0.5:.1f}', fill=(255, 0, 0)); sh.paste(im, ((i % W) * 160, (i // W) * 160))
sh.save(out, quality=85); print(out, len(F))
