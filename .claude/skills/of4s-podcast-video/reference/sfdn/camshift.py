import numpy as np,sys
S=sys.argv[1]
def sh(a,b):
    A=np.fft.fft2(a-a.mean());B=np.fft.fft2(b-b.mean());R=A*np.conj(B);R/=np.abs(R)+1e-9
    r=np.fft.ifft2(R).real;y,x=np.unravel_index(np.argmax(r),r.shape);H,W=a.shape
    if y>H/2:y-=H
    if x>W/2:x-=W
    return x,y,r.max()
for c in ('2538','9230'):
    v=np.fromfile(f'{S}/kf/{c}.gray',np.uint8).reshape(-1,480,270).astype(np.float32); t=np.loadtxt(f'{S}/kf/{c}.t')
    bg=v[:,10:150,:]
    ref=bg[30]; prev=None; out=[]
    for i in range(len(v)):
        x,y,q=sh(bg[i],ref); out.append((t[i],x,y,q))
    out=np.array(out); np.save(f'{S}/kf/{c}_shift.npy',out)
    # report segments of constant shift
    print('CAM',c)
    seg=[out[0]]; 
    for r in out[1:]:
        if abs(r[1]-seg[-1][1])>1 or abs(r[2]-seg[-1][2])>1: print('  change at %.1f s: shift %d,%d -> %d,%d (q %.2f)'%(r[0],seg[-1][1],seg[-1][2],r[1],r[2],r[3])); seg.append(r)
