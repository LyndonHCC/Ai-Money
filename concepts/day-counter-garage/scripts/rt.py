# rt.py in out: 30fps/120f -> 24fps/100f, real speed to 3.0 s, final hold eased
import cv2,sys,numpy as np,subprocess
from multiprocessing import Pool
cv2.setNumThreads(1)
c=cv2.VideoCapture(sys.argv[1]);F=[]
while 1:
    k,f=c.read()
    if not k:break
    F.append(f)
h,w=F[0].shape[:2];gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def one(n):
    t=n/24;t=t if t<=3 else 3+(t-3)*(119/30-3)/(99/24-3)
    s=min(t*30,len(F)-1);i=int(s+1e-6);a=s-i
    if a<.04 or i+1>=len(F):return F[i]
    if a>.96:return F[i+1]
    A,B=F[i],F[i+1];sc=.5
    ga,gb=[cv2.resize(cv2.cvtColor(x,6),None,fx=sc,fy=sc) for x in(A,B)]
    D=cv2.DISOpticalFlow_create(1)
    def up(f):return cv2.resize(f,(w,h))/sc
    f1=up(D.calc(ga,gb,None));f0=up(D.calc(gb,ga,None))
    wa=cv2.remap(A,gx-a*f1[...,0],gy-a*f1[...,1],1,borderMode=1)
    wb=cv2.remap(B,gx-(1-a)*f0[...,0],gy-(1-a)*f0[...,1],1,borderMode=1)
    return cv2.addWeighted(wa,1-a,wb,a,0)
if __name__=='__main__':
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 10 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
    with Pool() as P:
        for f in P.imap(one,range(100)):p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
