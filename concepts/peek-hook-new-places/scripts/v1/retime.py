import cv2,sys,numpy as np
from scipy.interpolate import PchipInterpolator as P
i,o=sys.argv[1:3];X=eval(sys.argv[3]);Y=eval(sys.argv[4]);N=int(sys.argv[5])
c=cv2.VideoCapture(i);F=[]
while 1:
    k,x=c.read()
    if not k:break
    F.append(x)
p=P(X,Y);w=cv2.VideoWriter(o,cv2.VideoWriter_fourcc(*'FFV1'),24,(480,854));L=None;d=[]
for n in range(N):
    x=F[min(len(F)-1,int(round(float(p(n))*5)))];w.write(x)
    if L is not None:d.append(round(float(cv2.absdiff(x,L).mean()),1))
    L=x
w.release();print(len(F),[round(float(p(n)),1) for n in range(48,68)]);print(d)
