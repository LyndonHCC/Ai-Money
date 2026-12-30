import subprocess,numpy as np
from scipy.ndimage import gaussian_filter1d
W,H=720,1280
def ld(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:out_range=pc,format=rgb24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
a,w,c,g=[ld(p+'.mp4') for p in('a1','w1','c1','g1')];old=ld('../cf/G1.mp4')[53]
hi=lambda f:np.array([np.median(f[250:620:3,20:180:3,k]) for k in range(3)]);lo=lambda f:np.array([np.percentile(f[640:1200:4,150:360:4,k],8) for k in range(3)])
T1,T0=hi(old),lo(old);print('target',T1,T0)
seq=[a[24:58],w[list(range(8,28))+list(range(28,44,2))],c[list(range(1,13,2))+list(range(13,57))],g[14:58]]
out=[]
for S in seq:
    h=gaussian_filter1d(np.array([hi(f) for f in S],float),6,axis=0,mode='nearest');l=gaussian_filter1d(np.array([lo(f) for f in S],float),6,axis=0,mode='nearest')
    if S is seq[3]: l[:]=l[:6].mean(0)
    for f,h1,l1 in zip(S,h,l): out.append(np.clip((f-l1)*((T1-T0)/(h1-l1))+T0,0,255).round().astype(np.uint8))
O=np.stack(out);J=np.cumsum([len(s) for s in seq])[:3];print(len(O),J,[round(float(np.abs(O[j].astype(int)-O[j-1]).mean()),1) for j in J],[[round(float(O[j+d].mean()),1) for d in(-2,-1,0,1)] for j in J])
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset fast -crf 10 -colorspace bt709 -color_primaries bt709 -color_trc bt709 hook.mp4',shell=True,stdin=subprocess.PIPE);p.communicate(O.tobytes())
