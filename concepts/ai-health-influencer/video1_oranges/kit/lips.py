import sys,cv2,numpy as np,subprocess
# lips.py out aud t0 step boxes... : rows raw/synced mouth crops with dB; box list "f0:f1:x:y:w"
out,aud,t0,st=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); vids=sys.argv[5].split(','); bx=[list(map(int,b.split(':'))) for b in sys.argv[6:]]
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',aud,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
rows=[]
for v in vids:
  c=cv2.VideoCapture(v);F=[]
  while 1:
    ok,x=c.read()
    if not ok:break
    F.append(x)
  o=[]
  for f0,f1,x,y,w in bx:
    for i in range(f0,min(f1,len(F)),st):
      z=cv2.resize(F[i][max(0,y):max(0,y)+w,x:x+w],(110,110)); j=int((t0+i/30)*16000); d=20*np.log10(np.sqrt((a[j:j+1000]**2).mean())+1e-6)
      cv2.putText(z,f'{i} {d:.0f}',(2,12),0,.4,(0,255,255) if d>-32 else (0,0,255),1); o.append(z)
  rows.append(o)
n=22; L=[]
for k in range(0,len(rows[0]),n):
  for r in rows:
    s=r[k:k+n]; s=s+[np.zeros((110,110,3),np.uint8)]*(n-len(s)); L.append(np.hstack(s))
cv2.imwrite(out,np.vstack(L))
