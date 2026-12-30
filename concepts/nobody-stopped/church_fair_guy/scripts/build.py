# join: python3 build.py join BOOTH PACK OUT   (720p, 284 frames for Topaz; pour comes from the finished church-fair clips)
# final: python3 build.py final UP1080 OUT WORKDIR [skip-smooth]
import sys,subprocess,numpy as np,soundfile as sf
R='/home/user/Ai-Dropship-/concepts/';D=R+'nobody-stopped/church_fair_guy/';fps=30;sr=44100;DROP=304;TOT=401
sh=lambda c:subprocess.run(c,shell=True,check=True)
if sys.argv[1]=='join':
    seg=[(sys.argv[2],28,119),(sys.argv[3],0,65),(D+'takes/saw.mp4',0,33),(D+'takes/paint.mp4',6,32),(D+'takes/sand.mp4',4,35)]
    out=sys.argv[4];enc='-crf 10'
else:
    up,out,W=sys.argv[2:5];L=R+'realistic-lamp-showcase/lamps_1080_132f.mp4'
    seg=[(up,10,239),(R+'nobody-stops-church-fair/clips_1080.mp4',40,30),(up,249,35),(L,66,33),(L,33,33),(L,99,31)]
i=''.join(f' -i {s[0]}' for s in seg);n=len(seg);sz='720:1280' if sys.argv[1]=='join' else '1080:1920'
f=''.join(f'[{k}:v]fps=30,trim=start_frame={a}:end_frame={a+c},setpts=PTS-STARTPTS,scale={sz}:flags=lanczos,setsar=1,format=yuv420p[v{k}];' for k,(_,a,c) in enumerate(seg))+''.join(f'[v{k}]' for k in range(n))+f'concat=n={n}:v=1[o]'
if sys.argv[1]=='join': sh(f'ffmpeg -v error -y{i} -filter_complex "{f}" -map "[o]" -r 30 -c:v libx264 {enc} -pix_fmt yuv420p {out}');sys.exit()
assert sum(s[2] for s in seg)==TOT
C=R+'nobody-stopped/captions/';i+=f' -i {C}c1.png -i {C}c2.png'
f+=f";[o][{n}:v]overlay=0:0:enable='between(n,0,{DROP-1})'[p];[p][{n+1}:v]overlay=0:0:enable='gte(n,{DROP})',unsharp=5:5:0.25[out]"
lf=lambda p,af='anull':np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean()+1e-12);at=lambda k:int(k/fps*sr)
T=int(TOT/fps*sr);song=lf(R+'mom-walks-behind-floor/audio/ordinary_original_drop_at_10.54s.mp3');o=int(round((10.54-DROP/fps)*sr));y=np.zeros((T,2));q=song[o:o+T];y[:len(q)]=q
g=np.ones(T);add=np.zeros((T,2))
def tool(f0,f1,fn,af,l):
    global g
    x=lf(D+'sfx/'+fn,af)[:at(f1)-at(f0)];a=int(.02*sr);b=int(.05*sr);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];x*=rms(y[at(f0):at(f1)])*l/rms(x);add[at(f0):at(f0)+len(x)]+=x
    e=np.ones(T);e[at(f0):at(f1)]=.8;h=np.hanning(3528);h/=h.sum();e=np.convolve(np.pad(e,(1764,1763),'edge'),h,'valid')[:T];g=g*e
tool(174,207,'saw.mp3','atrim=5:7,asetpts=PTS-STARTPTS,highpass=f=120,lowpass=f=6500',.75)
tool(239,269,'pour.mp3','atrim=2.4:5,asetpts=PTS-STARTPTS,highpass=f=180,lowpass=f=9000',.85)
tool(269,304,'orb.mp3','atrim=6:8,asetpts=PTS-STARTPTS,highpass=f=300,lowpass=f=9000',.95)
y=y*g[:,None]+add;y[:220]*=np.linspace(0,1,220)[:,None];e=int(.3*sr);y[-e:]*=np.linspace(1,0,e)[:,None];sf.write(W+'/t.wav',y,sr,subtype='FLOAT')
I=lambda p:float(subprocess.run(f'ffmpeg -nostats -hide_banner -i {p} -af ebur128 -f null - 2>&1 | grep "I:" | tail -1',shell=True,capture_output=True,text=True).stdout.split('I:')[1].split()[0])
A=-14-I(W+'/t.wav')
for _ in(0,1): sh(f'ffmpeg -v error -y -i {W}/t.wav -af "volume={A}dB,aresample=192000,alimiter=limit=.8:level=0,aresample=44100" {W}/m.wav');A+=-14-I(W+'/m.wav')
sh(f'ffmpeg -v error -y{i} -i {W}/m.wav -filter_complex "{f}" -map "[out]" -map {n+2}:a -c:v libx264 -profile:v high -crf 17 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -t {TOT/fps:.4f} {out}')
