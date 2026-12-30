import cv2,numpy as np,subprocess
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        r,f=c.read()
        if not r:break
        o.append(f)
    return o
A=rd('ls2.mp4');B=rd('face2.mp4');F=rd('hz.mp4')[:94];xy=np.load('ctr.npy');print(len(A),len(B),len(F))
s4=lambda f:cv2.resize(f,(270,270)).astype(int)
off=min(range(-2,3),key=lambda o:np.mean([np.abs(s4(A[i+o])-s4(B[i])).mean() for i in range(6,30,4)]));print('off',off)
W=250;s=1080/W
# mask in crop space: head only, large soft ellipse
m=np.zeros((1080,1080),np.float32);cv2.ellipse(m,(517,470),(300,330),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),45)
out=list(F)
for k in range(5,41):
    w={5:1,38:.75,39:.5,40:.25}.get(k,1.)
    x,y=xy[k-5];M=np.float32([[s,0,-(x-W/2)*s],[0,s,-(y+6-W/2)*s]])
    a=A[k-5+off].astype(np.float32);b=B[k-5].astype(np.float32)
    d=cv2.GaussianBlur(a,(0,0),60)-cv2.GaussianBlur(b,(0,0),60);a=a-d   # keep tone
    S=cv2.warpAffine(a,M,(1080,1920),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP) ;mm=cv2.warpAffine(m,M,(1080,1920),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)[...,None]*w
    out[k]=np.clip(F[k]*(1-mm)+S*mm,0,255).astype(np.uint8)
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 8 -pix_fmt yuv420p p1.mp4',shell=True,stdin=subprocess.PIPE)
for f in out:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
import soundfile as sf
v,r=sf.read('line2.wav');v=v if v.ndim==1 else v.mean(1)
t=[]
for k in range(5,41):
    x,y=xy[k-5];x,y=int(x),int(y);g=cv2.resize(out[k][y-60:y+85,x-72:x+73],(260,260),interpolation=cv2.INTER_CUBIC)
    q=v[int(k/30*r):int((k+1)/30*r)];db=20*np.log10(np.sqrt((q**2).mean())+1e-6)
    cv2.putText(g,f'{k} {k/30:.2f}s {db:.0f}',(4,250),0,.6,(0,255,255) if db>-35 else (200,200,200),2);t.append(g)
cv2.imwrite('lip2.jpg',np.vstack([np.hstack(t[i:i+9]) for i in range(0,36,9)]))
