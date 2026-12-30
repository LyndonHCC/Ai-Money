# usage: track_comp.py SRC OUT plan.json   plan: [{"s":30,"e":81,"k":55,"img":"path.png"}...]
import cv2,sys,json,numpy as np,subprocess
src,out,plan=sys.argv[1],sys.argv[2],json.load(open(sys.argv[3]))
T=float(sys.argv[4]) if len(sys.argv)>4 else 34
c=cv2.VideoCapture(src);F=[]
while True:
    ok,f=c.read()
    if not ok:break
    F.append(f)
H0,W0=F[0].shape[:2];O=[f.copy() for f in F]
orb=cv2.ORB_create(3000);bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def homog(a,b,ma=None,mb=None):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    ka,da=orb.detectAndCompute(ga,None if ma is None else (1-ma)*255);kb,db=orb.detectAndCompute(gb,None if mb is None else (1-mb)*255)
    if da is None or db is None:return None,0
    m=bf.match(da,db)
    if len(m)<12:return None,0
    pa=np.float32([ka[x.queryIdx].pt for x in m]);pb=np.float32([kb[x.trainIdx].pt for x in m])
    H,inl=cv2.findHomography(pa,pb,cv2.RANSAC,3.0)
    return H,(0 if inl is None else int(inl.sum()))

import mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
_lm=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'models','pose_landmarker.task')),running_mode=vision.RunningMode.IMAGE,num_poses=3,output_segmentation_masks=True,min_pose_detection_confidence=0.3))
def pmask(f,grow=6):
    r=_lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)))
    m=np.zeros(f.shape[:2],np.uint8)
    for sm in (r.segmentation_masks or []): m|=(sm.numpy_view().reshape(f.shape[:2])>0.4).astype(np.uint8)
    return cv2.dilate(m,np.ones((3,3),np.uint8),iterations=grow) if grow else m
def build(key,img,p):
    E=cv2.resize(cv2.imread(img),(W0,H0),interpolation=cv2.INTER_AREA)
    # align edit to key: feature homography with people masked out, then ECC refine
    Hk,nk=homog(E,key,pmask(E,6),pmask(key,6))
    if Hk is not None and nk>=30: E=cv2.warpPerspective(E,Hk,(W0,H0),borderMode=cv2.BORDER_REPLICATE)
    warp=np.eye(2,3,dtype=np.float32)
    try:
        _,warp=cv2.findTransformECC(cv2.cvtColor(key,cv2.COLOR_BGR2GRAY).astype(np.float32),cv2.cvtColor(E,cv2.COLOR_BGR2GRAY).astype(np.float32),warp,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-5),None,5)
        if np.abs(warp[:,2]).max()<8: E=cv2.warpAffine(E,warp,(W0,H0),flags=cv2.INTER_LINEAR+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    except cv2.error: pass
    print('align',img,nk)
    if p.get('norm'):
        g=(cv2.GaussianBlur(key.astype(np.float32),(0,0),60)+1)/(cv2.GaussianBlur(E.astype(np.float32),(0,0),60)+1)
        E=(E.astype(np.float32)*g).clip(0,255).astype(np.uint8)
    d=np.abs(cv2.GaussianBlur(E,(5,5),0).astype(np.float32)-cv2.GaussianBlur(key,(5,5),0).astype(np.float32)).max(2)
    m=(d>p.get('T',T)).astype(np.uint8);kk=np.ones((5,5),np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,kk);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,kk,iterations=3)
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if st[i,4]<120:m[lab==i]=0
    if 'keep' in p:  # optional list of boxes x0,y0,x1,y1 (fractions) where decor may appear
        km=np.zeros_like(m)
        for b in p['keep']:km[int(b[1]*H0):int(b[3]*H0),int(b[0]*W0):int(b[2]*W0)]=1
        m=m*km
    if 'excl' in p:  # boxes (pixels in key frame) to drop, e.g. grey safety box
        for b in p['excl']:m[max(0,b[1]-6):b[3]+6,max(0,b[0]-6):b[2]+6]=0
    # fill each decor item solid (convex hull) so thin frame edges are kept
    n2,lab2,st2,_=cv2.connectedComponentsWithStats(m);hm=np.zeros_like(m)
    for i in range(1,n2):
        cs,_=cv2.findContours((lab2==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        comp=(lab2==i).astype(np.uint8);hl=np.zeros_like(m)
        cv2.fillPoly(hl,[cv2.convexHull(np.vstack(cs))],1)
        # hull only when it stays tight (a lone item); merged blobs keep their own shape
        hm|= hl if hl.sum()<1.6*comp.sum() else cv2.morphologyEx(comp,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    m=hm
    # fill holes inside items (white jersey on a pale wall) and drop blobs in the lower frame (decor hangs high)
    n3,lab3,st3,cen3=cv2.connectedComponentsWithStats(m)
    for i in range(1,n3):
        if cen3[i][1]>0.55*m.shape[0]: m[lab3==i]=0
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(m,cs,-1,1,-1)
    # keep the source's own string lights: exclude bright point lights of the key frame
    gk=cv2.cvtColor(key,cv2.COLOR_BGR2GRAY).astype(np.float32)
    lt=((gk-cv2.GaussianBlur(gk,(0,0),8))>16)&(gk>110)
    lt=cv2.dilate(lt.astype(np.uint8),np.ones((3,3),np.uint8),iterations=6)
    lt=cv2.morphologyEx(lt,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8))
    if p.get('nolights',1): m=m*(1-lt)
    m=cv2.dilate(m,kk,iterations=1)
    cv2.imwrite(img.replace('.png','_mask.png'),m*255)
    return E,m
log=[]
kk=np.ones((5,5),np.uint8)
for p in plan:
    s,e,k=p['s'],p['e'],p['k']
    key=F[k];E,m=build(key,p['img'],p);Pk=pmask(key,8)|pmask(E,8);m=m*(1-Pk)
    if 'k2' in p:  # second key fills decor the person hides in the first
        k2=p['k2'];K2=F[k2];E2,m2=build(K2,p['img2'],p);m2=m2*(1-(pmask(K2,8)|pmask(E2,8)))
        H21,_=homog(K2,key)
        if H21 is not None:
            E2w=cv2.warpPerspective(E2,H21,(W0,H0));m2w=cv2.warpPerspective(m2,H21,(W0,H0),flags=cv2.INTER_NEAREST)
            K2w=cv2.warpPerspective(K2,H21,(W0,H0));fill=(m2w>0)&(m==0)
            E=E.copy();E[fill]=E2w[fill];key=key.copy();key[Pk>0]=K2w[Pk>0];m=m|fill.astype(np.uint8)
    cv2.imwrite(p['img'].replace('.png','_mask2.png'),m*255)
    # solid item alpha: changed pixels inside the decor mask, closed and hole-filled per item
    dd=np.abs(cv2.GaussianBlur(E,(3,3),0).astype(np.float32)-cv2.GaussianBlur(key,(3,3),0).astype(np.float32)).max(2)
    st_=((dd>p.get('wlo',28))&(m>0)).astype(np.uint8)
    st_=cv2.morphologyEx(st_,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    grp=cv2.dilate(st_,np.ones((11,11),np.uint8))
    n4,lab4,sta4,_=cv2.connectedComponentsWithStats(grp);wb=np.zeros_like(st_)
    for i in range(1,n4):
        x_,y_,w_,h_,ar_=sta4[i]
        comp=((lab4==i)&(st_>0)).astype(np.uint8)
        if comp.sum()<25: continue
        kind='l' if (w_>=2.5*h_ or (comp.sum()/(w_*h_)<0.3 and h_<60)) else 'c'
        if p.get('dbg2'): print('grp',x_,y_,w_,h_,int(comp.sum()),kind)
        if p.get('only') and p['only']!=kind: continue
        if kind=='c':   # compact item (decal, framed jersey): solid convex shape, rim trimmed
            cs,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
            hb=np.zeros_like(st_);cv2.fillPoly(hb,[cv2.convexHull(np.vstack(cs))],1)
            wb|=cv2.erode(hb,np.ones((3,3),np.uint8),iterations=p.get('erode',2))
        else:           # long row (pennants): keep the flags themselves
            wb|=cv2.dilate(comp,np.ones((3,3),np.uint8))
    wb=wb*(m>0)*(1-Pk)
    cv2.imwrite(p['img'].replace('.png','_alpha.png'),wb*255)
    mf=cv2.GaussianBlur(wb.astype(np.float32),(3,3),0)
    print('entry',s,e,k,p['img'],p.get('only'),int(wb.sum()))
    if wb.sum()==0: continue
    ys,xs=np.nonzero(wb);bb=np.float32([[xs.min(),ys.min()],[xs.max(),ys.min()],[xs.max(),ys.max()],[xs.min(),ys.max()]]).reshape(-1,1,2)
    rng=list(range(s,e));PM={f:pmask(F[f],4) for f in rng};PK=pmask(F[k],4)
    cn=lambda H:cv2.perspectiveTransform(bb,H).reshape(-1,2)
    Hs={}
    D={f:homog(F[k],F[f],PK,PM[f]) for f in rng if f!=k}
    rs_=np.random.RandomState(0);idx=rs_.choice(len(xs),min(300,len(xs)),replace=False)
    P0=np.float32(np.stack([xs[idx],ys[idx]],1)).reshape(-1,1,2)
    def dpts(f):
        if f==k: return P0.reshape(-1,2)
        Hd,nd=D[f]
        return None if Hd is None or nd<40 else cv2.perspectiveTransform(P0,Hd).reshape(-1,2)
    DP={f:dpts(f) for f in rng}
    ok_=[f for f in rng if DP[f] is not None] or rng
    st=k if s<=k<e else max(ok_,key=lambda f:D[f][1])
    CH={st:DP[st] if DP[st] is not None else cv2.perspectiveTransform(P0,D[st][0] if D[st][0] is not None else np.eye(3)).reshape(-1,2)}
    order=[(f,f-1) for f in range(st+1,e)]+[(f,f+1) for f in range(st-1,s-1,-1)]
    STILL={st:True}
    for f,g in order:
        Hf,nf=homog(F[g],F[f],PM[g],PM[f])
        if Hf is None or nf<20: CH[f]=CH[g];STILL[f]=True;continue
        q=cv2.perspectiveTransform(CH[g].reshape(-1,1,2).astype(np.float32),Hf).reshape(-1,2)
        still=np.abs(q-CH[g]).mean()<p.get("still",1.5);STILL[f]=still
        CH[f]=CH[g] if still else q   # still camera: hold exactly
    A=np.array([CH[f] for f in rng])
    R=np.array([(DP[f]-CH[f]) if DP[f] is not None else np.full_like(CH[f],np.nan) for f in rng])
    W=p.get('win',15);Rs=np.zeros_like(A)
    for i in range(len(rng)):
        lo,hi=max(0,i-W//2),min(len(rng),i+W//2+1);blk=R[lo:hi]
        Rs[i]=np.nanmedian(blk,axis=0) if not np.all(np.isnan(blk)) else 0
    Rs=np.nan_to_num(Rs)
    # residual changes slowly: limit to 0.5 px per frame
    for i in range(1,len(rng)): Rs[i]=Rs[i-1]+np.clip(Rs[i]-Rs[i-1],-0.5,0.5)
    for i in range(len(rng)-2,-1,-1):
        if rng[i]<st: Rs[i]=Rs[i+1]+np.clip(Rs[i]-Rs[i+1],-0.5,0.5)
    # still runs: one constant correction (median over the run), so nothing slides on a locked camera
    i=0;n_=len(rng)
    while i<n_:
        j=i
        while j+1<n_ and STILL.get(rng[j+1],False) and STILL.get(rng[j],False): j+=1
        if j>i:
            blk=R[i:j+1]
            Rs[i:j+1]=np.nan_to_num(np.nanmedian(blk,axis=0)) if not np.all(np.isnan(blk)) else Rs[i]
        i=j+1
    S2=A+Rs
    hs=p.get('hold_start',0)
    if hs: S2[:hs]=S2[hs]
    for i,f in enumerate(rng):
        H,_=cv2.findHomography(P0.reshape(-1,2),S2[i].astype(np.float32),0)
        Ew=cv2.warpPerspective(E,H,(W0,H0),borderMode=cv2.BORDER_REPLICATE)
        Kw=cv2.warpPerspective(key,H,(W0,H0),borderMode=cv2.BORDER_REPLICATE)
        Mw=cv2.warpPerspective(mf,H,(W0,H0))
        vis=(np.abs(cv2.GaussianBlur(Kw,(7,7),0).astype(np.float32)-cv2.GaussianBlur(F[f],(7,7),0).astype(np.float32)).max(2)<40).astype(np.float32)
        gw=cv2.cvtColor(Kw,cv2.COLOR_BGR2GRAY).astype(np.float32);gf=cv2.cvtColor(F[f],cv2.COLOR_BGR2GRAY).astype(np.float32)
        lw=(((gw-cv2.GaussianBlur(gw,(0,0),8))>16)&(gw>110))|(((gf-cv2.GaussianBlur(gf,(0,0),8))>16)&(gf>110))
        lw=cv2.dilate(lw.astype(np.uint8),np.ones((3,3),np.uint8),iterations=4).astype(np.float32)
        vis=np.maximum(vis,lw)   # twinkling string lights are not occluders
        vis=cv2.morphologyEx(vis,cv2.MORPH_OPEN,kk)*(1-pmask(F[f],2))
        a=cv2.GaussianBlur(Mw*vis,(5,5),0)[...,None]*p.get('gain',1.0)
        base=(Ew.astype(np.float32)*p.get('dim',1.0))+(F[f].astype(np.float32)-Kw.astype(np.float32))*0.5
        O[f]=(O[f]*(1-a)+base.clip(0,255)*a).astype(np.uint8)
    log.append((s,e,k,float(m.mean())))
pp=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W0}x{H0}','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for f in O:pp.stdin.write(f.tobytes())
pp.stdin.close();pp.wait();print(log)
