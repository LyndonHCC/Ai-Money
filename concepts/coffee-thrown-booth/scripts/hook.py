import subprocess,numpy as np
W,H=720,1280
def ld(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:out_range=pc,format=rgb24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
g,a,b=ld('G1.mp4'),ld('t1.mp4'),ld('t3.mp4')
def lut(src,ref):
    L=[]
    for c in range(3):
        s=np.sort(src[...,c].ravel());r=np.sort(ref[...,c].ravel());x=np.arange(256)
        q=np.linspace(.01,.99,25);S=np.quantile(s,q);R=np.quantile(r,q);k=np.polyfit(S,R,2);L.append(np.clip(np.polyval(k,x),0,255))
    return np.stack(L,1)
ap=lambda f,L:np.stack([L[f[...,c],c] for c in range(3)],-1).round().astype(np.uint8)
L1=lut(a[0],g[54]);A=np.stack([ap(f,L1) for f in a[:24]]);L2=lut(b[0],A[23]);B=np.stack([ap(f,L2) for f in b[:93]])
O=np.concatenate([g[14:54],A[:23],B]);print(len(O),L1[[0,64,128,200,255],0].round(),L2[[0,64,128,200,255],0].round());print([O[i].mean().round(1) for i in(37,38,39,40,41,61,62,63,64)])
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 10 -colorspace bt709 -color_primaries bt709 -color_trc bt709 hook.mp4',shell=True,stdin=subprocess.PIPE);p.communicate(O.tobytes())
