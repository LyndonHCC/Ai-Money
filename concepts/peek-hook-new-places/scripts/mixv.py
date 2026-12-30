import soundfile as sf,numpy as np,subprocess,sys
n,D,F=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);sr=44100;rd=lambda f:sf.read(f)[0]
s0=int((7.62-D/24)*sr);m=rd('song_full.wav');i=rd('dm/htdemucs/st5/no_vocals.wav')
N=int(F/24*sr);T=int((2.9)*sr);fo=int(.25*sr);w=np.linspace(0,1,fo)[:,None]
y=np.zeros((N,2));a=m[s0:s0+N];y[:len(a)]=a
y[:T]=i[s0:s0+T];y[T:T+fo]=i[s0+T:s0+T+fo]*(1-w)+m[s0+T:s0+T+fo]*w
e=min(len(a),N);k=int(.12*sr);y[e-k:e]*=np.linspace(1,0,k)[:,None]
g=np.ones((N,1));g[:T]=.75;g[T:T+fo]=.75+.25*w;y*=g
subprocess.run(f'ffmpeg -v error -y -i {n}_line.mp3 -af highpass=f=90 -ac 2 -ar 44100 l_{n}.wav',shell=True)
l=rd(f'l_{n}.wav');l*=np.sqrt((y[:T]**2).mean())*2.8/np.sqrt((l[l.any(1)]**2).mean())
st=int(.04*sr);y[st:st+len(l)]+=l;t=f't_{n}.wav';sf.write(t,y,sr,subtype='FLOAT')
L=lambda f:subprocess.run(f'ffmpeg -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout
I=float(L(t).split('I:')[1].split()[0])
subprocess.run(f'ffmpeg -v error -y -i {t} -af "volume={-14-I}dB,aresample=192000,alimiter=limit=0.85:level=0:attack=2:release=60,aresample=44100" mx_{n}.wav',shell=True)
print(n,'song starts at',s0/sr,'end silence',(N-e)/sr,L(f'mx_{n}.wav').split())
