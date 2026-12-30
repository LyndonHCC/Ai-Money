import cv2,numpy as np,subprocess
v=cv2.VideoCapture('d3.mp4');p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -an -c:v libx264 -crf 14 -pix_fmt yuv420p d3b.mp4',shell=True,stdin=subprocess.PIPE);T=[];n=0
while 1:
    r,im=v.read()
    if not r:break
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);H,S,V=cv2.split(h)
    m=(((H>163)|(H<6))&(S>70)&(V<150)).astype(np.uint8);m[760:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));m[:,:]=cv2.dilate(m,np.ones((7,7),np.uint8))
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None];g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[...,None].astype(np.float32)*.42
    o=np.clip(im*(1-a)+g*a,0,255).astype(np.uint8);p.stdin.write(o.tobytes())
    if n%16==0:T.append(cv2.resize(o,(300,533)))
    n+=1
p.stdin.close();p.wait();cv2.imwrite('t.jpg',np.hstack(T));print(n)
