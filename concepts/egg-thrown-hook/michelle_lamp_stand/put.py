import cv2,numpy as np
a=cv2.VideoCapture('ls.mp4');b=cv2.VideoCapture('face.mp4');c=cv2.VideoCapture('tz.mp4')
A=[];B=[]
while 1:
    r,f=a.read()
    if not r:break
    A.append(f)
while 1:
    r,f=b.read()
    if not r:break
    B.append(f)
print(len(A),len(B))
off=min(range(-2,3),key=lambda o:np.mean([np.abs(cv2.resize(A[i+o],(270,270)).astype(int)-cv2.resize(B[i],(270,270)).astype(int)).mean() for i in range(6,30,4)]))
print('offset',off,[round(np.abs(cv2.resize(A[i+off],(270,270)).astype(int)-cv2.resize(B[i],(270,270)).astype(int)).mean(),2) for i in range(4,32,4)])
# feathered whole-crop mask
m=np.zeros((480,480),np.float32);m[30:450,30:450]=1;m=cv2.GaussianBlur(m,(61,61),0)[...,None]
import subprocess
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 8 -pix_fmt yuv420p v1.mp4'.split(),stdin=subprocess.PIPE)
i=0
while 1:
    r,f=c.read()
    if not r:break
    w=1. if 5<=i<=29 else {30:.7,31:.3,4:.5}.get(i,0)
    if w:
        s=cv2.resize(A[i+off],(480,480),interpolation=cv2.INTER_AREA).astype(np.float32)
        R=f[290:770,290:770].astype(np.float32);k=m*w
        f=f.copy();f[290:770,290:770]=np.clip(R*(1-k)+s*k,0,255).astype(np.uint8)
    p.stdin.write(f.tobytes());i+=1
p.stdin.close();p.wait();print(i)
