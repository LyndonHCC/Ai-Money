# python3 build.py join WORKDIR            -> join.mp4 (all 720p pieces, for one Topaz job)
# python3 build.py v1|v2 WORKDIR OUT       -> finished video from up.mp4 (Topaz of join.mp4) and hook.mp4 (mom scene with her lips, 99 frames)
import sys,subprocess,numpy as np,soundfile as sf
R='/home/user/Ai-Dropship-/concepts/';D=R+'christian-mugs/';fps=30;sr=44100;mode,W=sys.argv[1:3]
sh=lambda c:subprocess.run(c,shell=True,check=True)
P=[('g01',4,21),('w02',31,29),('g03',4,46),('w04',5,28),('w05',15,30),('w06',0,30),('w07',5,31),('w08',5,28),('w09',10,31),('w10',3,55),('w11',2,39),('w12',2,33),('w13',3,34),('w14',3,34)]
off={};k=0
for n,a,c in P: off[n]=k;k+=c
def vid(seg,sz):
    n=len(seg);i=''.join(f' -i {s[0]}' for s in seg)
    return i,''.join(f'[{j}:v]fps=30,trim=start_frame={a}:end_frame={a+c},setpts=PTS-STARTPTS,scale={sz}:flags=lanczos,setsar=1,format=yuv420p[v{j}];' for j,(_,a,c) in enumerate(seg))+''.join(f'[v{j}]' for j in range(n))+f'concat=n={n}:v=1[o]'
if mode=='join':
    i,f=vid([(f'{W}/{n}.mp4',a,c) for n,a,c in P],'720:1280');sh(f'ffmpeg -v error -y{i} -filter_complex "{f}" -map "[o]" -r 30 -c:v libx264 -crf 10 -pix_fmt yuv420p {W}/join.mp4');print(k);sys.exit()
out=sys.argv[3];U=f'{W}/up.mp4';u=lambda n,c,s=0:(U,off[n]+s,c)
if mode=='v1':
    seg=[u('g01',21),u('w02',29),u('g03',46),u('w04',28),u('w05',27),u('w06',30),u('w07',31),u('w08',28),u('w09',31),u('w10',55),u('w11',39),u('w12',25),u('w13',34)];DROP,TOT=271,424
    tools=[(0,50,'goo.mp3','atrim=0.4:3,asetpts=PTS-STARTPTS,highpass=f=100',.7),(50,96,'goo.mp3','atrim=4:7,asetpts=PTS-STARTPTS,highpass=f=100',.8),(96,124,'stir.mp3','atrim=4:6,asetpts=PTS-STARTPTS,highpass=f=120',.85),(124,151,'pour.mp3','atrim=3:5,asetpts=PTS-STARTPTS,highpass=f=120',.95),(181,212,'rub.mp3','atrim=5:7,asetpts=PTS-STARTPTS,highpass=f=300',.8)];voice=None
else:
    seg=[(f'{W}/hook.mp4',0,99),u('w05',30),u('w07',28),u('w08',26),u('g03',36,10),u('w10',33,14),u('w12',32),u('w11',33),u('w14',32),u('w13',33)];DROP,TOT=219,382
    tools=[(99,129,'pour.mp3','atrim=3:5,asetpts=PTS-STARTPTS,highpass=f=120',.95),(129,157,'rub.mp3','atrim=5:7,asetpts=PTS-STARTPTS,highpass=f=300',.8),(183,219,'goo.mp3','atrim=4:7,asetpts=PTS-STARTPTS,highpass=f=100',.8)];voice=D+'voice/Mom_line_A.mp3'
assert sum(s[2] for s in seg)==TOT,sum(s[2] for s in seg)
i,f=vid(seg,'1080:1920');n=len(seg);i+=f' -i {D}captions/{mode}_c1.png -i {D}captions/{mode}_c2.png'
f+=f";[o]unsharp=5:5:0.25[s];[s][{n}:v]overlay=0:0:enable='between(n,0,{DROP-1})'[p];[p][{n+1}:v]overlay=0:0:enable='gte(n,{DROP})'[out]"
lf=lambda p,af='anull':np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean()+1e-12);at=lambda k:int(k/fps*sr);T=at(TOT)
song=lf(R+'mom-walks-behind-floor/audio/ordinary_original_drop_at_10.54s.mp3');o=int(round((10.54-DROP/fps)*sr));y=np.zeros((T,2));q=song[o:o+T];y[:len(q)]=q;print('song short by',T-len(q))
g=np.ones(T);add=np.zeros((T,2));h=np.hanning(3528);h/=h.sum()
if voice:
    v=lf(voice);e=len(v);G=np.ones(T);G[:e]=.6;G[e:e+at(9)]=np.linspace(.6,1,at(9));y*=G[:,None];v*=rms(y[at(9):e])*1.75/rms(v);add[:e]+=v
for f0,f1,fn,af,l in tools:
    x=lf(D+'sfx/'+fn,af)[:at(f1)-at(f0)];a=int(.02*sr);b=int(.05*sr);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];x*=rms(y[at(f0):at(f1)])*l/rms(x);add[at(f0):at(f0)+len(x)]+=x
    e=np.ones(T);e[at(f0):at(f1)]=.8;g*=np.convolve(np.pad(e,(1764,1763),'edge'),h,'valid')[:T]
y=y*g[:,None]+add;y[:220]*=np.linspace(0,1,220)[:,None];e=int(.3*sr);y[-e:]*=np.linspace(1,0,e)[:,None];sf.write(f'{W}/{mode}t.wav',y,sr,subtype='FLOAT')
I=lambda p:float(subprocess.run(f'ffmpeg -nostats -hide_banner -i {p} -af ebur128 -f null - 2>&1 | grep "I:" | tail -1',shell=True,capture_output=True,text=True).stdout.split('I:')[1].split()[0])
A=-14-I(f'{W}/{mode}t.wav')
for _ in(0,1): sh(f'ffmpeg -v error -y -i {W}/{mode}t.wav -af "volume={A}dB,aresample=192000,alimiter=limit=.8:level=0,aresample=44100" {W}/{mode}m.wav');A+=-14-I(f'{W}/{mode}m.wav')
sh(f'ffmpeg -v error -y{i} -i {W}/{mode}m.wav -filter_complex "{f}" -map "[out]" -map {n+2}:a -c:v libx264 -profile:v high -crf 17 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -t {TOT/fps:.4f} {out}')
