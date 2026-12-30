# song untouched except a small dip under each work sound; sounds end exactly on the cut
import numpy as np,soundfile as sf,subprocess
N='/home/user/Ai-Dropship-/concepts/nobody-stopped/';sr=44100
def ld(p,af='anull'):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).copy()
y=ld(N+'audio/ordinary_reference_full.mp3');T=int(13.7*sr);y=y[:T];y=np.vstack([y,np.zeros((T-len(y),2),np.float32)])
rms=lambda a:np.sqrt((a**2).mean());A={'saw':(184,217,ld(N+'audio/sfx/bandsaw.mp3','atrim=5:7,lowpass=f=4000'),.33),'pour':(249,282,ld(N+'audio/sfx/water.mp3','atrim=0.7:2.7,highpass=f=300,lowpass=f=6000'),.42),'sand':(282,314,ld(N+'audio/sfx/orbital.mp3','atrim=10:12,highpass=f=120,lowpass=f=4500'),.33)}
g=np.ones(T);add=np.zeros_like(y)
for k,(a,b,s,l) in A.items():
    p,q=int(a/30*sr),int(b/30*sr);n=q-p
    if len(s)<n:                       # crossfade-loop to length
        x=int(.12*sr);w=np.linspace(0,1,x)[:,None]
        while len(s)<n:s=np.vstack([s[:-x],s[-x:]*(1-w)+s[x:2*x]*w,s[2*x:]])
    s=s[:n].copy();f=int(.03*sr);e=int((.25 if k=='sand' else .05)*sr);s[:f]*=np.linspace(0,1,f)[:,None];s[-e:]*=np.linspace(1,0,e)[:,None]
    s*=rms(y[p:q])*l/rms(s);add[p:q]+=s;g[p:q]=.85;print(k,round(a/30,2),round(b/30,2),'song dB',round(20*np.log10(rms(y[p:q])),1),'sound dB',round(20*np.log10(rms(s)),1))
m=int(.08*sr);h=np.hanning(m);g=np.convolve(np.pad(g,(m//2,m-1-m//2),'edge'),h/h.sum(),'valid')
z=y*g[:,None]+add;f=int(.15*sr);z[-f:]*=np.linspace(1,0,f)[:,None]
sf.write('m0.wav',z,sr,subtype='FLOAT')
I=lambda f:subprocess.run(f'ffmpeg -nostats -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout
v=float(I('m0.wav').split('I:')[1].split()[0]);subprocess.run(f'ffmpeg -v error -y -i m0.wav -af "volume={-14-v}dB,aresample=192000,alimiter=limit=0.85:level=0,aresample=44100" m1.wav',shell=True);print(I('m1.wav').split())
