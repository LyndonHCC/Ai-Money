import re,sys,numpy as np,soundfile as sf
z,inp,out=sys.argv[1:4]
P=[(float(a),float(b),t.strip()) for a,b,t in re.findall(r'^\s*([\d.]+)-\s*([\d.]+) [\d.]+ w/s \| (.*?)(?:  \[pause.*)?$',open(z).read(),re.M)]
T=[('happens.',.72),('know this',.30),('bankrupt.',.52),('fresh oranges,',.22),('cinnamon,',.20),('half a lemon,',.18),('glass of water,',.18),('smooth.',.70),('breakfast.',.62),('about you',.0),('told you about.',.40),('immune system,',.18),('your gut,',.22),('collagen.',.50),('recipes like this,',.40),('recipe book',.34),('recipe book,',.34),('a follow',.31),('your oranges,',.25),('your oranges and',.25)]
y,s=sf.read(inp);y=y if y.ndim==1 else y.mean(1);o=y[int((P[0][0]-.05)*s):int((P[0][0]))*1 and int(P[0][0]*s)]
X=int(.012*s)
def join(a,b):
    r=np.linspace(0,1,X);return np.concatenate([a[:-X],a[-X:]*(1-r)+b[:X]*r,b[X:]])
for i,(a,b,t) in enumerate(P):
    seg=y[int(a*s):int(b*s)];o=np.concatenate([o,seg])
    if i==len(P)-1: o=np.concatenate([o,y[int(b*s):int(b*s)+int(.25*s)]]);break
    gap=P[i+1][0]-b;tg=next((v for k,v in T if t.endswith(k)),min(gap,.14));tg=min(tg,gap) if tg else gap
    if gap-tg<.03: o=np.concatenate([o,y[int(b*s):int((b+gap)*s)]]);continue
    tail=min(.10,tg*.45);A=y[int(b*s):int((b+tail)*s)+X];B=y[int((P[i+1][0]-(tg-tail))*s)-0:int(P[i+1][0]*s)]
    o=np.concatenate([o,join(A,B)])
sf.write(out,o,s);print(out,round(len(o)/s,1))
