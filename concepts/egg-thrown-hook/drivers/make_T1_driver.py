import cv2,numpy as np
def fr(p,n):
    c=cv2.VideoCapture(p);return [cv2.resize(c.read()[1],(720,1280),interpolation=cv2.INTER_AREA) for _ in range(n)]
R=fr('ref.mov',74);C=fr('clean.mp4',75)
cap=cv2.imread('/home/user/Ai-Dropship-/concepts/egg-thrown-hook/captions/c1.png',cv2.IMREAD_UNCHANGED)[:,:,3]
m=cv2.resize(cv2.dilate((cap>10).astype(np.uint8)*255,np.ones((17,17),np.uint8)),(720,1280));m=(m>40).astype(np.uint8)*255
soft=cv2.GaussianBlur(m,(5,5),0)[...,None]/255.
box=(slice(120,520),slice(100,620))
for i,r in enumerate(R):
    # best temporal match
    best=min(range(max(0,i-1),min(75,i+2)),key=lambda j:np.abs(C[j][560:760].astype(int)-r[560:760]).mean())
    c=C[best].copy()
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV)
    y=((hsv[...,0]>20)&(hsv[...,0]<34)&(hsv[...,1]>120)&(hsv[...,2]>110)).astype(np.uint8)*255
    y[460:]=0
    y=cv2.dilate(cv2.morphologyEx(y,cv2.MORPH_OPEN,np.ones((3,3))),np.ones((13,13)))
    o=(r*(1-soft)+c*soft).astype(np.uint8)
    bad=cv2.bitwise_and(y,m)
    if bad.any(): o=cv2.inpaint(o,bad,5,cv2.INPAINT_TELEA)
    cv2.imwrite(f'v2/f/{i:03d}.png',o)
    if i%12==0:print(i,best)
cv2.imwrite('v2/dchk.jpg',np.hstack([cv2.imread(f'v2/f/{i:03d}.png')[60:560,60:640] for i in (5,28,33,35,40,55)]))
