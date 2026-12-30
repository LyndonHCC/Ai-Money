# name voicefile voice_start_s drop end pour_start_frame pour_end_frame
import soundfile as sf,numpy as np,subprocess,sys
o,v,vs,D,F=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);sr=44100;rd=lambda f:sf.read(f)[0]
s0=int((7.62-D/24)*sr);assert s0>=0,s0
m=rd('song_full.wav');i=rd('dm/htdemucs/st5/no_vocals.wav')
l=rd(f'l_{v}.wav');en=np.sqrt((l**2).mean(1));nz=np.where(en>.003)[0];l=l[:nz[-1]+int(.05*sr)]
T=int(vs*sr)+len(l)+int(.05*sr);T=min(T,len(i)-s0-int(.3*sr));print('instrumental until',T/sr)
N=int(F/24*sr);fo=int(.25*sr);w=np.linspace(0,1,fo)[:,None]
y=np.zeros((N,2));a=m[s0:s0+N];y[:len(a)]=a
y[:T]=i[s0:s0+T];y[T:T+fo]=i[s0+T:s0+T+fo]*(1-w)+m[s0+T:s0+T+fo]*w
# water: song dips a little, the pour sits on top
P0,P1=[int(int(x)/24*sr) for x in sys.argv[6:8]]
subprocess.run('ffmpeg -v error -y -i ../lamp/aud/pour.mp3 -ac 2 -ar 44100 -af highpass=f=150 pour44.wav',shell=True)
pw=rd('pour44.wav');q=int(.05*sr);r=np.array([np.sqrt((pw[k:k+P1-P0]**2).mean()) for k in range(0,len(pw)-(P1-P0),q)]);k0=int(np.argmax(r))*q;pp=pw[k0:k0+P1-P0].copy()
f1=int(.04*sr);pp[:f1]*=np.linspace(0,1,f1)[:,None];pp[-f1*2:]*=np.linspace(1,0,f1*2)[:,None]
dk=np.ones((N,1));dk[P0:P1]=.5;ker=np.hanning(int(.12*sr));dk=np.convolve(np.pad(dk[:,0],(len(ker)//2,len(ker)-1-len(ker)//2),'edge'),ker/ker.sum(),'valid')[:,None]
sr0=np.sqrt((y[P0:P1]**2).mean());y*=dk;pp*=sr0*.8/np.sqrt((pp**2).mean());y[P0:P1]+=pp
print('pour from file second',k0/sr)
e=min(len(a),N);k=int(.12*sr);y[e-k:e]*=np.linspace(1,0,k)[:,None]
g=np.ones((N,1));g[:T]=.75;g[T:T+fo]=.75+.25*w;y*=g
st=int(vs*sr);l=l*np.sqrt((y[:T]**2).mean())*2.8/np.sqrt((l[l.any(1)]**2).mean());y[st:st+len(l)]+=l
t=f't_{o}.wav';sf.write(t,y,sr,subtype='FLOAT')
L=lambda f:subprocess.run(f'ffmpeg -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout
I=float(L(t).split('I:')[1].split()[0])
subprocess.run(f'ffmpeg -v error -y -i {t} -af "volume={-14-I}dB,aresample=192000,alimiter=limit=0.85:level=0:attack=2:release=60,aresample=44100" mx_{o}.wav',shell=True)
print(o,'song start',s0/sr,'tail silence',(N-e)/sr,L(f'mx_{o}.wav').split())
