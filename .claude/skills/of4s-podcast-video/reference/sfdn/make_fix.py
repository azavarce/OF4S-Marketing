# a1_fix.wav = declipped master (a1_dc) + other-camera patch on the worst clipped stretches used in the reels
import sys, numpy as np; from scipy.io import wavfile
S=sys.argv[1]; sys.path.insert(0,S+'/tools'); import audio_repair as ar
sr,m=wavfile.read(S+'/long/a1_dc.wav'); m=m.astype(np.float32)
fit=tuple(np.load(S+'/long/fit.npy'))
y=m.copy()
for a0,a1 in [(1367.44,1369.46)]:
    t0=a0-2; cam=ar.camera_track(S+'/src/IMG_9230.MOV',fit,t0,a1+2,channel=1)
    y=ar.patch(y,a0,a1,0.0,cam,t0,m,ref_after=(a1+0.5,a1+3.0))
    seg=y[int(a0*sr):int(a1*sr)]; print('patched',a0,a1,'peak',np.abs(seg).max(),'rms dB',20*np.log10(np.sqrt((seg**2).mean())))
wavfile.write(S+'/long/a1_fix.wav',sr,y.astype(np.float32))
