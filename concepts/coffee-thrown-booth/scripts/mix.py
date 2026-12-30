import numpy as np,soundfile as sf,subprocess
from scipy.signal import fftconvolve
sr=44100;fps=30;DROP,TOTAL=314,477;C='/home/user/Ai-Dropship-/concepts/'
def lf(p,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean()+1e-12);db=lambda x:round(20*np.log10(rms(x)),1)
song=lf(C+'mom-walks-behind-floor/audio/ordinary_original_drop_at_10.54s.mp3');o=int(round((10.54-DROP/fps)*sr));N=int(TOTAL/fps*sr);y=np.zeros((N,2));_=song[o:o+N];y[:len(_)]=_;print('song start',o/sr,'missing',(N-len(_))/sr)
g=np.ones(N);add=np.zeros((N,2))
for p0,p1,fn,af,l in [(206,233,'saw','atrim=5:7,highpass=f=120,lowpass=f=6500',.75),(260,287,'water','atrim=0.7:2.7,highpass=f=250,lowpass=f=9000',.85),(287,314,'orb','atrim=10:12,highpass=f=450:p=2,treble=g=6:f=2500,lowpass=f=9000',1.3)]:
    a0,a1=int(p0/fps*sr),int(p1/fps*sr);x=lf(f'sfx/{fn}.mp3',af)[:a1-a0];i1,i2=int(.02*sr),int(.05*sr);x[:i1]*=np.linspace(0,1,i1)[:,None];x[-i2:]*=np.linspace(1,0,i2)[:,None];x*=rms(y[a0:a1])*l/rms(x);add[a0:a0+len(x)]+=x;g[a0:a1]*=.8
def hit(fn,af,t,l,dur):
    x=lf(fn,af)[:int(dur*sr)];f=int(.25*sr);x[-f:]*=np.linspace(1,0,f)[:,None];e=np.convolve(np.abs(x).max(1),np.ones(441)/441,'same');k=int(e.argmax());s=int(t*sr)-k;ref=rms(y[int(2.3*sr):int(3.3*sr)]);x*=ref*l/rms(x[max(0,k-2000):k+4000]);add[s:s+len(x)]+=x;print(fn,'peak in file',round(k/sr,2),'at',t)
hit('sfx/splat.mp3','atrim=1.22:2.2,asetpts=PTS-STARTPTS,lowpass=f=9000',77/fps,2.6,.95)
hit('sfx/floor.mp3','atrim=0.45:1.5,asetpts=PTS-STARTPTS,lowpass=f=8000',111/fps,.9,1.0)
a0,a1=int(2.5*sr),int(3.2*sr);g[a0:a1]*=.75
hn=np.hanning(int(.08*sr));n=len(hn);g=fftconvolve(np.pad(g,(n//2,n-1-n//2),'edge'),hn/hn.sum(),'valid');y=y*g[:,None]+add
e=int(.25*sr);y[-e:]*=np.linspace(1,0,e)[:,None];sf.write('t.wav',y,sr,subtype='FLOAT')
I=lambda f:subprocess.run(f'ffmpeg -nostats -hide_banner -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout
A=-14-float(I('t.wav').split('I:')[1].split()[0])
for _ in(0,1):
    subprocess.run(f'ffmpeg -v error -y -i t.wav -af "volume={A}dB,aresample=192000,alimiter=limit=0.84:level=0,aresample=44100" mix.wav',shell=True);A+=-14-float(I('mix.wav').split('I:')[1].split()[0])
x=sf.read('mix.wav')[0];print(I('mix.wav').split());print('100ms dB 2.2-4.2s',[db(x[int(t*sr):int((t+.1)*sr)]) for t in np.arange(2.2,4.2,.1)]);print('hook',db(x[:int(2.4*sr)]),'work',db(x[int(6.9*sr):int(10.4*sr)]),'drop',db(x[int(10.5*sr):int(15*sr)]))
