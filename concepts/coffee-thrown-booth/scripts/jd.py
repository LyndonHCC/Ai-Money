import cv2,numpy as np,sys
for p in sys.argv[1:]:
    v=cv2.VideoCapture(p);l=None;d=[]
    while 1:
        r,f=v.read()
        if not r:break
        f=cv2.resize(f,(179,321)).astype(float)
        if l is not None:d.append(np.abs(f-l).mean())
        l=f
    d=np.array(d);print(p,len(d)+1,'median',round(np.median(d),1),[(int(i+1),round(float(d[i]),1)) for i in np.argsort(d)[-6:]])
