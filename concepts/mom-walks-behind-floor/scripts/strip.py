import cv2,numpy as np,sys
def load(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        r,f=c.read()
        if not r:break
        o.append(f)
    return o
F=load(sys.argv[1]);H,W=F[0].shape[:2];cs=[]
for i in range(97):
    f=cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV);m=(((f[...,0]<6)|(f[...,0]>174))&(f[...,1]>190)&(f[...,2]>120)).astype(np.uint8);m[int(H*.45):]=0
    n,l,s,c=cv2.connectedComponentsWithStats(m)
    if n>1:
        k=1+s[1:,4].argmax()
        if s[k,4]>400*(W/720)**2: cs.append((i,*s[k,:5]))
import json;json.dump([[int(x) for x in c] for c in cs],open(sys.argv[2]+'.json','w'))
print(cs[0],cs[len(cs)//2],cs[-1])
t=[];z=W/720
for i,x,y,w,h,a in cs[::3]:
    cx=x+w//2;S=int(110*z);yy=int(y+5*z);p=cv2.copyMakeBorder(F[i],0,0,200,200,cv2.BORDER_CONSTANT)[yy:yy+S,200+cx-S//2:200+cx+S//2]
    p=cv2.resize(p,(230,230),interpolation=3);cv2.putText(p,'%.2f'%(i/30),(4,20),0,.6,(0,255,255),2);t.append(p)
while len(t)%8:t.append(t[-1]*0)
cv2.imwrite(sys.argv[2]+'.jpg',np.vstack([np.hstack(t[k:k+8]) for k in range(0,len(t),8)]))
