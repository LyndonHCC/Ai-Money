import cv2,numpy as np,subprocess
c=cv2.VideoCapture("d/s2.mp4");F=[]
for i in range(23): F.append(c.read()[1])
g=lambda f:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
o=cv2.SIFT_create(3000);k0,d0=o.detectAndCompute(g(F[0]),None)
M=[]
for f in F:
    k,d=o.detectAndCompute(g(f),None); m=[a for a,b in cv2.BFMatcher().knnMatch(d0,d,k=2) if a.distance<.7*b.distance]
    A,_=cv2.estimateAffinePartial2D(np.float32([k0[x.queryIdx].pt for x in m]),np.float32([k[x.trainIdx].pt for x in m]),ransacReprojThreshold=2); M.append(A)
M=np.array(M); print(M[-1])
t=np.arange(23); S=np.stack([np.polyval(np.polyfit(t,M[:,i,j],3),t) for i in range(2) for j in range(3)],1).reshape(23,2,3)
im=cv2.resize(cv2.imread("g/S2.png"),(720,1280),interpolation=cv2.INTER_AREA)
p=subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p d/s2own.mp4".split(),stdin=subprocess.PIPE)
for i in range(73): p.stdin.write(cv2.warpAffine(im,S[min(i,22)],(720,1280),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).tobytes())
p.stdin.close();p.wait()
