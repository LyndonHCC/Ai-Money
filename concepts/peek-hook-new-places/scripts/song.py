import soundfile as sf,numpy as np,subprocess,sys
sr=44100;rd=lambda f:sf.read(f)[0]
s=rd('str44.wav');d=rd('day44.wav');off=int(3.2087*sr)
# level match on overlap
a=s[off+int(5*sr):off+int(7.5*sr)];b=d[int(5*sr):int(7.5*sr)];g=np.sqrt((a**2).mean()/(b**2).mean());d=d*g;print('gain',g)
N=int(13.125*sr);m=np.zeros((N,2));x=int(8.9*sr);f=int(.03*sr)
m[:x+f]=s[:x+f];w=np.linspace(0,1,f)[:,None]
dd=np.zeros((N,2));e=d[x-off:N-off];dd[x:x+len(e)]=e
m[x:x+f]=m[x:x+f]*(1-w)+dd[x:x+f]*w;m[x+f:]=dd[x+f:]
i=rd('dm/htdemucs/st5/no_vocals.wav');T=int(2.95*sr);fo=int(.25*sr)
ww=np.linspace(0,1,fo)[:,None];m2=m.copy();m2[:T]=i[:T];m2[T:T+fo]=i[T:T+fo]*(1-ww)+m[T:T+fo]*ww
m2[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr))[:,None]
sf.write('song_full.wav',m,sr)
for n in ['Marcus','Michelle']:
    subprocess.run(f'ffmpeg -v error -y -i {n}_line.mp3 -af highpass=f=90 -ac 2 -ar 44100 l.wav',shell=True)
    l=rd('l.wav');mix=m2.copy();mix[:T+fo]*=.75
    lr=np.sqrt((l[l.any(1)]**2).mean());sr_=np.sqrt((mix[:T]**2).mean());l=l*(sr_*2.8/lr)
    st=int(.04*sr);mix[st:st+len(l)]+=l[:N-st];p=abs(mix).max();sf.write('t.wav',mix/max(p,1)*.98,sr,subtype='FLOAT')
    o=subprocess.run('ffmpeg -i t.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout
    I=float(o.split('I:')[1].split()[0]);
    subprocess.run(f'ffmpeg -v error -y -i t.wav -af "volume={-14-I}dB,aresample=192000,alimiter=limit=0.85:level=0:attack=2:release=60,aresample=44100" mix_{n}.wav',shell=True)
    print(n,I,subprocess.run(f'ffmpeg -i mix_{n}.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout.split())
