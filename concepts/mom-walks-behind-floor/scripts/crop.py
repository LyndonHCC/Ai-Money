import cv2,numpy as np,json,subprocess
from scipy.ndimage import gaussian_filter1d as g
c=json.load(open('m1.json'));k=1.5;S=360
i=[r[0] for r in c if r[0]>=24];cx=[];ty=[]
for f,x,y,w,h,a in c:
    if f<24: continue
    cx.append((x+w/2+8)*k);ty.append(y*k)
n=np.arange(97);X=g(np.interp(n,i,cx),3);Y=g(np.interp(n,i,ty),3)
x0=np.clip(np.round(X-S/2),0,1080-S).astype(int);y0=np.clip(np.round(Y-40),0,1920).astype(int)
np.save('path.npy',np.stack([x0,y0],1));print(x0[::12],y0[::12])
v=cv2.VideoCapture('up.mp4');p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1080 -r 30 -i - -c:v libx264 -crf 10 -pix_fmt yuv420p face.mp4',shell=True,stdin=subprocess.PIPE)
t=[]
for f in n:
    r,im=v.read();q=cv2.resize(im[y0[f]:y0[f]+S,x0[f]:x0[f]+S],(1080,1080),interpolation=cv2.INTER_LANCZOS4);p.stdin.write(q.tobytes())
    if f%8==0:t.append(cv2.resize(q,(240,240)))
p.stdin.close();p.wait();cv2.imwrite('p.jpg',np.vstack([np.hstack(t[:6]),np.hstack(t[6:12])]))
