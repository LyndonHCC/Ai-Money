# lift the user's own caption off the posted Day 3 clip (known clean background), swap only the digit
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
def fr(p,ids):
    c=cv2.VideoCapture(p);o=[];i=0
    while i<=max(ids):
        k,f=c.read()
        if i in ids:o.append(f[180:490].astype(np.float32))
        i+=1
    return o
idx=[2,10,20,30,60,70,80,90,96]
C=np.stack(fr('ref.mov',idx));B=np.stack(fr('garage.mp4',[i+44 for i in idx]))
# least squares per pixel: C = P + (1-a) B  -> with B varying little, solve alpha by assuming dark outline at edges
d=np.abs(C-B).mean(0).max(2)
c=C.mean(0);b=B.mean(0)
m=(d>14).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(m);
for i in range(1,n):
    if s[i][4]<40:m[l==i]=0
core=cv2.erode(m,np.ones((3,3)))
a=np.where(core>0,1.0,np.clip(((b-c).max(2)+0)/np.maximum(b.max(2),1),0,1)*(m>0))
rgb=np.where(core[...,None]>0,c,0)
im=np.dstack([rgb[...,::-1],a*255]).clip(0,255).astype(np.uint8)
np.save('cap.npy',im);full=Image.new('RGBA',(1080,1920));full.paste(Image.fromarray(im,'RGBA'),(0,180));full.save('cap3.png')
col=(a[25:110]>0.3).any(0);x=np.where(col)[0];g=np.split(x,np.where(np.diff(x)>1)[0]+1);print([(q[0],q[-1]) for q in g][:8])
bg=Image.fromarray(cv2.cvtColor(cv2.imread('f_start.jpg'),4)).convert('RGBA');bg.alpha_composite(full);bg.crop((100,180,980,490)).save('cap3_t.png')
