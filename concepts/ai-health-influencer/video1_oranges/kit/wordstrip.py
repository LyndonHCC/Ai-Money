# ws.py OUT T0 STEP N x y w vids...   mouth strip with the word being said
import sys,cv2,numpy as np,json
out,t0,st,n,x,y,w=sys.argv[1],float(sys.argv[2]),*map(int,sys.argv[3:8]);W=json.load(open('words.json'));R=[]
for v in sys.argv[8:]:
  c=cv2.VideoCapture(v);o=[]
  for i in range(n):
    ok,f=c.read()
    if not ok:break
    if i%st:continue
    t=t0+i/30;k=[q[2] for q in W if q[0]<=t<q[1]];z=cv2.resize(f[y:y+w,x:x+w],(140,140));cv2.putText(z,(k or ['-'])[0],(3,135),0,.45,(0,255,255),1);o.append(z)
  while len(o)%18:o.append(np.zeros((140,140,3),np.uint8))
  R+= [np.hstack(o[a:a+18]) for a in range(0,len(o),18)]+[np.full((6,2520,3),255,np.uint8)]
cv2.imwrite(out,np.vstack(R))
