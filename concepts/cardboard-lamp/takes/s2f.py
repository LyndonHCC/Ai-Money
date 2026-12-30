import cv2,numpy as np,subprocess
# N1 = drop + landing (d89d0064), N4 = bottom gives way (3b9c8856), both Topaz 1080p. Fast fall = skipped frames, never stretched.
def rd(p):
    c=cv2.VideoCapture(p);F=[]
    while 1:
        ok,f=c.read()
        if not ok:return F
        F.append(f)
a,b=rd('N1.mp4'),rd('N4.mp4');k=1080/716
top={19:402,20:417,21:439,22:459,23:475,24:492,25:520,26:570,27:620,28:705,29:733,30:747,31:820}
for n,t in top.items(): # the model painted the flashlight's back cap white: tone it back to the flashlight's own black
    f=b[n].astype(np.float32);y0,y1=int((420+t-(48 if t<560 else 75))*k),min(int((420+t+22)*k),1920);x0,x1=int((430+68)*k),int((430+162)*k)
    r=f[y0:y1,x0:x1];h=cv2.cvtColor(r.astype('uint8'),cv2.COLOR_BGR2HSV);m=((h[...,1]<70)&(h[...,2]>125)).astype('uint8')
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)));q,l,s,c=cv2.connectedComponentsWithStats(m)
    if q<2: print(n,'none');continue
    j=1+int(np.argmax([s[z][4]*(h[...,2][l==z].mean()) for z in range(1,q)]));m=(l==j).astype('uint8');print(n,s[j].tolist())
    m=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(2,(13,13))).astype(np.float32),(0,0),2)[...,None]
    g=r.mean(2,keepdims=True);f[y0:y1,x0:x1]=r*(1-m)+(np.clip(g*.10,0,30)+18)*m;b[n]=np.clip(f,0,255).astype('uint8')
sm=lambda f:cv2.resize(cv2.cvtColor(f,6),(270,480)).astype(float)
r=rd('R1.mp4') # reaction bcb1cf06: one continuous take from N4 frame 34, no end image; early slow part plays every 3rd frame
lut=[]
for c in range(3): # exposure match at the join
    x,y=[np.cumsum(np.bincount(cv2.resize(f,(540,960))[...,c].ravel(),minlength=256))/518400. for f in(r[0],b[34])]
    t=np.interp(x,y,np.arange(256));t=np.convolve(np.pad(t,8,'edge'),np.ones(17)/17,'valid');lut.append(np.clip(t,0,255).astype('uint8'))
R=lambda f:np.dstack([lut[c][f[...,c]] for c in range(3)])
# even out the periodic 1-frame stutter of the sway: smooth the camera path, move each whole frame by the 1-6 px residual
q=[cv2.GaussianBlur(cv2.resize(cv2.cvtColor(f,6),(540,960)),(0,0),1.5) for f in r];P=[np.zeros(2)]
for i in range(1,len(r)):
    p=cv2.goodFeaturesToTrack(q[i-1],500,.01,8);n,st,_=cv2.calcOpticalFlowPyrLK(q[i-1],q[i],p,None,winSize=(31,31));o=st.ravel()==1
    M,_=cv2.estimateAffinePartial2D(p[o],n[o],method=cv2.RANSAC,ransacReprojThreshold=1.5);u=M@np.array([270,480,1.])-np.array([270,480]);P.append(P[-1]+u*2)
P=np.array(P);S=P.copy()
for c in(0,1):S[:,c]=np.convolve(np.pad(P[:,c],4,'reflect',reflect_type='odd'),np.hanning(11)[1:-1]/np.hanning(11).sum(),'valid')
D=S-P;D[:44]*=np.clip((np.arange(44)-34)/10,0,1)[:,None];print('max shift px',np.abs(D).max(0).round(1))
r=[cv2.warpAffine(f,np.float32([[1,0,D[i,0]],[0,1,D[i,1]]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) if i>34 else f for i,f in enumerate(r)]
ir=list(range(0,45,3))+[45,47]+list(range(48,84))
seq=[a[i] for i in list(range(4,35))+list(range(36,59,2))]+[b[i] for i in(0,4,8,12,14,16,17,19,21,23,25,27,28,31,33)]+[R(r[i]) for i in ir];need=0
print('n4-r1',np.abs(sm(b[34])-sm(R(r[0]))).mean().round(2),'steps',' '.join('%.1f'%np.abs(sm(seq[t])-sm(seq[t-1])).mean() for t in range(1,len(seq))))
print(len(seq),need)
cv2.imwrite('chk.jpg',np.hstack([cv2.resize(b[i][1000:1920,560:1000],(230,480)) for i in(17,19,21,23,25,27,28,31)]))
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 10 -preset veryfast -pix_fmt yuv420p S2f.mp4'.split(),stdin=subprocess.PIPE)
for f in seq:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
