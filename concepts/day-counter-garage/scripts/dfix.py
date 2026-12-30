import cv2,numpy as np
c=cv2.VideoCapture('drv.mp4');F=[]
while 1:
    k,f=c.read()
    if not k:break
    F.append(f)
sc=F[0].shape[1]/720
sift=cv2.SIFT_create(4000,contrastThreshold=0.01)
box=[0,430,480,900]  # y0? set as x0,y0,x1,y1
x0,y0,x1,y1=20,470,420,860
def lampmask(f):
    m=np.zeros(f.shape[:2],np.uint8);m[y0:y1,x0:x1]=1
    # drop dark shirt and static background via difference to frame 5
    d=cv2.absdiff(f,F[5]).max(2);m&=(d>18).astype(np.uint8);return m*255
def feat(f):
    g=cv2.cvtColor(f,6);return sift.detectAndCompute(g,lampmask(f))
def H(a,b):
    ka,da=feat(a);kb,db=feat(b)
    M=cv2.BFMatcher().knnMatch(da,db,k=2);g=[m for m,n in M if m.distance<.8*n.distance]
    A=np.float32([ka[m.queryIdx].pt for m in g]);B=np.float32([kb[m.trainIdx].pt for m in g])
    T,i=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=3)
    return T,int(i.sum()),len(g)
out=[f.copy() for f in F]
P={42:[(131,590),(236,602),(231,648),(218,772),(165,758),(150,742),(110,726),(118,670),(128,620)],65:[(217,546),(342,543),(344,590),(350,712),(338,730),(292,730),(275,706),(244,686),(234,640),(220,590)]}
def pm(k):
    m=np.zeros(F[0].shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(P[k])],255);return m
for n in range(43,64):
    key=42 if n<=53 else 65
    # chain through neighbours
    T=np.eye(3);p=key;st=1 if n>key else -1;inl=[]
    while p!=n:
        t,i,_=H(F[p],F[p+st]);T=np.vstack([t,[0,0,1]])@T;p+=st;inl.append(i)
    w=cv2.warpAffine(F[key],T[:2],(F[0].shape[1],F[0].shape[0]))
    lm=cv2.warpAffine(pm(key),T[:2],(F[0].shape[1],F[0].shape[0]))
    a=cv2.GaussianBlur(F[n],(0,0),4).astype(float).mean(2);b=cv2.GaussianBlur(w,(0,0),4).astype(float).mean(2)
    m=((a-b)>14)&(lm>0)
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));m=cv2.dilate(m,np.ones((15,15)))&(cv2.erode(lm,np.ones((5,5)))>0).astype(np.uint8)
    print(n,min(inl),int(m.sum()))
    al=cv2.GaussianBlur(m.astype(float),(0,0),2.5)[...,None]
    out[n]=(F[n]*(1-al)+w*al).astype(np.uint8)
np.save('drvfix.npy',np.array(out[36:72]))
v=cv2.VideoWriter('drvfix_raw.avi',cv2.VideoWriter_fourcc(*'FFV1'),24,(F[0].shape[1],F[0].shape[0]))
for f in out:v.write(f)
v.release()
r=[]
for n in range(43,64,2):r.append(np.vstack([F[n][530:830,60:380],out[n][530:830,60:380]]))
cv2.imwrite('dfx.jpg',cv2.resize(np.hstack(r),None,fx=.65,fy=.65))
