import cv2,numpy as np,subprocess
def rd(f):
  c=cv2.VideoCapture(f);F=[]
  while 1:
    ok,x=c.read()
    if not ok:return F
    F.append(x)
f32=lambda x:x.astype(np.float32)
def lab(x): return cv2.cvtColor(f32(x)/255,cv2.COLOR_BGR2LAB)
def matcher(src,dst):
  a=np.concatenate([lab(cv2.resize(x,(180,320))).reshape(-1,3) for x in src]);b=np.concatenate([lab(cv2.resize(x,(180,320))).reshape(-1,3) for x in dst])
  ma,sa,mb,sb=a.mean(0),a.std(0),b.mean(0),b.std(0); print('match',ma-mb,sb/sa)
  def f(x):
    l=(lab(x)-ma)*(sb/sa)+mb; return np.clip(cv2.cvtColor(l.astype(np.float32),cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
  return f
def mix(a,b,t): return cv2.addWeighted(a,1-t,b,t,0)

R=lambda f:[cv2.resize(x,(720,1280),interpolation=cv2.INTER_LANCZOS4) if x.shape[:2]!=(1280,720) else x for x in rd(f)]
g1,b,bs,g9,g10=[R(f) for f in ('g/1.mp4','blk.mp4','g/blkS.mp4','g/9.mp4','g/10.mp4')]
k,h,o,l,bl,w1,n,ea,eb=[R(f'w/{x}.mp4') if x!='w1' else R('dr/w1.mp4') for x in ('k1','h2','o1','l1','b1','w1','n2','ea2','eb2')]
print([len(x) for x in (k,h,o,l,bl,w1,n,ea,eb)])
mb=matcher([bs[i] for i in (10,80,130)],[b[i] for i in (10,80,130)])
sy=lambda f:(lambda i: mb(bs[i]) if i<151 else b[151] if i==151 else mb(bs[i-1]))(f-190)
def M(W,D): return matcher([W[i] for i in (2,len(W)//2)],D)
mk=M(k[:8],[g1[0],g1[4]]);mh=M(h,[g1[100],g1[150]])
mo=M(o,[b[5],b[40]]);ml=M(l,[b[115],b[140]]);mbl=M(bl,[b[200],b[250]])
mw=matcher([w1[5],w1[90]],[b[5],b[60],b[100]]);mn=M(n,[g9[5],g9[135]]);me=M(ea,[g10[5],g10[110]])
out=[mk(k[f]) for f in range(88)]+[mh(h[f]) for f in range(92)]+[mo(o[f]) for f in range(58)]
out+=[sy(f) for f in range(238,301)]+[ml(l[f]) for f in range(41)]+[sy(f) for f in range(342,384)]
out+=[mbl(bl[f]) for f in range(70)]+[mw(w1[f]) for f in range(101)]
out+=[mn(n[min(f,len(n)-1)]) for f in range(270)]+[me(x) for x in ea[:120]]+[me(x) for x in eb[1:85]]
print(len(out))
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -vf eq=saturation=0.93,scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709 -c:v libx264 -crf 11 -pix_fmt yuv420p asm2.mp4'.split(),stdin=subprocess.PIPE)
for x in out: p.stdin.write(x.tobytes())
p.stdin.close();p.wait()
d=[0]+[float(cv2.absdiff(cv2.resize(out[i],(180,320)),cv2.resize(out[i-1],(180,320))).mean()) for i in range(1,len(out))]
k=np.argsort(d)[::-1][:16]; print(sorted((int(i),round(d[i],1)) for i in k),np.median(d)); print('dups',[i for i in range(1,len(d)) if d[i]<.15])
