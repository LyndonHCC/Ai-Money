import numpy as np,subprocess,soundfile as sf
SR=44100;L=int(4.4*SR)
def ld(f,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
db=lambda d:10**(d/20)
rms=lambda y:20*np.log10(np.sqrt(np.sort(y**2)[-len(y)//2:].mean())+1e-9)
def onset(y,a,b):
    h=220;s=y[int(a*SR):int(b*SR)];r=np.array([np.sqrt((s[k:k+h]**2).mean()) for k in range(0,len(s)-h,h)]);i=np.where(r>r.max()*db(-24))[0]
    return a+i[0]*h/SR,a+(i[-1]+1)*h/SR
T=[0.18,1.04,1.78];W=[(6.5,7.35),(7.45,8.25),(8.3,9.05)]
crowd=np.zeros(L)
for name,af,g,dl in [('adults','highpass=f=140',0,0),('kids','rubberband=pitch=1.26:formant=shifted,highpass=f=250',-4,.03),('far','rubberband=pitch=0.94,highpass=f=120,lowpass=f=5000',-6,.055)]:
    y=ld('ny.mp3',af)
    for (a,b),t in zip(W,T):
        s,e=onset(y,a,b)
        if name=='adults':print(t,round(s,2),round(e,2))
        w=y[int((s-.02)*SR):int((e+.03)*SR)].copy();n=int(.02*SR);w[:n]*=np.linspace(0,1,n);w[-2*n:]*=np.linspace(1,0,2*n)
        w*=db(-18-rms(w)+g);p=int((t-.02+dl)*SR);crowd[p:p+len(w)]+=w
# cheer 2.12-3.9 then the crowd talks and drifts off
def env(pts):x,v=zip(*pts);return db(np.interp(np.arange(L)/SR,x,v))
ch=ld('ll.mp3','highpass=f=130');c=np.zeros(L);p=int(2.1*SR);n=L-p;c[p:]=ch[int(.25*SR):int(.25*SR)+n];c*=db(-19-rms(ch[:2*SR]))*env([(0,-80),(2.1,-30),(2.22,0),(3.0,-1),(3.7,-12),(4.4,-24)])
wo=ld('sh.mp3','highpass=f=130');w=np.zeros(L);p=int(2.14*SR);k=min(len(wo)-int(.4*SR),L-p);w[p:p+k]=wo[int(.4*SR):][:k];w*=db(-21-rms(wo))*env([(0,0),(3.0,0),(3.7,-14),(4.4,-40)])
wal=ld('wal.mp3','highpass=f=130');wl=wal[30*SR:30*SR+L]*db(-36-rms(wal[30*SR:35*SR]))
rng=np.random.default_rng(1);n=int(.35*SR);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/(.07*SR));ir/=np.sqrt((ir**2).sum())
rv=lambda x,w:x+w*np.convolve(x,ir)[:len(x)]
for k in 'AB':
    v=ld(k+'.wav','highpass=f=120,lowpass=f=10000');v=np.pad(v,(0,L-len(v)));v*=db(-15.5-rms(v[:int(2.3*SR)]))
    m=rv(v,.10)+rv(crowd,.22)+rv(c,.12)+rv(w,.12)+wl
    sf.write(f'm{k}.wav',m,SR)
    if k=='A':sf.write('sceneA.wav',m,SR)
    print(k,'voice',round(rms(v[:int(2.3*SR)]),1),'crowd',round(rms(crowd[:int(2.3*SR)]),1),'peak',abs(m).max())
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'm{k}.wav','-af','volume=3dB,alimiter=limit=0.72:level=0:attack=2:release=60','-ar','44100',f'f{k}.wav'])
    print(subprocess.run(f"ffmpeg -hide_banner -i f{k}.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E 'I:|Peak:'",shell=True,capture_output=True,text=True).stdout)
