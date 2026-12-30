# palm_tone.py IN OUT : takes the pink-red cast off his open palm (Lab a* roll-off, soft mask, hand area only)
import cv2,numpy as np,sys,subprocess
c=cv2.VideoCapture(sys.argv[1]);W,H=1080,1920
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
n=0
while 1:
    ok,f=c.read()
    if not ok:break
    if 12<=n<=100:
        y0,y1,x0,x1=880,1330,240,760;r=f[y0:y1,x0:x1].astype(np.float32)/255;l=cv2.cvtColor(r,cv2.COLOR_BGR2LAB);a=l[...,1];b=l[...,2]
        m=((a>19)&(b>3)).astype(np.uint8);k,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))));core=(a>27)
        keep=np.zeros_like(m)
        for i in range(1,k):
            if st[i,4]>900 and (core&(lab==i)).sum()>.3*st[i,4]: keep[lab==i]=1
        w=cv2.GaussianBlur(cv2.dilate(keep,np.ones((7,7))).astype(np.float32),(0,0),6)
        if n%8==0:print(n,int(keep.sum()),end=' | ')
        a2=np.minimum(a,17+(a-17)*.25);l2=l.copy();l2[...,1]=a+(a2-a)*w;l2[...,2]=b+(np.maximum(b,17)-b)*.8*w;l2[...,0]=l[...,0]*(1-.14*w)
        f[y0:y1,x0:x1]=np.clip(cv2.cvtColor(l2,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
    p.stdin.write(f.tobytes());n+=1
p.stdin.close();p.wait()
