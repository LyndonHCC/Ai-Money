# mopping: voice 0 s, "Ordinary" drop on first lamp (frame 266), work sounds under the making clips. garage: voice over the making clips, drop at frame 342.
import numpy as np,soundfile as sf,subprocess,sys
N='/home/user/Ai-Dropship-/concepts/nobody-stopped/';sr=44100
def ld(p,af='anull'):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).copy()
song=ld(N+'audio/ordinary_reference_long.mp3');rms=lambda a:np.sqrt((a**2).mean()+1e-12)
def build(voice,vend,drop,total,sfx,out):
    T=int(total/30*sr);off=int((10.47-drop/30)*sr);y=np.zeros((T,2),np.float32)
    src=song[max(off,0):];p=max(-off,0);n=min(T-p,len(src));y[p:p+n]=src[:n];f=int(.6*sr);y[p:p+f]*=np.linspace(0,1,f)[:,None] if off<0 else 1
    v=ld(voice);V=np.zeros_like(y);V[:min(len(v),T)]=v[:T]
    g=np.ones(T);vr=rms(v);sp=rms(y[p:int(vend*sr)]);duck=vr*10**(-15/20)/sp;g[:int(vend*sr)]=min(duck,1)
    add=np.zeros_like(y)
    for a,b,f_,af,l in sfx:
        s=ld(N+'audio/sfx/'+f_,af);q0,q1=int(a/30*sr),int(b/30*sr);m=q1-q0;s=np.vstack([s]*4)[:m] if len(s)<m else s[:m]
        k=int(.03*sr);e=int(.06*sr);s[:k]*=np.linspace(0,1,k)[:,None];s[-e:]*=np.linspace(1,0,e)[:,None]
        s*=rms(y[q0:q1])*l/rms(s);add[q0:q1]+=s;g[q0:q1]*=.85
    m=int(.25*sr);h=np.hanning(m);g=__import__('scipy.signal').signal.fftconvolve(np.pad(g,(m//2,m-1-m//2),'edge'),h/h.sum(),'valid')
    z=y*g[:,None]+V+add;f=int(.2*sr);z[-f:]*=np.linspace(1,0,f)[:,None];sf.write('t.wav',z,sr,subtype='FLOAT')
    I=lambda f:subprocess.run(f'ffmpeg -nostats -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3',shell=True,capture_output=True,text=True).stdout
    G=-14-float(I('t.wav').split('I:')[1].split()[0])
    for _ in range(2):
        subprocess.run(f'ffmpeg -v error -y -i t.wav -af "volume={G}dB,aresample=192000,alimiter=limit=0.84:level=0,aresample=44100" {out}',shell=True);L=float(I(out).split('I:')[1].split()[0]);G+=-14-L
    print(out,'duck %.1f dB'%(20*np.log10(min(duck,1))),I(out).split())
W='atrim=5:7,lowpass=f=4000','atrim=0.7:2.7,highpass=f=300,lowpass=f=6000','atrim=10:12,highpass=f=120,lowpass=f=4500'
build('mop_voice.mp3',4.35,266,428,[(145,168,'bandsaw.mp3',W[0],.4),(201,233,'water.mp3',W[1],.5),(233,266,'orbital.mp3',W[2],.4)],'mop.wav')
build('gar_voice.mp3',11.3,342,473,[],'gar.wav')
