# mix.py SONG KICK CRASH : A + crowd at 0 s, kick / stool / lamp on the picture, pour + sander under their clips, "Ordinary" bass hit on the first lamp
import numpy as np,soundfile as sf,subprocess,sys
from scipy.signal import fftconvolve
sr=44100;fps=30;DROP,TOTAL=313,445;C='/home/user/Ai-Dropship-/concepts/';S=C+'nobody-stopped/audio/sfx/';D=C+'church-kick-reveal/timothy/audio/'
def ld(p,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean()+1e-12)
N=int(TOTAL/fps*sr);KICK,CRASH=float(sys.argv[2]),float(sys.argv[3])
song=ld(sys.argv[1]);y=np.zeros((N,2));o=int(round((10.54-DROP/fps)*sr));p=max(-o,0);s=song[max(o,0):][:N-p];y[p:p+len(s)]=s;f=int(.4*sr);y[p:p+f]*=np.linspace(0,1,f)[:,None]
SR0=rms(y[int(4.5*sr):int(10*sr)]);print('song starts',p/sr,'missing at end',(N-p-len(s))/sr)
v=ld(D+'scene_A_voice_and_crowd.wav')[:int(4.3*sr)];v[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr))[:,None];v*=SR0*1.25/rms(v[:int(2.2*sr)]);V=np.zeros((N,2));V[:len(v)]=v;L=rms(v[:int(2.2*sr)])
def hit(fn,t,pk,l,af='anull'):  # pk = time of the peak inside the file
    x=ld(D+'sfx/'+fn,af);a=int((t-pk)*sr);x=x[:N-a]*(L*l/np.sqrt(np.sort((x**2).mean(1))[-int(.05*sr):].mean()));V[a:a+len(x)]+=x
hit('kick.mp3',KICK,.45,1.0,'highpass=f=70');hit('stool.mp3',CRASH,.15,1.5,'highpass=f=80');hit('brick.mp3',CRASH+.1,.05,1.2,'atrim=1.28:2.3,asetpts=N/SR/TB,highpass=f=80')
G=np.ones(N);d=min(L*10**(-14/20)/rms(y[int(.6*sr):int(2.3*sr)]),1);G[:int(2.3*sr)]=d;G[int(2.3*sr):int(4.3*sr)]=np.sqrt(d);print('duck dB',20*np.log10(d))
for a,b,fn,af,l in [(255,286,S+'water.mp3','atrim=0.7:2.7,highpass=f=250,lowpass=f=9000',.24),(286,313,S+'orbital.mp3','atrim=10:12,highpass=f=450:p=2,lowpass=f=9000',.24)]:
    a0,a1=int(a/fps*sr),int(b/fps*sr);x=ld(fn,af)[:a1-a0];i=int(.02*sr);j=int(.05*sr);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];x*=L*l/rms(x);V[a0:a0+len(x)]+=x
hn=np.hanning(int(.2*sr));n=len(hn);G=fftconvolve(np.pad(G,(n//2,n-1-n//2),'edge'),hn/hn.sum(),'valid');z=y*G[:,None]+V;e=int(.25*sr);z[-e:]*=np.linspace(1,0,e)[:,None];sf.write('t.wav',z,sr,subtype='FLOAT')
I=lambda f:subprocess.run(f'ffmpeg -nostats -hide_banner -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3',shell=True,capture_output=True,text=True).stdout
A=-14-float(I('t.wav').split('I:')[1].split()[0])
for _ in range(3):
    subprocess.run(f'ffmpeg -v error -y -i t.wav -af "volume={A}dB,aresample=192000,alimiter=limit=0.84:level=0,aresample=44100" mix.wav',shell=True);A+=-14-float(I('mix.wav').split('I:')[1].split()[0])
m=sf.read('mix.wav')[0];db=lambda a,b:round(20*np.log10(rms(m[int(a*sr):int(b*sr)])),1);print(I('mix.wav').split(),'count',db(.1,2.2),'cheer',db(2.2,3.2),'kick',db(KICK-.03,KICK+.15),'crash',db(CRASH-.03,CRASH+.2),'sad',db(4.8,6.1),'work',db(6.3,8.2),'pour',db(8.4,9.4),'sand',db(9.5,10.4),'drop',db(10.5,12),'end',db(13.5,14.5))
