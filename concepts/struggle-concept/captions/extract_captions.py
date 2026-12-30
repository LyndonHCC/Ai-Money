import cv2,numpy as np
from scipy import ndimage as nd
R="/home/user/Ai-Dropship-/concepts/struggle-concept/Struggle_concept_BLUEPRINT_ref.mp4"
c=cv2.VideoCapture(R);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
F=np.array(F)
for n,a,b,(y0,y1,x0,x1) in [("struggle",0,168,(790,930,260,930)),("savior",168,274,(240,380,216,880))]:
    C=F[a:b,y0:y1,x0:x1].astype(np.float32)
    med=np.median(C,0); rng=(C.max(0)-C.min(0)).max(2); 
    sd=C.std(0).max(2)
    # opaque core: static over time
    core=sd<7
    lab,k=nd.label(core); sz=nd.sum(core,lab,range(1,k+1)); core=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>60])
    core=cv2.morphologyEx(np.pad(core,8).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))[8:-8,8:-8]>0
    core&=sd<np.where(True,28,0)
    d,idx=nd.distance_transform_edt(~core,return_indices=True)
    near=d<3.5
    ref=nd.maximum_filter(np.where(~near,sd,0),15); ref=np.maximum(cv2.GaussianBlur(ref,(0,0),4),12)
    al=np.where(core,1,np.where(near,np.clip(1-sd/ref,0,1),0))
    col=np.where(core[...,None],med,med[idx[0],idx[1]])
    im=np.zeros((1920,1080,4),np.uint8); im[y0:y1,x0:x1,:3]=np.clip(col,0,255); im[y0:y1,x0:x1,3]=(al*255).astype(np.uint8)
    cv2.imwrite(f"captions/{n}.png",im)
    out=[]
    for bg in [(60,160,60),(230,230,230)]:
        B=np.full(col.shape,bg,np.float32); out.append(B*(1-al[...,None])+col*al[...,None])
    out.append(C[len(C)//2]); cv2.imwrite(f"captions/{n}_test.png",np.vstack(out))
