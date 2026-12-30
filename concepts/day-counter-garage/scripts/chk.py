import cv2,sys,numpy as np
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,f=c.read()
        if not k:return o
        o.append(cv2.resize(cv2.cvtColor(f,6),(180,320)).astype(float))
a=rd(sys.argv[1]);b=rd('ref.mov');print(len(a),len(b))
d=[abs(a[i+1]-a[i]).mean() for i in range(len(a)-1)]
print('cuts',[i+1 for i,x in enumerate(d) if x>20],'max in reveal',max(d[:99]),int(np.argmax(d[:99])))
print('showcase vs posted',np.mean([abs(a[i]-b[i]).mean() for i in range(100,238)]))
