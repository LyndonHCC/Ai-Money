import cv2,numpy as np,mediapipe as mp,sys
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
D=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='/home/user/Ai-Dropship-/tools/video_qa/models/face_landmarker.task'),num_faces=1))
W=[('Boy',.16,.42),('noBody',.44,.74),('at this',.76,.92),('church',.94,1.12),('wants',1.16,1.36),('those',1.38,1.5),('stu',1.52,1.72),('Pid',1.72,1.88),('la',1.88,2.12),('MP',2.12,2.24),('END',2.26,3.1)]
n=sys.argv[1];c=cv2.VideoCapture(n+'.mp4');T=[];A=[];pre=None;J=[]
x0,y0=(400,320) if n[0]=='h' else (480,330)
cx,cy=float(sys.argv[2]),float(sys.argv[3])
for i in range(96):
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(90,160)).astype(float);J.append(0 if pre is None else np.abs(g-pre).mean());pre=g
    s=90;a,b=max(0,int(cx-s)),max(0,int(cy-s));q=f[b:b+2*s,a:a+2*s];big=cv2.resize(q,None,fx=4,fy=4,interpolation=3)
    r=D.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(big,cv2.COLOR_BGR2RGB)))
    if r.face_landmarks:
        L=np.array([[p.x*q.shape[1],p.y*q.shape[0]] for p in r.face_landmarks[0]]);A.append(np.linalg.norm(L[13]-L[14])/np.linalg.norm(L[61]-L[291]));m=L[1]+[a,b];cx,cy=.6*cx+.4*m[0],.6*cy+.4*m[1];mo=(L[13]+L[14])/2+[a,b]
    else:A.append(np.nan);vx=0;mo=np.array([cx,cy+20])
    if i%2==0 and i<90:
        t=i/30;w=[k for k,s1,e in W if s1<=t<e];h=34;a,b=int(max(0,min(mo[0]-h,720-2*h))),int(mo[1]-h);z=cv2.resize(f[b:b+2*h,a:a+2*h],(170,170),interpolation=3);cv2.putText(z,f'{t:.2f} {w[0] if w else ""}',(3,14),0,.45,(0,255,255),1);T.append(z)
A=np.array(A);print(n,'missing',int(np.isnan(A).sum()),'jump max',round(max(J[1:]),1),'med',round(np.median(J),1),' '.join(f"{k}:{np.nanmin(A[int(s*30):int(e*30)+1]):.2f}-{np.nanmax(A[int(s*30):int(e*30)+1]):.2f}" for k,s,e in W))
while len(T)%15:T.append(T[-1]*0)
cv2.imwrite(n+'_l.jpg',np.vstack([np.hstack(T[k:k+15]) for k in range(0,len(T),15)]))
