import cv2,numpy as np,subprocess
P=np.load('path.npy');S=360
rd=lambda f,w,h:subprocess.Popen(f'ffmpeg -v error -i {f} -vf scale=in_color_matrix=bt709:in_range=tv,format=bgr24 -f rawvideo -',shell=True,stdout=subprocess.PIPE)
a=rd('up.mp4',0,0).stdout;b=subprocess.Popen('ffmpeg -v error -i fs.mp4 -vf scale=in_color_matrix=bt601:in_range=tv,format=bgr24 -f rawvideo -',shell=True,stdout=subprocess.PIPE).stdout
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 10 hook3.mp4',shell=True,stdin=subprocess.PIPE)
al=np.zeros((S,S),np.float32);al[8:-8,8:-8]=1;al=cv2.GaussianBlur(al,(0,0),3)[...,None]
X0,X1,Y0,Y1=590,665,392,475;A=[]
for f in range(97):
    im=np.frombuffer(a.read(1080*1920*3),np.uint8).reshape(1920,1080,3).copy();q=np.frombuffer(b.read(1080*1080*3),np.uint8).reshape(1080,1080,3)
    og=im.copy();x,y=P[f];c=cv2.resize(q,(S,S),interpolation=cv2.INTER_AREA).astype(np.float32)+np.float32([2.5,1.6,1.9]);r=im[y:y+S,x:x+S].astype(np.float32);im[y:y+S,x:x+S]=np.clip(c*al+r*(1-al),0,255)
    X,Y,U,V=560,340,920,600;h=cv2.cvtColor(og[Y:V,X:U],cv2.COLOR_BGR2HSV);k=((h[...,2]<88)&(h[...,1]<120)).astype(np.uint8);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,l,s,_=cv2.connectedComponentsWithStats(k);w=1+s[1:,4].argmax();cn=cv2.findContours((l==w).astype(np.uint8),0,1)[0];hu=cv2.convexHull(np.vstack(cn));m=np.zeros((1920,1080),np.uint8);cv2.fillConvexPoly(m,hu+[X,Y],1)
    m=np.maximum.accumulate(m,0);m=cv2.dilate(m,np.ones((9,9),np.uint8));m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None];im=np.clip(og*m+im*(1-m),0,255).astype(np.uint8);A.append(s[w,:4].tolist())
    p.stdin.write(im.tobytes())
p.stdin.close();p.wait();print(A[::8])
