# final assembly + mix: python3 fin.py m|t A|B
import sys,subprocess,numpy as np,soundfile as sf
w,V='t','M';R='/home/user/Ai-Dropship-/concepts/';fps=30;sr=44100;DROP=304;TOT=464
S=lambda n:R+('nobody-stopped/marcus/showcase/' if n in('cross','garden_prayer','walk_on_water') else 'please-dont-scroll/marcus/takes/')+n+'.mp4'
C=R+'water-balloon-hook/captions/'
seq=[('hook.mp4',0,116),('ch.mp4',126,47),('ch.mp4',228,47),('ch.mp4',44,47),('ch.mp4',180,47),('ch.mp4',284,160)]
caps=[('c1',0,116),('c2',116,210),('c3',210,304),('c4',304,464)]
assert sum(s[2] for s in seq)==TOT,sum(s[2] for s in seq)
inp='';fc='';k=0
for i,(f,a,n) in enumerate(seq):
    inp+=f' -i {f}';fc+=f"[{i}:v]trim=start_frame={a}:end_frame={a+n},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p[v{i}];"
N=len(seq);fc+=''.join(f'[v{i}]' for i in range(N))+f'concat=n={N}:v=1[o0];'
for j,(c,a,b) in enumerate(caps):
    inp+=f' -i {C}{c}.png';fc+=f"[o{j}][{N+j}:v]overlay=0:0:enable='between(n,{a},{b-1})'[o{j+1}];"
fc+=f"[o{len(caps)}]unsharp=5:5:0.25[out]"
# ---- sound
lf=lambda p,af='anull':np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean()+1e-12)
T=int(TOT/fps*sr);song=lf(R+'mom-walks-behind-floor/audio/ordinary_original_drop_at_10.54s.mp3');o=int(round((10.54-DROP/fps)*sr));y=np.zeros((T,2));_=song[o:o+T];y[:len(_)]=_;print('song missing at end s',round((T-len(_))/sr,2))
g=np.ones(T);add=np.zeros((T,2));at=lambda f:int(f/fps*sr)
def ramp(a,b,v,d=.12):
    global g
    e=np.ones(T);e[int(a*sr):int(b*sr)]=v;h=np.hanning(int(d*sr));h/=h.sum();n=len(h);e=np.convolve(np.pad(e,(n//2,n-1-n//2),'edge'),h,'valid') if T<2e5 else __import__('scipy.signal').signal.fftconvolve(np.pad(e,(n//2,n-1-n//2),'edge'),h,'valid');g*=e
def put(x,t):
    s=int(t*sr);add[s:s+len(x)]+=x[:T-s]
def pour(f0,f1,fn,l=.8,off=2.4):
    x=lf(fn,f'atrim={off}:{off+3},asetpts=PTS-STARTPTS,highpass=f=180,lowpass=f=9000')[:at(f1)-at(f0)];i=int(.03*sr);x[:i]*=np.linspace(0,1,i)[:,None];x[-i:]*=np.linspace(1,0,i)[:,None]
    x*=rms(y[at(f0):at(f1)])*l/rms(x);x=np.tanh(x*1.0);put(x,f0/fps);ramp(f0/fps,f1/fps,.8)
def tool(f0,f1,fn,af,l):
    x=lf(fn,af)[:at(f1)-at(f0)];i=int(.02*sr);j=int(.05*sr);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];x*=rms(y[at(f0):at(f1)])*l/rms(x);put(x,f0/fps);ramp(f0/fps,f1/fps,.8,.08)
x=lf("sfx/chisel_2.mp3");ref=rms(y[at(116):at(163)])
for t,h in zip([.7,1.1,2.3,3.0,3.3,1.1],[118,127,136,146,156]):
    q=x[int((t-.05)*sr):int((t+.25)*sr)];k=int(np.abs(q).max(1).argmax());a=int((t-.05)*sr)+k;z=x[a-int(.012*sr):a+int(.2*sr)].copy();z[-2000:]*=np.linspace(1,0,2000)[:,None];z*=ref*4.2/np.abs(z).max();n0=at(h)-int(.012*sr);e=min(at(163),n0+len(z));add[n0:e]+=z[:e-n0]
ramp(116/fps,163/fps,.8)
tool(164,210,'sfx/pour.mp3','atrim=2.4:5,asetpts=PTS-STARTPTS,highpass=f=180,lowpass=f=9000',.85)
# thrower's line (reference: starts 1.04 s), near voice in a car
v=lf('line.wav','highpass=f=130,lowpass=f=10500,equalizer=f=300:t=q:w=1:g=-1.5,aecho=0.9:0.5:11|19:0.12|0.07');v=v[:int((116/fps-1.04)*sr)];k=int(.18*sr);v[-k:]*=np.linspace(1,0,k)[:,None]
v*=rms(y[at(130):at(300)])*1.05/rms(v);put(v,1.04);ramp(1.0,116/fps,.5,.2)
y=y*g[:,None]+add;y[:220]*=np.linspace(0,1,220)[:,None];e=int(.3*sr);y[-e:]*=np.linspace(1,0,e)[:,None];tw=f'{w}{V}';sf.write(f't_{tw}.wav',y,sr,subtype='FLOAT')
I=lambda f:subprocess.run(f'ffmpeg -nostats -hide_banner -i {f} -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2',shell=True,capture_output=True,text=True).stdout
A=-14-float(I(f't_{tw}.wav').split('I:')[1].split()[0])
for _ in(0,1):
    subprocess.run(f'ffmpeg -v error -y -i t_{tw}.wav -af "volume={A}dB,aresample=192000,alimiter=limit=.8:level=0,aresample=44100" mx_{tw}.wav',shell=True);A+=-14-float(I(f'mx_{tw}.wav').split('I:')[1].split()[0])
out=f'fin2_{tw}.mp4'
subprocess.run(f'ffmpeg -v error -y{inp} -i mx_{tw}.wav -filter_complex "{fc}" -map "[out]" -map {N+len(caps)}:a -c:v libx264 -profile:v high -crf 17 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -t {TOT/fps:.4f} {out}',shell=True,check=True)
print(tw,I(out).split(),subprocess.run(f'ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,width,height -of csv=p=0 {out}; ffmpeg -hide_banner -i {out} -af silencedetect=-45dB:0.25 -f null - 2>&1 | grep silence_[a-z]*: || true',shell=True,capture_output=True,text=True).stdout)
