import cv2,numpy as np,subprocess
def rd(p,mx=999):
    c=cv2.VideoCapture(p);o=[]
    while len(o)<mx:
        r,f=c.read()
        if not r:break
        o.append(f)
    return o
T=rd('thz.mp4');V=rd('v1.mp4');Z=rd('tz.mp4',80);print(len(T),len(V))
M={21:26,22:28,23:29,24:31,25:34,26:35,27:36,28:37,29:38,30:39,31:40,32:41,33:42,34:43,35:44,36:45}
for n in range(37,75): 
    if round(n*1.25)<=83: M[n]=round(n*1.25)
out=list(V)
for n,r in M.items():
    R=T[r-24];o=R.astype(np.float32)
    if n<=25:
        # head box around the face; lips come from the lip-synced frame, aligned to the real frame
        x0,y0,w=430+int((n-21)*4),400,230
        a=cv2.cvtColor(V[n],cv2.COLOR_BGR2GRAY)[y0:y0+w,x0:x0+w].astype(np.float32);b=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY)[y0:y0+w,x0:x0+w].astype(np.float32)
        W=np.eye(2,3,dtype=np.float32)
        cc,W=cv2.findTransformECC(b,a,W,cv2.MOTION_TRANSLATION,(3,100,1e-5),None,5)
        S=cv2.warpAffine(V[n],np.array([[1,0,W[0,2]],[0,1,W[1,2]]]),(1080,1920),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP).astype(np.float32)
        m=np.zeros((1920,1080),np.float32)
        # face centre from skin in box of real frame
        cx,cy=x0+w//2,y0+w//2
        cv2.ellipse(m,(cx,cy),(105,105),0,0,360,1,-1);m=cv2.GaussianBlur(m,(41,41),0)[...,None]*{25:.85}.get(n,1)
        o=o*(1-m)+S*m;print(n,r,'ecc',round(cc,3),W[:,2].round(1))
    out[n]=np.clip(o,0,255).astype(np.uint8)
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -vf unsharp=5:5:0.35 -c:v libx264 -profile:v high -preset medium -crf 16 -pix_fmt yuv420p v2.mp4'.split(),stdin=subprocess.PIPE)
for f in out:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
t=[cv2.resize(out[n],(270,480)) for n in range(19,35)]
cv2.imwrite('thr.jpg',np.vstack([np.hstack(t[:8]),np.hstack(t[8:])]))
t=[cv2.resize(out[n][380:700,360:720],(270,240)) for n in range(19,29)];cv2.imwrite('thf.jpg',np.vstack([np.hstack(t[:5]),np.hstack(t[5:])]))
d=[np.abs(cv2.resize(out[i],(270,480)).astype(int)-cv2.resize(out[i-1],(270,480)).astype(int)).mean().round(1) for i in range(16,76)];print(d)
