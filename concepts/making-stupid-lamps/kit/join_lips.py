import cv2,numpy as np,subprocess
def load(p):
    c=cv2.VideoCapture(p);F=[]
    while True:
        r,f=c.read()
        if not r: break
        F.append(cv2.resize(f,(720,1280),interpolation=cv2.INTER_LANCZOS4))
    return F
W=load('w2_24.mp4');R=load('r1_24.mp4')
lap=lambda f:cv2.Laplacian(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.CV_64F).var()
def us(f,a,s=1.5):
    b=cv2.GaussianBlur(f,(0,0),s);return cv2.addWeighted(f,1+a,b,-a,0)
R2=[us(f,.7) for f in R];tgt=np.mean([lap(R2[i]) for i in (47,50,53)])
best=None
for s in (.4,.5,.6,.7,.8,.9,1.0,1.2):
    v=np.mean([lap(cv2.GaussianBlur(W[i],(0,0),s)) for i in (40,43,46)])
    if best is None or abs(v-tgt)<best[1]: best=(s,abs(v-tgt),v)
print('render',tgt,'wan raw',lap(W[46]),'blur',best)
W2=[cv2.GaussianBlur(f,(0,0),best[0]).astype(np.float32) for f in W]
# per-channel mean/std match, measured on same-time frames
mw=np.stack([W2[i] for i in range(0,47,6)]);mr=np.stack([R2[i] for i in range(0,47,6)]).astype(np.float32)
for c in range(3):
    a=mr[...,c].std()/mw[...,c].std();b=mr[...,c].mean()-a*mw[...,c].mean();print(c,round(float(a),3),round(float(b),2))
    for f in W2:f[...,c]=f[...,c]*a+b
low=lambda f:cv2.GaussianBlur(f.astype(np.float32),(0,0),45)
D=np.clip(low(R2[47])-low(W2[46]),-14,14)
for i in range(47):
    t=np.clip((i-22)/24,0,1);W2[i]+=D*(t*t*(3-2*t))
O=[np.clip(f,0,255).astype(np.uint8) for f in W2]+R2[47:79];print(len(O))
print('steps 42-52',[round(float(cv2.absdiff(O[i],O[i-1]).mean()),1) for i in range(42,53)])
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -c:v libx264 -crf 10 -pix_fmt yuv420p t01_new2.mp4'.split(),stdin=subprocess.PIPE)
for f in O:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
cv2.imwrite('seam.jpg',np.hstack([O[i][:900] for i in (46,47)]))
cv2.imwrite('capt2.jpg',cv2.imread('capt.jpg')[100:240,700:1000])
