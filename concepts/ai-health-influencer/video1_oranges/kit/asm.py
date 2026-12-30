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
g1,s1=rd('g/1.mp4'),rd('g/s1.mp4'); b,bs=rd('blk.mp4'),rd('g/blkS.mp4'); w=[cv2.resize(x,(720,1280),interpolation=cv2.INTER_LANCZOS4) for x in rd('dr/w1.mp4')]; g9,s9=rd('g/9.mp4'),rd('g/s9.mp4'); g10,s10=rd('g/10.mp4'),rd('g/s10.mp4')
print(len(g1),len(s1),len(b),len(bs),len(w),len(g9),len(s9),len(g10),len(s10))
mb=matcher([bs[i] for i in (10,80,130)],[b[i] for i in (10,80,130)])
m1=matcher([s1[60]],[g1[60]]);m9=matcher([s9[100]],[g9[103]]);m10=matcher([s10[100]],[g10[106]])
mw=matcher([w[5],w[90]],[b[5],b[60],b[100]])
def ramp(raw,syn,r,edge): # edge: frames until raw starts
  return syn if edge>=4 else mix(raw,syn,(edge+1)/5)
out=[]
for f in range(190):
  if f<180: out.append(ramp(g1[f],m1(s1[f]),0,179-f) if f>175 else m1(s1[f]))
  else: out.append(g1[f])
for i in range(264):
  out.append(mb(bs[i]) if i<151 else b[151] if i==151 else mb(bs[i-1]))
for i in range(101): out.append(mw(w[i]))
n9=len(s9)
for i in range(270):
  j=i-3
  if 0<=j<n9:
    e=min(j+1,n9-1-j); x=m9(s9[j]); out.append(mix(g9[i],x,(e+1)/5) if e<4 else x)
  else: out.append(g9[i])
n10=len(s10)
for f in range(825,1029):
  i=max(0,f-827); j=f-833
  if 0<=j<n10: x=m10(s10[j]); out.append(mix(g10[i],x,(j+1)/5) if j<4 else x)
  else: out.append(g10[i])
print(len(out))
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -vf eq=saturation=0.93,scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709 -c:v libx264 -crf 11 -pix_fmt yuv420p asm.mp4'.split(),stdin=subprocess.PIPE)
for x in out: p.stdin.write(x.tobytes())
p.stdin.close();p.wait()
d=[0]+[float(cv2.absdiff(cv2.resize(out[i],(180,320)),cv2.resize(out[i-1],(180,320))).mean()) for i in range(1,len(out))]
k=np.argsort(d)[::-1][:16]; print(sorted((int(i),round(d[i],1)) for i in k),np.median(d)); print('dups',[i for i in range(1,len(d)) if d[i]<.15])
