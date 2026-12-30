import cv2,numpy as np,subprocess,sys
def rd(f,a=0,b=9999):
    c=cv2.VideoCapture('v/'+f+'.mp4');o=[]
    while 1:
        k,x=c.read()
        if not k: break
        o.append(x if x.shape[1]==720 else cv2.resize(x,(720,1280),interpolation=cv2.INTER_LANCZOS4))
    return o[a:b]
who=sys.argv[1];vid=sys.argv[2]
if vid=='A':
    r=rd(who+'a1');l=rd(sys.argv[3]) if len(sys.argv)>3 else None
    if l:
        s=80 if who=='t' else 75;L=len(l);print('lip',L)
        # colour match lip piece to render, eased
        for i in range(L):
            q=r[min(s+i,len(r)-1)].astype(np.float32);x=l[i].astype(np.float32)
            g=np.clip((q.mean((0,1))+1)/(x.mean((0,1))+1),.94,1.06);l[i]=np.clip(x*g,0,255).astype(np.uint8)
        d=lambda a,b:round(float(np.abs(a.astype(int)-b).mean()),1)
        print('seam in',d(r[s-1],l[0]),'normal',d(r[s-2],r[s-1]),d(l[0],l[1]),'| out',d(l[-1],r[s+L]),d(l[-1],r[s+L-1]),'normal',d(r[s+L],r[s+L+1]),d(l[-2],l[-1]))
        r[s:s+L]=l
    fr=r[9:197]+(rd('a2',0,24) if 1 else [])+rd(who+'a3',0,27)+rd(who+'a4',0,27)+rd(who+'a5',0,48)
    print(len(fr));fr+=rd('a6',0,33) if who=='m' else []
else:
    fr=rd(who+'b1',0,90)+rd(who+'b2',0,46)+(rd(who+'b3',28,74) if who=='t' else rd(who+'b3',0,46))+rd(who+'b4',0,42)+rd(who+'b5',0,46)+rd(who+'b6',0,44);print(len(fr));fr+=rd(who+'b7',0,63)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -c:v libx264 -crf 10 -preset fast -pix_fmt yuv420p new_{who}{vid}.mp4',shell=True,stdin=subprocess.PIPE)
for f in fr:p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print(who,vid,len(fr))
