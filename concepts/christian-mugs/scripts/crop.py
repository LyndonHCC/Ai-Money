import cv2,numpy as np,subprocess
from scipy.ndimage import gaussian_filter1d as g
S=360;N=99
K={0:(131,331),4:(171,322),8:(225,319),12:(258,310),30:(500,200),34:(549,180),38:(562,171),42:(630,148),46:(697,115),50:(766,71),55:(833,38),60:(888,10),98:(888,10)}
n=np.arange(N);k=sorted(K);X=g(np.interp(n,k,[K[i][0] for i in k]),1.5);Y=g(np.interp(n,k,[K[i][1] for i in k]),1.5)
x0=np.clip(np.round(X-S/2),0,1080-S).astype(int);y0=np.clip(np.round(Y-S/2),0,1920-S).astype(int);np.save('path.npy',np.stack([x0,y0],1))
v=cv2.VideoCapture('hup.mp4');p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1080 -r 30 -i - -c:v libx264 -crf 10 -pix_fmt yuv420p face.mp4',shell=True,stdin=subprocess.PIPE);T=[]
for f in n:
    r,im=v.read();q=cv2.resize(im[y0[f]:y0[f]+S,x0[f]:x0[f]+S],(1080,1080),interpolation=cv2.INTER_LANCZOS4);p.stdin.write(q.tobytes())
    if f in(0,5,10,34,38,42,46,50,54,58,62):T.append(cv2.resize(q,(230,230)))
p.stdin.close();p.wait();cv2.imwrite('t.jpg',np.hstack(T));print(x0[42],y0[42])
