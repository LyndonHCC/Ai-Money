import cv2,numpy as np,subprocess
def rd(f):
    c=cv2.VideoCapture(f);r=[]
    while 1:
        ok,x=c.read()
        if not ok:return r
        r.append(x)
a=rd('p2.mp4');b=rd('hook.mp4');E=88;J=76
g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)
M=np.eye(2,3,dtype=np.float32);cc,M=cv2.findTransformECC(g(b[J]),g(a[E]),M,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),None,5)
print('ecc',cc,M.round(3).tolist())
w=lambda x,k:cv2.warpAffine(x,(np.eye(2,3)*(1-k)+M*k).astype(np.float32),(720,1280),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
al=w(a[E],1);ga=b[J].reshape(-1,3).mean(0)/al.reshape(-1,3).mean(0);print('gain',ga.round(3),'diff raw',np.abs(a[E].astype(float)-b[J]).mean().round(1),'aligned',np.abs(al*ga-b[J]).mean().round(1))
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -c:v libx264 -crf 9 -preset fast -pix_fmt yuv420p hook4.mp4'.split(),stdin=subprocess.PIPE)
n=0
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);gg=lambda x:cv2.cvtColor(np.clip(x,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
Y,X=np.mgrid[0:1280,0:720].astype(np.float32);K=8
def wf(x,f):return cv2.remap(x.astype(np.float32),X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
for i in range(E):
    k=np.clip((i-(E-16))/16,0,1);k=k*k*(3-2*k);x=w(a[i],k).astype(float)*(1+(ga-1)*k)
    if i>=E-K:
        t=(i-(E-K)+1)/(K+1);t=t*t*(3-2*t);r=b[max(J-1-(E-1-i)//2,J-4)].astype(float)
        fxr=cv2.GaussianBlur(D.calc(gg(x),gg(r),None),(0,0),4);frx=cv2.GaussianBlur(D.calc(gg(r),gg(x),None),(0,0),4)
        m=np.clip((t-.35)/.3,0,1);x=wf(x,frx*t)*(1-m)+wf(r,fxr*(1-t))*m
    p.stdin.write(np.clip(x,0,255).astype(np.uint8).tobytes());n+=1
for x in b[J:180]:p.stdin.write(x.tobytes());n+=1
p.stdin.close();p.wait();print(n)
