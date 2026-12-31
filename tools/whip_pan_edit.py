import cv2,numpy as np,os,sys,subprocess,re
W,H=1080,1920
src=open('../cap2.py').read().split("cap([('The concept")[0];ns={};exec(src,ns);cap=ns['cap']
rd=lambda f:cv2.resize(cv2.imread(f),(W,H),interpolation=cv2.INTER_LANCZOS4)
def build(opdir,s0,nop,out,off):
    op=[f'{opdir}/{i:04d}.png' for i in range(s0,s0+nop)]
    N=12;fr=[]
    for q in op[:-5]:fr.append(rd(q))
    st=[f'sc/{i:04d}.png' for i in range(6,98)]
    # whip: 5 last opening frames + 7 first store frames travel along A|mirA|mirB|B
    t=np.linspace(0,1,N+1);pos=3*W*(t*t*(3-2*t))
    for k in range(N):
        A=rd(op[-5+min(k,4)]);B=rd(st[max(0,k-5)])
        S=np.hstack([A,cv2.resize(A[:,-130:],(W,H)),cv2.resize(B[:,:130],(W,H)),B]).astype(np.float32)
        a,b=pos[k],pos[k+1];n=max(1,int((b-a)*0.7));acc=0;ps=np.linspace(a,a+(b-a)*0.7,min(n,60))
        for p in ps:
            p=int(min(p,3*W));acc=acc+S[:,p:p+W]
        fr.append((acc/len(ps)).astype(np.uint8))
    fr+= [rd(q) for q in st[7:]]
    c1=len(op);c2=len(fr)
    fr+=[rd(('cl/%04d.png' if i<303 else 'fr/%04d.png')%i) for i in range(261,386)]
    fr+=[rd(f'fr/{i:04d}.png') for i in range(384,354,-1)]
    n=len(fr);e4=c2+70
    C=[(c1,'v/gO.png'),(c2,'v/gL.png'),(e4,'v/gR.png'),(n,'v/gZ.png')]
    cap([('Don’t show this',''),('to grandma','C')],'v/gO.png',540,740)
    cap([('Don’t show this to grandma','C')],'v/gL.png',540,368)
    cap([('Don’t show',''),('this to',''),('grandma','C')],'v/gR.png',862,303)
    cap([('Comment',''),('“rodeo” for',''),('the link','HC')],'v/gZ.png',862,303)
    im={p:cv2.imread(p,-1).astype(np.float32) for _,p in C}
    P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 17 -preset fast -movflags +faststart {out}_silent.mp4',shell=True,stdin=subprocess.PIPE)
    for i,f in enumerate(fr):
        k=im[next(p for e,p in C if i<e)];a=k[...,3:]/255
        P.stdin.write((f*(1-a)+k[...,:3]*a).astype(np.uint8).tobytes())
    P.stdin.close();P.wait();D=n/30
    subprocess.run(f'ffmpeg -v error -y -ss {off} -t {D} -i choosin_texas_60s.m4a {out}.wav',shell=True,check=True)
    I=float(re.findall(r'I:\s+(-[\d.]+)',subprocess.run(f'ffmpeg -i {out}.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr)[-1])
    subprocess.run(f'ffmpeg -v error -y -i {out}_silent.mp4 -i {out}.wav -map 0:v -map 1:a -c:v copy -af "volume={-14-I}dB,alimiter=limit=0.84:level=0,afade=t=in:d=0.02,afade=t=out:st={D-.36}:d=0.36,aresample=48000" -c:a aac -b:a 256k -movflags +faststart {out}_song.mp4',shell=True,check=True)
    print('frames',n,'cuts',c1,c2,e4)
if __name__=='__main__':build(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],float(sys.argv[5]))
