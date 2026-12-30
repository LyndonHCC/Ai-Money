import cv2,numpy as np,subprocess
def rd(p):
    v=cv2.VideoCapture(p);o=[]
    while 1:
        r,f=v.read()
        if not r:return o
        o.append(f)
u,x=rd('u1.mp4'),rd('x2.mp4');h,w=u[0].shape[:2]
x=[cv2.resize(f,(w,h),interpolation=cv2.INTER_LANCZOS4) for f in x]
luts=[]
for c in range(3):
    q=np.linspace(1,99,25);p=np.polyfit(np.percentile(x[0][...,c],q),np.percentile(u[-1][...,c],q),2);luts.append(np.clip(np.polyval(p,np.arange(256)),0,255).astype(np.uint8))
o=u+[cv2.merge([cv2.LUT(f[...,c],luts[c]) for c in range(3)]) for f in x[1:33]]
s=lambda f:cv2.resize(f,(90,160)).astype(float);print(len(o),{f.shape for f in o},'steps 84-100',[round(float(np.abs(s(a)-s(b)).mean()),1) for a,b in zip(o[84:100],o[85:101])])
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 30 -i - -vf scale=720:1280:flags=lanczos,format=yuv420p -c:v libx264 -crf 10 -preset fast hook5.mp4',shell=True,stdin=subprocess.PIPE)
for f in o:P.stdin.write(f.tobytes())
P.stdin.close();P.wait()
cv2.imwrite('sm.jpg',cv2.resize(np.hstack([o[89],o[90],o[92],o[121]]),None,fx=.75,fy=.75))
