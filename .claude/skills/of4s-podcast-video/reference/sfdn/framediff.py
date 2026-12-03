# per-frame change score of a video (mean abs diff of 96x170 grey frames); prints frames whose change is far above their neighbours
import sys, subprocess, numpy as np
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', 'scale=96:170,format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
fps = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0; n = 96 * 170; prev = None; d = []
while True:
    b = p.stdout.read(n)
    if len(b) < n: break
    f = np.frombuffer(b, np.uint8).astype(np.float32)
    d.append(0 if prev is None else np.abs(f - prev).mean()); prev = f
d = np.array(d)
for i in range(1, len(d)):
    if d[i] > 12: print(f'{i/fps:7.2f}s frame {i}: change {d[i]:.0f}  (before {d[i-1]:.0f}, after {d[i+1] if i+1<len(d) else 0:.0f})')
