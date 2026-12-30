import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
exec(open('mkcap.py').read().split('m=(d>14)')[0])
m=(d>7).astype(np.uint8)
# keep pixels connected to strong text
n,l,s,_=cv2.connectedComponentsWithStats(m,connectivity=8);st=np.array([ (d[l==i]>60).sum() if s[i][4]>25 else 0 for i in range(n)]);st[0]=0
m=(st[l]>40).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3)))
inv=1-m;n,l,s,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
for i in range(1,n):
    if s[i][4]<45:m[l==i]=1
core=cv2.erode(m,np.ones((3,3)))
edge=(m>0)&(core==0)
a=np.where(core>0,1.0,np.where(edge,np.clip(((b-c).max(2))/np.maximum(b.max(2),1),0,1),0))
# soften emoji edge
em=np.zeros_like(a);em[205:,470:]=1
a=np.where(em>0,np.minimum(a,cv2.GaussianBlur((cv2.erode(m,np.ones((3,3)))).astype(np.float32),(0,0),0.9)),a)
rgb=np.where((core[...,None]>0)|(em[...,None]>0),c,0)
im=np.dstack([rgb[...,::-1],a*255]).clip(0,255).astype(np.uint8)
def make(day,out,font='cap/barlow-condensed-400.ttf',w=1.0):
    q=im.copy();SX0,SX1=257,300;q[20:112,SX0:SX1]=0
    S=4;h=(289-205-9)  # glyph height w/o outline ~
    F=ImageFont.truetype(font,10*S*10);bb=F.getbbox('3');sz=int(400*(61*S)/(bb[3]-bb[1]));F=ImageFont.truetype(font,sz)
    g=Image.new('RGBA',(100*S,110*S));dr=ImageDraw.Draw(g);t=str(day);bb=dr.textbbox((0,0),t,font=F)
    dr.text((50*S-(bb[0]+bb[2])/2,(31*S)-bb[1]),t,font=F,fill=(255,255,255,255),stroke_width=5*S,stroke_fill=(0,0,0,255));
    dr.text((50*S-(bb[0]+bb[2])/2,(31*S)-bb[1]),t,font=F,fill=(255,255,255,255),stroke_width=int(w*S),stroke_fill=(255,255,255,255))
    g=g.resize((100,110),Image.LANCZOS)
    L=Image.fromarray(q,'RGBA');cx=278;L.alpha_composite(g,(cx-50,0))
    full=Image.new('RGBA',(1080,1920));full.paste(L,(0,180));full.save(out);return full
if __name__=='__main__':
    print('3 rows',np.where((c[20:112,262:294].min(2)>200).any(1))[0][[0,-1]]+20)
    bg=Image.fromarray(cv2.cvtColor(cv2.imread('f_start.jpg'),4)).convert('RGBA')
    T=Image.new('RGB',(1320,1400));R=Image.fromarray(cv2.cvtColor(cv2.imread('q1.png'),4)).crop((100,190,980,480));T.paste(R.resize((1320,435)),(0,0))
    for k,dn in enumerate((3,1)):
        x=bg.copy();x.alpha_composite(make(dn,f'cap_d{dn}.png'));T.paste(x.convert('RGB').crop((100,190,980,480)).resize((1320,435)),(0,455*(k+1)))
    T.save('ct.png')
    for dn in (2,4):make(dn,f'cap_d{dn}.png')
