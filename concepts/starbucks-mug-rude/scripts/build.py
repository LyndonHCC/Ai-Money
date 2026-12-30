# python3 build.py 1|3 WORKDIR HOOK(1080p) HITFRAME OUT   (needs WORKDIR/up.mp4 = Topaz join of concepts/christian-mugs, coffee v2)
import sys,subprocess,numpy as np,soundfile as sf
R='/home/user/Ai-Dropship-/concepts/';D=R+'starbucks-mug-rude/';M=R+'christian-mugs/';fps=30;sr=44100
v,W,HOOK,HIT,out=sys.argv[1:];HIT=int(HIT);sh=lambda c:subprocess.run(c,shell=True,check=True)
P=[('g01',21),('w02',29),('g03',46),('w04',28),('w05',30),('w06',30),('w07',31),('w08',28),('w09',31),('w10',55),('w11',39),('w12',33),('w13',34),('w14',34)];off={};k=0
for n,c in P: off[n]=k;k+=c
u=lambda n,c,s=0:(f'{W}/up.mp4',off[n]+s,c,n)
if v=='1':
    seg=[(HOOK,0,146,'hook'),u('w04',26),u('w05',28),u('w06',26),u('w08',27),u('g03',36,10),u('w10',42,8),u('w12',26),u('w11',36),u('w14',32),u('w13',26)];voice,vat,smash=W+'/s1.wav',0,D+'sfx/smash_table.mp3';caps=[('v1_c1','hook','g03'),('v1_c2','w10','w13')];first='w10'
else:
    seg=[(HOOK,0,119,'hook'),u('w05',29),u('w07',28),u('w06',27),u('w08',27),u('w09',31),u('w11',38),u('w14',32),u('w12',27),u('w10',36,14),u('w13',28)];voice,vat,smash=W+'/s3.wav',0,D+'sfx/break_stone.mp3';caps=[('v3_c1','hook','hook'),('v3_c2','w05','w09'),('v3_c3','w11','w13')];first='w11'
st={};k=0
for s in seg: st[s[3]]=(k,k+s[2]);k+=s[2]
TOT=k;DROP=st[first][0];n=len(seg);print('drop',DROP,'total',TOT,TOT/fps)
i=''.join(f' -i {s[0]}' for s in seg)+''.join(f' -i {D}captions/{c[0]}.png' for c in caps)
f=''.join(f'[{j}:v]fps=30,trim=start_frame={a}:end_frame={a+c},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[v{j}];' for j,(_,a,c,_n) in enumerate(seg))+''.join(f'[v{j}]' for j in range(n))+f'concat=n={n}:v=1,unsharp=5:5:0.25[o0]'
for j,(c,a,b) in enumerate(caps): f+=f";[o{j}][{n+j}:v]overlay=0:0:enable='between(n,{st[a][0]},{st[b][1]-1})'[o{j+1}]"
lf=lambda p,af='anull':np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean()+1e-12);at=lambda k:int(k/fps*sr);T=at(TOT)
o=int(round((10.54-DROP/fps)*sr));song=lf(R+'mom-walks-behind-floor/audio/ordinary_original_drop_at_10.54s.mp3');y=np.zeros((T,2));q=song[max(o,0):o+T];y[max(-o,0):max(-o,0)+len(q)]=q;print('song offset',o/sr,'short',T-len(q))
x=lf(voice);act=np.flatnonzero(abs(x).max(1)>.02);a,b=act[0],min(act[-1],at(st['hook'][1])-1);h=np.hanning(int(.25*sr));h/=h.sum()
G=np.ones(T);G[:b+int(.1*sr)]=.5;L=len(h);from scipy.signal import fftconvolve;G=fftconvolve(np.pad(G,(L//2,L-1-L//2),'edge'),h,'valid')[:T];y*=G[:,None]
g2=rms(y[a:b])*2.6/rms(x[a:b]);x=x[:at(st['hook'][1])]*g2;x[-1200:]*=np.linspace(1,0,1200)[:,None];y[:len(x)]+=x
s=lf(smash);p=abs(s).max(1).argmax();z=at(HIT)-p;s*=abs(x).max()*.75/abs(s).max();s0=max(0,-z);z=max(z,0);s=s[s0:s0+T-z];y[z:z+len(s)]+=s
goo=('goo.mp3','atrim=4:7,asetpts=PTS-STARTPTS,highpass=f=100',.8);S={'w04':('stir.mp3','atrim=4:6,asetpts=PTS-STARTPTS,highpass=f=120',.85),'w05':('pour.mp3','atrim=3:5,asetpts=PTS-STARTPTS,highpass=f=120',.95),'w07':('rub.mp3','atrim=5:7,asetpts=PTS-STARTPTS,highpass=f=300',.8),'g03':goo}
for nm,(fn,af,l) in S.items():
    if nm not in st: continue
    f0,f1=st[nm];e=lf(M+'sfx/'+fn,af)[:at(f1)-at(f0)];c=int(.03*sr);e[:c]*=np.linspace(0,1,c)[:,None];e[-c:]*=np.linspace(1,0,c)[:,None];e*=rms(y[at(f0):at(f1)])*l/rms(e);y[at(f0):at(f0)+len(e)]=y[at(f0):at(f0)+len(e)]*.85+e
y[:220]*=np.linspace(0,1,220)[:,None];c=int(.3*sr);y[-c:]*=np.linspace(1,0,c)[:,None];t=f'{W}/m{v}t.wav';m=f'{W}/m{v}.wav';sf.write(t,y,sr,subtype='FLOAT')
I=lambda p:float(subprocess.run(f'ffmpeg -nostats -hide_banner -i {p} -af ebur128 -f null - 2>&1 | grep "I:" | tail -1',shell=True,capture_output=True,text=True).stdout.split('I:')[1].split()[0])
A=-14-I(t)
for _ in(0,1): sh(f'ffmpeg -v error -y -i {t} -af "volume={A}dB,aresample=192000,alimiter=limit=.8:level=0,aresample=44100" {m}');A+=-14-I(m)
sh(f'ffmpeg -v error -y{i} -i {m} -filter_complex "{f}" -map "[o{len(caps)}]" -map {n+len(caps)}:a -c:v libx264 -profile:v high -crf 17 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -t {TOT/fps:.4f} {out}')
