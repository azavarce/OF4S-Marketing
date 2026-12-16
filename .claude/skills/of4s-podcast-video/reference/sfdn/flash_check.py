# single-frame flash finder: a frame that differs a lot from BOTH neighbours while they match each other
import sys, subprocess, numpy as np
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', 'scale=96:54,format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
n = 96 * 54; F = []
while True:
    b = p.stdout.read(n)
    if len(b) < n: break
    F.append(np.frombuffer(b, np.uint8).astype(np.float32))
F = np.array(F); print('frames', len(F))
for i in range(1, len(F) - 1):
    a = np.abs(F[i] - F[i - 1]).mean(); c = np.abs(F[i] - F[i + 1]).mean(); s = np.abs(F[i - 1] - F[i + 1]).mean()
    if a > 10 and c > 10 and s < 0.5 * min(a, c): print('FLASH %.2fs frame %d (%.0f %.0f vs %.0f)' % (i / 30, i, a, c, s))
