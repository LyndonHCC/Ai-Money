import cv2,numpy as np,sys
p,a,b,x,y,w,h=sys.argv[1],*map(int,sys.argv[2:8])
c=cv2.VideoCapture(p);G=[]
for i in range(b):
    r,f=c.read()
    if i>=a:G.append(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[y:y+h,x:x+w])
o=[]
for A,B in zip(G,G[1:]):
    q=cv2.goodFeaturesToTrack(A,200,.01,6);n,s,_=cv2.calcOpticalFlowPyrLK(A,B,q,None,winSize=(31,31),maxLevel=4)
    d=(n-q)[s==1].reshape(-1,2);m=np.median(d,0);o.append(m)
o=np.array(o);v=np.hypot(*o.T)
print(p.split('/')[-1],a,'speed',v.round(1).tolist())
s=[np.median((v[2:-2]/(np.median([v[i:len(v)-4+i] for i in range(5)],0)+.05))[(np.arange(2,len(v)-2)+a)%5==k]) for k in range(5)];print('  by phase',np.round(s,2))
