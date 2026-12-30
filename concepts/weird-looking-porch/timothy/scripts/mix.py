# voice at 0 s, "Ordinary" with the bass hit on the first lamp (frame 285), saw / pour / sander under their clips. Song file and alignment from church-mom-hook mix9.
import numpy as np,soundfile as sf,subprocess,sys
from scipy.signal import fftconvolve
sr=44100;fps=30;DROP,TOTAL=285,447;C='/home/user/Ai-Dropship-/concepts/';S=C+'nobody-stopped/audio/sfx/'
def ld(p,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean()+1e-12)
song=ld(sys.argv[1]);v=ld(C+'weird-looking-porch/timothy/audio/line_voice3_trimmed.wav')[:int(5.36*sr)];v[-int(.03*sr):]*=np.linspace(1,0,int(.03*sr))[:,None];N=int(TOTAL/fps*sr);y=np.zeros((N,2))
o=int(round((10.54-DROP/fps)*sr));p=max(-o,0);s=song[max(o,0):][:N-p];y[p:p+len(s)]=s;f=int(.5*sr);y[p:p+f]*=np.linspace(0,1,f)[:,None];print('song starts',p/sr,'missing at end',(N-p-len(s))/sr)
VE=len(v)/sr;V=np.zeros((N,2));V[:len(v)]=v
G=np.ones(N);duck=rms(v)*10**(-13/20)/rms(y[p+f:int(VE*sr)]);G[:int((VE+.02)*sr)]=min(duck,1);print('duck dB',20*np.log10(min(duck,1)))
add=np.zeros((N,2))
for a,b,fn,af,l in [(191,226,'bandsaw.mp3','atrim=5:7,highpass=f=120,lowpass=f=6500',.22),(226,259,'water.mp3','atrim=0.7:2.7,highpass=f=250,lowpass=f=9000',.24),(259,285,'orbital.mp3','atrim=10:12,highpass=f=450:p=2,lowpass=f=9000',.24)]:
    a0,a1=int(a/fps*sr),int(b/fps*sr);x=ld(S+fn,af)[:a1-a0];i=int(.02*sr);j=int(.05*sr);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];x*=rms(v)*l/rms(x);add[a0:a0+len(x)]+=x
hn=np.hanning(int(.12*sr));n=len(hn);G=fftconvolve(np.pad(G,(n//2,n-1-n//2),'edge'),hn/hn.sum(),'valid');z=y*G[:,None]+V+add;e=int(.2*sr);z[-e:]*=np.linspace(1,0,e)[:,None];sf.write('t.wav',z,sr,subtype='FLOAT')
I=lambda f:subprocess.run(f'ffmpeg -nostats -hide_banner -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3',shell=True,capture_output=True,text=True).stdout
A=-14-float(I('t.wav').split('I:')[1].split()[0])
for _ in range(3):
    subprocess.run(f'ffmpeg -v error -y -i t.wav -af "volume={A}dB,aresample=192000,alimiter=limit=0.84:level=0,aresample=44100" mix.wav',shell=True);A+=-14-float(I('mix.wav').split('I:')[1].split()[0])
m=sf.read('mix.wav')[0];db=lambda a,b:round(20*np.log10(rms(m[int(a*sr):int(b*sr)])),1);print(I('mix.wav').split(),'voice',db(.1,2.4),db(3.2,5.3),'drop',db(9.6,11),'end',db(13.5,14.8),'saw',db(6.5,7.4),'pour',db(7.7,8.5),'sand',db(8.8,9.4))
