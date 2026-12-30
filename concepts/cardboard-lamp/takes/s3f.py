import cv2,numpy as np,subprocess
c=cv2.VideoCapture('S3n.mp4');F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
print(len(F));s=[cv2.resize(cv2.cvtColor(f,6),(270,480)).astype(float) for f in F]
d=lambda i,j:np.abs(s[i]-s[j]).mean()
print('light',max(range(1,len(F)),key=lambda i:d(i,i-1)))
L=46
best=min(((d(a+k-1,L-(32-k)),a,k) for a in range(0,8) for k in range(16,28) if a+k<=L-(32-k)))
_,a,k=best;print('join',best,'typical',np.median([d(i,i-1) for i in range(1,45)]))
A=F[a:a+k];B=F[L-(32-k):L]
seq=A+B;seq[k-1]=cv2.addWeighted(A[-1],.67,B[0],.33,0);seq[k]=cv2.addWeighted(A[-1],.33,B[0],.67,0)
lit=F[L:90];idx=np.linspace(0,len(lit)-1,49).round().astype(int);seq+= [lit[i] for i in idx]
print(len(seq));p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 10 -preset veryfast -pix_fmt yuv420p S3f.mp4'.split(),stdin=subprocess.PIPE)
for f in seq:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
