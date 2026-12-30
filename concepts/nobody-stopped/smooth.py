import cv2,numpy as np,subprocess,sys
SKIP=set(map(int,sys.argv[1:])) # source frames with a fast hand/prop swing: no in-between there (it ghosts)
c=cv2.VideoCapture('nsz_orig.mp4');F=[]
while 1:
    r,f=c.read()
    if not r:break
    F.append(f)
def step(a,b):
    A,B=[cv2.cvtColor(cv2.resize(x,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(a,b)]
    q=cv2.goodFeaturesToTrack(A,400,.008,8);n,s,_=cv2.calcOpticalFlowPyrLK(A,B,q,None,winSize=(31,31),maxLevel=4)
    v=np.hypot(*(n-q)[s==1].reshape(-1,2).T);return v.mean()
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def mid(a,b):
    A,B=[cv2.cvtColor(cv2.resize(x,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(a,b)]
    f=cv2.resize(cv2.GaussianBlur(dis.calc(A,B,None),(0,0),2),(1080,1920))*2;g=cv2.resize(cv2.GaussianBlur(dis.calc(B,A,None),(0,0),2),(1080,1920))*2
    X,Y=np.meshgrid(np.arange(1080,dtype=np.float32),np.arange(1920,dtype=np.float32))
    p=cv2.remap(a,X-f[...,0]/2,Y-f[...,1]/2,cv2.INTER_LINEAR,borderMode=1);q=cv2.remap(b,X-g[...,0]/2,Y-g[...,1]/2,cv2.INTER_LINEAR,borderMode=1)
    return cv2.addWeighted(p,.5,q,.5,0)
out=[];M=[]
for a,b in [(0,126),(126,204)]:
    S=F[a:b];d=[step(x,y) for x,y in zip(S,S[1:])];drop=set();ins=set()
    last=-9
    for i in range(len(d)):
        nb=[d[j] for j in (i-2,i-1,i+1,i+2) if 0<=j<len(d)]
        if d[i]>1.4*np.median(nb) and i-last>=4 and d[i]>=max(nb) and a+i not in SKIP:
            c=[m for m in range(i+2,i+5) if m<len(d)] or [m for m in range(i-3,i) if m>1 and m not in drop]
            if not c:continue
            m=min(c,key=lambda m:d[m-1]+d[m])
            if d[m-1]+d[m]<1.5*d[i]:ins.add(i);drop.add(m);last=i
    o=[]
    for i,f in enumerate(S):
        if i not in drop:o.append(f)
        if i in ins:M.append((a+i,mid(S[i],S[i+1])));o.append(M[-1][1])
    e=[step(x,y) for x,y in zip(o,o[1:])];J=lambda v:round(float(np.median([abs(v[i]-np.median(v[max(0,i-2):i+3]))/(np.median(v[max(0,i-2):i+3])+.05) for i in range(len(v))])),2)
    print(a,len(S),len(o),'fixed',len(ins),'unevenness',J(d),'->',J(e),'max/median',round(max(d[k]/(np.median(d[max(0,k-2):k+3])+.05) for k in range(len(d))),2),'->',round(max(e[k]/(np.median(e[max(0,k-2):k+3])+.05) for k in range(len(e))),2));out+=o
out+=F[204:]
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 8 -pix_fmt yuv420p nsz.mp4',shell=True,stdin=subprocess.PIPE)
for f in out:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
M=sorted(M,key=lambda x:x[0]);t=[cv2.resize(m,(270,480)) for _,m in M[-16:]]+[cv2.resize(m,(270,480)) for _,m in M[:0]];print([k for k,_ in M],len(out))
while len(t)%8:t.append(t[0]*0)
cv2.imwrite('mids.jpg',np.vstack([np.hstack(t[i:i+8]) for i in range(0,len(t),8)]))
