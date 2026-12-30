import numpy as np,subprocess,soundfile as sf
SR=44100
ld=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def words(y,t0):
    h=441;y=y[int(t0*SR):];r=np.array([20*np.log10(np.sqrt((y[k:k+h]**2).mean())+1e-6) for k in range(0,len(y)-h,h)])
    on=r>r.max()-32;seg=[];s=None
    for i,o in enumerate(list(on)+[False]*13):
        if o:
            if s is None:s=i
            last=i
        elif s is not None and i-last>9:
            if last-s>8:seg.append((s,last+1))
            s=None
    return y,seg,h
T=[0.18,1.04,1.78]
import sys
for f,t0,out in [('t3.mp3',4.05,'A'),('t5.mp3',3.0,'B'),('t1.mp3',0,'C')]:
    y,seg,h=words(ld(f),t0);print(f,[(round(a*.01+t0,2),round(b*.01+t0,2)) for a,b in seg])
    if len(seg)!=3:continue
    o=np.zeros(int(2.6*SR))
    for (a,b),t in zip(seg,T):
        a=max(0,a*h-int(.03*SR));w=y[a:b*h+int(.05*SR)].copy();n=int(.02*SR);w[:n]*=np.linspace(0,1,n);n=int(.05*SR);w[-n:]*=np.linspace(1,0,n)
        s=int((t-.03)*SR);o[s:s+len(w)]+=w
    sf.write(out+'.wav',o/abs(o).max()*.8,SR)
