import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import correlate, resample_poly
sys.path.insert(0,sys.argv[1]+'/tools'); import audio_repair as ar
S=sys.argv[1]
_,m=wavfile.read(S+'/long/cam2538.wav'); m=m.astype(np.float32)/32768
_,c=wavfile.read(S+'/long/cam9230_st.wav'); c=c.astype(np.float32)/32768
print('9230 ch rms dB',[round(20*np.log10(np.sqrt((c[:,i]**2).mean())),1) for i in range(c.shape[1])], 'corr L/R',np.corrcoef(c[::10,0],c[::10,1])[0,1])
cm=c.mean(1)
# coarse offset at 8 kHz over 120 s
d=6; a=m[::d][int(200*8000):int(320*8000)]; b=cm[::d]
cc=correlate(b,a,mode='valid',method='fft'); k=int(np.argmax(cc)); o=k/8000-200
print('coarse offset (cam9230 = master + o)',round(o,3))
fit=ar.fit_drift(m,cm,np.arange(30,1500,40),o)
print('fit slope,icpt',fit,'drift over 25min ms',fit[0]*1500*1000)
np.save(S+'/long/fit.npy',np.array(fit))
