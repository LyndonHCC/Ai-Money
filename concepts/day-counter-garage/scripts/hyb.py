import cv2,subprocess,numpy as np
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,f=c.read()
        if not k:return o
        o.append(f)
C=rd('r4c.mp4')
for v in 'ab':
    A=rd(f'r4{v}.mp4')
    print(v,[round(float(abs(C[i][100:].astype(float)-A[i][100:]).mean()),2) for i in range(70,82)],[round(float(abs(C[i].astype(float)-C[i+1]).mean()),2) for i in range(70,81)])
A=rd('r4a.mp4');
def lab(f):return cv2.cvtColor(f,cv2.COLOR_BGR2LAB)
ref=np.concatenate([C[i] for i in range(77,81)]);src=np.concatenate([A[i] for i in range(77,81)])
print('mean C',ref.mean((0,1)).round(1),'mean A',src.mean((0,1)).round(1))
L=[]
for k in range(3):
    hs=np.cumsum(np.bincount(src[...,k].ravel(),minlength=256))/src[...,k].size;hr=np.cumsum(np.bincount(ref[...,k].ravel(),minlength=256))/ref[...,k].size
    l=np.interp(hs,hr,np.arange(256));l=np.convolve(np.pad(l,8,'edge'),np.ones(17)/17,'valid');L.append(l)
def ap(f,w):
    g=np.stack([np.interp(f[...,k].ravel(),np.arange(256),L[k]).reshape(f.shape[:2]) for k in range(3)],-1);return np.clip(f*(1-w)+g*w,0,255).astype(np.uint8)
H=C[:75]+[ap(f,1) for f in A[75:]]
print('after match',[round(float(abs(C[i].astype(float)-H[i]).mean()),2) for i in range(75,82)])
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 480x854 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 6 -colorspace bt709 -color_primaries bt709 -color_trc bt709 r4h.mp4'.split(),stdin=subprocess.PIPE)
for f in H:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
# morph join: positions glide from take C to take A over a..b, pixels switch over 72..77
A2=[ap(f,1) for f in A];h,w=C[0].shape[:2]
gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
D=cv2.DISOpticalFlow_create(2);gr=lambda f:cv2.cvtColor(f,6)
a,b=60,90;O=[]
ss=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
fw,bw={},{}
for i in range(a,b+1):
    fw[i]=cv2.GaussianBlur(D.calc(gr(C[i]),gr(A2[i]),None),(0,0),6);bw[i]=cv2.GaussianBlur(D.calc(gr(A2[i]),gr(C[i]),None),(0,0),6)
sm=lambda d,i:np.mean([d[j] for j in range(max(a,i-3),min(b,i+3)+1)],0)
print('offset px',round(float(np.abs(sm(fw,75)).mean()),2),round(float(np.percentile(np.abs(sm(fw,75)),99)),1))
for i in range(120):
    if i<a:O.append(C[i]);continue
    if i>b:O.append(A2[i]);continue
    p=float(ss((i-a)/(b-a)));q=float(ss((i-71)/6))
    f=sm(fw,i).astype(np.float32);g=sm(bw,i).astype(np.float32)
    x=cv2.remap(C[i],(gx-p*f[...,0]).astype(np.float32),(gy-p*f[...,1]).astype(np.float32),2,borderMode=1).astype(float)
    y=cv2.remap(A2[i],(gx-(1-p)*g[...,0]).astype(np.float32),(gy-(1-p)*g[...,1]).astype(np.float32),2,borderMode=1).astype(float)
    O.append(np.clip(x*(1-q)+y*q,0,255).astype(np.uint8))
print('step',[round(float(abs(O[i+1].astype(float)-O[i]).mean()),2) for i in range(58,92)])
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 480x854 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 6 -colorspace bt709 -color_primaries bt709 -color_trc bt709 r4m.mp4'.split(),stdin=subprocess.PIPE)
for f in O:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
