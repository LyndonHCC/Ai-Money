# python3 rev.py REVCLIP TALKCLIP OUT NA NB : reversed entrance (NA frames) + talk from raw frame 10 (NB frames)
import cv2,numpy as np,sys
R,Tk,O,NA,NB=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
def L(f):
    c=cv2.VideoCapture(f);r=[]
    while 1:
        o,x=c.read()
        if not o:return r
        r.append(x)
r=L(R);b=L(Tk);H=b[0].shape;r=[x if x.shape==H else cv2.resize(x,(H[1],H[0]),interpolation=cv2.INTER_AREA) for x in r];T=b[10].astype(float);l=r[0].astype(float)
print('raw diff first frame',np.abs(l-T).mean().round(2))
g=T.mean((0,1))/l.mean((0,1));print('gain',g)
hi=min(len(r)-1,1+(NA-1)*1.85)
idx=[1+(NA-1-k)*(hi-1)/(NA-1) for k in range(NA)]
out=[np.clip(r[int(round(i))]*g,0,255).astype('uint8') for i in idx]+[b[min(len(b)-1,int(round(10+k*1.25)))] for k in range(NB)]
d=[float(cv2.absdiff(out[i],out[i-1]).mean()) for i in range(1,len(out))]
print(len(out),'around join',[round(x,1) for x in d[NA-6:NA+6]],'max',max(d),int(np.argmax(d))+1)
w=cv2.VideoWriter(O,cv2.VideoWriter_fourcc(*'FFV1'),24,(716,1284));[w.write(x) for x in out];w.release()
