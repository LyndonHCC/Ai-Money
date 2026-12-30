# sheet.py OUT fps start end width file[:offset] ...
import sys,cv2,numpy as np
out,fps,s,e,w=sys.argv[1],*map(float,sys.argv[2:6]); w=int(w); rows=[]
for a in sys.argv[6:]:
  f,_,o=a.partition('@'); c=cv2.VideoCapture(f); r=c.get(5); ts=np.arange(s,e,1/fps); im=[]; fr=[]; 
  while True:
    ok,x=c.read()
    if not ok: break
    h=int(w*x.shape[0]/x.shape[1]); fr.append(cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA))
  print(f,len(fr),r)
  for t in ts:
    i=min(len(fr)-1,int(round((t+float(o or 0))*r))); y=fr[i].copy(); cv2.putText(y,f'{t:.2f}',(4,16),0,.5,(0,255,255),1); im.append(y)
  rows.append(np.hstack(im))
m=min(r.shape[1] for r in rows); cv2.imwrite(out,np.vstack([r[:,:m] for r in rows]))
