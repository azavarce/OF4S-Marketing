import sys,numpy as np; from scipy.io import wavfile
sr,a=wavfile.read(sys.argv[1]); a=a.astype(np.float32)
def lv(t): x=a[int(t*sr):int((t+0.02)*sr)]; return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
for p in sys.argv[2:]:
    c0,c1=map(float,p.split(':')); ts=np.arange(c0,c1,0.02); print(c0,' '.join(f'{lv(t):.0f}' for t in ts))
