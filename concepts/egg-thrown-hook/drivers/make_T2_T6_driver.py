import cv2,numpy as np,os,sys,subprocess
cd='/home/user/Ai-Dropship-/concepts/egg-thrown-hook/captions/'
def rd(p,a,b):
    c=cv2.VideoCapture(p);F=[]
    for i in range(b):
        r,f=c.read()
        if i>=a:F.append(cv2.resize(f,(720,1280),interpolation=cv2.INTER_AREA))
    return F
def go(n,a,b,cap):
    R=rd('ref.mov',a,b);C=rd('clean.mp4',a,b)
    al=cv2.imread(cd+cap,cv2.IMREAD_UNCHANGED)[:,:,3]
    m=cv2.resize(cv2.dilate((al>10).astype(np.uint8)*255,np.ones((21,21),np.uint8)),(720,1280))
    s=cv2.GaussianBlur((m>40).astype(np.uint8)*255,(7,7),0)[...,None]/255.
    os.makedirs(f'v2/g{n}',exist_ok=True)
    O=[(r*(1-s)+c*s).astype(np.uint8) for r,c in zip(R,C)]
    while len(O)<73:O.append(O[-1])
    for i,o in enumerate(O):cv2.imwrite(f'v2/g{n}/{i:03d}.png',o)
    subprocess.run(f'ffmpeg -v error -y -framerate 24 -i v2/g{n}/%03d.png -c:v libx264 -crf 12 -pix_fmt yuv420p v2/d{n}raw.mp4',shell=True,check=True)
go(2,75,120,'c2.png');go(6,196,212,'c3.png')
a=[cv2.imread(f'v2/g2/{i:03d}.png') for i in(0,20,44)]+[cv2.imread(f'v2/g6/{i:03d}.png') for i in(0,15)]
cv2.imwrite('v2/gg.jpg',np.hstack([cv2.resize(x,(450,800)) for x in a]))
r=cv2.imread('v2/g6/006.png');cv2.imwrite('v2/lampguide.png',cv2.resize(r[660:1070,310:530],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC))
