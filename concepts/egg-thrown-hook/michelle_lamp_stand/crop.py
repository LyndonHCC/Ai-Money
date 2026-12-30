import cv2,numpy as np,subprocess,scipy.ndimage as nd
a=np.load('trk.npy');P={int(k):(x,y) for k,x,y in a};P[6]=(284,337);P[5]=(279,337)
ks=list(range(5,41));xy=nd.gaussian_filter1d(np.array([P[k] for k in ks],float),1.2,axis=0)*1.5
np.save('ctr.npy',xy)
c=cv2.VideoCapture('hz.mp4');F=[c.read()[1] for _ in range(41)]
W=250;s=1080/W
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1080 -r 30 -i - -c:v libx264 -crf 10 -pix_fmt yuv420p face2.mp4',shell=True,stdin=subprocess.PIPE)
o=ks+list(range(39,15,-1))
for k in o[:60]:
    x,y=xy[k-5];M=np.float32([[s,0,-(x-W/2)*s],[0,s,-(y+6-W/2)*s]])
    f=cv2.warpAffine(F[k],M,(1080,1080),flags=cv2.INTER_LANCZOS4);p.stdin.write(f.tobytes())
    if k==20 and o.index(k)==15:cv2.imwrite('f20.jpg',cv2.resize(f,(700,700)))
p.stdin.close();p.wait()
