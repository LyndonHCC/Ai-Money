# "Ordinary" untouched from the user's Dec 25 screen recording (drop at 10.47 s) + mom's line. Nothing else.
import numpy as np,soundfile as sf,subprocess,glob
from scipy.signal import correlate,butter,sosfiltfilt
sr=44100;fps=30;DROP,TOTAL=316,479;VS=0.0
def ld(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
C='/home/user/Ai-Dropship-/concepts/';r=ld(glob.glob('/root/.claude/uploads/*/*12-25-2026_19-26-42_1.mov')[0]);L=ld(C+'nobody-stopped/audio/ordinary_reference_long.mp3')
w=slice(int(12*sr),int(13*sr));c=correlate(L[int(11*sr):int(14*sr)].mean(1),r[w].mean(1),'valid','fft');k=int(np.abs(c).argmax())+11*sr-12*sr
g=(r[w]*L[w.start+k:w.stop+k]).sum()/(L[w.start+k:w.stop+k]**2).sum();print('tail lag',k/sr,'gain',round(g,3))
j=int(13.2*sr);f=int(.05*sr);tail=L[j+k:]*g;h=np.linspace(0,1,f)[:,None];song=np.vstack([r[:j],r[j:j+f]*(1-h)+tail[:f]*h,tail[f:]])
sf.write('oo.wav',song,sr)
lo=sosfiltfilt(butter(4,[30,120],'band',fs=sr,output='sos'),song.mean(1));q=int(.01*sr);e=np.array([np.sqrt((lo[i:i+q]**2).mean()) for i in range(0,len(lo)-q,q)]);z=e[1000:1060];hit=1000+int(np.argmax(np.diff(np.convolve(e,np.ones(3)/3,'same'))[1000:1060]));print('bass around drop',[round(float(v),3) for v in e[1000:1070:5]],'hit',hit/100)
D=10.54;o=int(round((D-DROP/fps)*sr));N=int(TOTAL/fps*sr);y=np.zeros((N,2));_=song[o:o+N];y[:len(_)]=_;print('start in song',o/sr,'short',(N-len(y))/sr)
v=ld('line4.mp3');nz=np.where(np.abs(v).max(1)>.003)[0];v=v[:nz[-1]+int(.05*sr)]
rms=lambda x:np.sqrt((x**2).mean()+1e-12);T=int(VS*sr)+len(v);fo=int(.3*sr);G=np.ones(N);G[:T]=.6;G[T:T+fo]=np.linspace(.6,1,fo);y*=G[:,None]
v*=rms(y[int(.3*sr):T])*1.75/rms(v);s=int(VS*sr);y[s:s+len(v)]+=v;
S=C+'nobody-stopped/audio/sfx/';g2=np.ones(N);add=np.zeros((N,2))
def lf(p,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
# saw 97-124, pour 155-189, sand 189-219 : each sound exactly as long as its clip, song 2 dB lower meanwhile
for p0,p1,fn,af,l in [(263,316,'water.mp3','atrim=0.7:2.7,highpass=f=250,lowpass=f=9000',.85)]:
    a0,a1=int(p0/fps*sr),int(p1/fps*sr);x=lf(S+fn,af)[:a1-a0];i1,i2=int(.02*sr),int(.05*sr);x[:i1]*=np.linspace(0,1,i1)[:,None];x[-i2:]*=np.linspace(1,0,i2)[:,None]
    print(fn,'sec',len(x)/sr,'raw rms',round(float(rms(x)),4));x*=rms(y[a0:a1])*l/rms(x);add[a0:a0+len(x)]+=x;g2[a0:a1]*=.8
x=lf(C+'mess-vs-masterpiece/timothy/scripts/sfx/chisel_2.mp3','anull');ref=rms(y[int(122/fps*sr):int(172/fps*sr)]);g2[int(122/fps*sr):int(172/fps*sr)]*=.8
for t,h in zip([.7,1.1,2.3,3.0,3.3],[124,133,142,152,162]):
    q=x[int((t-.05)*sr):int((t+.25)*sr)];kk=int(np.abs(q).max(1).argmax());a=int((t-.05)*sr)+kk;z=x[a-int(.012*sr):a+int(.16*sr)].copy();z[-2000:]*=np.linspace(1,0,2000)[:,None];z*=ref*4.2/np.abs(z).max();n0=int(h/fps*sr)-int(.012*sr);e_=min(int(172/fps*sr),n0+len(z));add[n0:e_]+=z[:e_-n0]
hn=np.hanning(int(.08*sr));from scipy.signal import fftconvolve;n=len(hn);g2=fftconvolve(np.pad(g2,(n//2,n-1-n//2),'edge'),hn/hn.sum(),'valid');y=y*g2[:,None]+add
e=int(.15*sr);y[-e:]*=np.linspace(1,0,e)[:,None];sf.write('t.wav',y,sr,subtype='FLOAT')
I=lambda f:subprocess.run(f'ffmpeg -nostats -hide_banner -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout
A=-14-float(I('t.wav').split('I:')[1].split()[0])
for _ in(0,1):
    subprocess.run(f'ffmpeg -v error -y -i t.wav -af "volume={A}dB,aresample=192000,alimiter=limit=0.84:level=0,aresample=44100" mix4.wav',shell=True);A+=-14-float(I('mix4.wav').split('I:')[1].split()[0])
x=sf.read('mix4.wav')[0];db=lambda x,a,b:round(20*np.log10(rms(x[int(a*sr):int(b*sr)])),1)
print(I('mix4.wav').split(),'voice/song/drop new',db(x,.1,2.5),db(x,3.4,6.8),db(x,7.3,9))
