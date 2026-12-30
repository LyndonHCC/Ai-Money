# br.py in out a b : rebuild frames a+1..b-1 from clean frames a,b, motion measured through the chain of real frames
import cv2,sys,numpy as np,subprocess
inp,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
c=cv2.VideoCapture(inp);F=[]
while 1:
    k,f=c.read()
    if not k:break
    F.append(f)
h,w=F[0].shape[:2];gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
D=cv2.DISOpticalFlow_create(2);G=[cv2.cvtColor(f,6) for f in F]
def fl(i,j):return D.calc(G[i],G[j],None)
def chain(i,j): # backward map: for pixel in i, where in j
    st=1 if j>i else -1;X,Y=gx.copy(),gy.copy();p=i
    while p!=j:
        f=fl(p,p+st);X,Y=X+cv2.remap(f[...,0],X,Y,1,borderMode=1),Y+cv2.remap(f[...,1],X,Y,1,borderMode=1);p+=st
    return X,Y
O=[f.copy() for f in F]
for n in range(a+1,b):
    A=cv2.remap(F[a],*chain(n,a),2,borderMode=1);B=cv2.remap(F[b],*chain(n,b),2,borderMode=1)
    t=(n-a)/(b-a)
    C=F[n].astype(np.float32);A=A.astype(np.float32);B=B.astype(np.float32)
    er=lambda X:cv2.GaussianBlur(abs(X-C).mean(2),(0,0),1.5)
    ea,eb=er(A),er(B);wa=(1-t)*np.exp(-ea/4)+1e-6;wb=t*np.exp(-eb/4)+1e-6
    M=(A*wa[...,None]+B*wb[...,None])/(wa+wb)[...,None]
    O[n]=np.clip(M,0,255).astype(np.uint8);print(n,round(float(np.minimum(ea,eb).mean()),2))
r=[]
for S in(F,O):r.append(np.hstack([S[n][170:570,20:390] for n in range(a,b+1)]))
cv2.imwrite('br.jpg',np.vstack(r))
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 8 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {out}'.split(),stdin=subprocess.PIPE)
for f in O:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
