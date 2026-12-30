import subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
SR=48000
def rd(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def filt(x,k,f): return sosfiltfilt(butter(3,f,k,fs=SR,output='sos'),x)
o=rd('../eggfind/v7_reference_stem_voice.mp4');N=int(213/24*SR);o=np.pad(o,(0,max(0,N-len(o))))[:N]
db=lambda d:10**(d/20)
def rms(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
t=lambda s:int(s*SR)
# street bed: seamless loop from the quiet street part after the egg
seg=o[t(1.75):t(3.05)];L=len(seg);X=t(.25)
def loop(n):
    out=np.zeros(n+L);p=0;w=np.sin(np.linspace(0,np.pi/2,X));s=seg.copy();s[:X]*=w;s[-X:]*=w[::-1]
    while p<n: out[p:p+L]+=s;p+=L-X
    return out[:n]
bed=loop(N+X)[X:]
m=np.zeros(N)
def add(x,s,g=1.,fi=.01,fo=.02):
    x=x.copy()*g;a,b=t(fi),t(fo);x[:a]*=np.linspace(0,1,a);x[-b:]*=np.linspace(1,0,b);i=t(s);x=x[:N-i];m[i:i+len(x)]+=x
c1,c2,c3,c4,c5=[k/24 for k in (75,121,137,169,196)]
line=rd('line2.wav')
pk=lambda x,p:db(p)/np.abs(x).max()
# T1
add(filt(bed,'highpass',90)[:t(1.2)],0,db(-3),.02,.06)
add(line[:t(1.2)],0,pk(line,-3))
add(o[t(1.15):t(c1)],1.15,1.,.05,.02)            # throw, egg hit, street
# T2 crying (own native clip, same trim as picture: 1/24 s in)
cry=rd('c4.mp4')[t(1/24):];cry=filt(cry,'highpass',120);add(np.tanh(cry[:t(c2-c1)]*pk(cry,4))*.8,c1,1.,.01,.03)
car=filt(bed,'lowpass',500);add(car[t(c1):t(c2)],c1,db(-7),.02,.03)
add(filt(bed,'lowpass',350)[t(c2):t(c3)],c2,db(-13),.02,.03)
# tools from the Marcus video
add(o[t(c3):t(c4)],c3,1,.01,.02);add(o[t(c4):t(c5)],c4,1,.01,.02);add(o[t(c5):],c5,1,.01,.06)
add(filt(bed,'lowpass',350)[t(c3):],c3,db(-14),.02,.06)
import soundfile as sf
sf.write('raw.wav',m,SR)
for n,a,b in [('line',.15,1.05),('bed0',1.1,1.2),('egg',1.3,1.7),('street',2,3),('cry',c1,c2),('paint',c2,c3),('saw',c3,c4),('pour',c4,c5),('sand',c5,8.8)]: print(n,round(rms(m[t(a):t(b)]),1))
import re
# master: static gain + oversampled limiter to -14
def lufs(f):
    e=subprocess.run(['ffmpeg','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1]),re.findall(r'LRA:\s+([\d.]+)',e)[-1]
g=-14-lufs('raw.wav')[0]
for _ in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.8:level=0:attack=2:release=60,aresample=48000','-ac','2','-ar','48000','mix.wav'])
    l=lufs('mix.wav');g+=-14-l[0]
print(l)
z=rd('mix.wav');e=[rms(z[i:i+4800]) for i in range(0,len(z)-4800,4800)];print('quiet share',np.mean(np.array(e)<-45));print([int(q) for q in e])
