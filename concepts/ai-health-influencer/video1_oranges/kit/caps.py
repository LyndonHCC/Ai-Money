# word-by-word captions in the reference style: tight bold sans + light serif italic key words, words fade in
import json,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H=1080,1920; CY=1010; BW=660
L="""Put *cinnamon*|on your *oranges*
and just *watch*|what happens.
*Pharmacy* companies|don't want you
to know this because|they'll go *bankrupt.*
Grab two *fresh*|*oranges,*
add half a *teaspoon*|of Ceylon *cinnamon,*
*squeeze* in|half a *lemon,*
pour in a glass|of *water,*
and *blend* it all up|till it's *smooth.*
Make sure you drink|one *small* *glass*
every *morning*|with your *breakfast.*
This *juice* hits|your body
like the *reset*|*button*
nobody ever|told you about.
It supports your|*immune* *system,*
*feeds* your *gut,*
and helps your *skin*|make *collagen.*
If you want more|*recipes* like this,
comment *ORANGE*|for my *recipe* *book,*
and be sure to|drop a *follow,*
or else I can't|*send* *it* to you.""".split('\n')
w=json.load(open('words.json')); w[0][0]=.30; w[0][1]=.40
S=lambda z:ImageFont.truetype('fonts/ins.ttf',z); I=lambda z:ImageFont.truetype('fonts/is.ttf',int(z*1.42))
D=ImageDraw.Draw(Image.new('L',(9,9)))
def width(t,f,tr): return sum(D.textlength(c,font=f)+tr for c in t)
chunks=[];k=0
for l in L:
  rows=[r.split() for r in l.split('|')]
  for z in range(74,40,-1):
    tr=-z*.045; gap=z*.17
    ws=[sum(width(t.strip('*'),(I if '*' in t else S)(z),tr*(.45 if '*' in t else 1))+gap for t in r)-gap for r in rows]
    if max(ws)<=BW: break
  x0=(W-max(ws))/2; n=len(rows); it=[]
  for ri,r in enumerate(rows):
    x=x0; base=CY+(ri-(n-1)/2)*z*1.18+z*.35
    for t in r:
      ital='*' in t; s=t.strip('*'); f=(I if ital else S)(z); tt=tr*(.45 if ital else 1)
      it.append((s,f,tt,x,base,w[k][0],w[k][2])); x+=width(s,f,tt)+gap; k+=1
  chunks.append(it)
assert k==len(w),(k,len(w))
for c in chunks:
  for a in c: assert a[0].strip('.,').lower()==a[6].strip('.,').lower(),a
def layer(t):
  i=max([j for j,c in enumerate(chunks) if c[0][5]-.04<=t],default=None)
  m=Image.new('L',(W,H),0)
  if i is None: return m
  end=max(a for a in [w[sum(len(c) for c in chunks[:i+1])-1][1]])
  nxt=chunks[i+1][0][5]-.04 if i+1<len(chunks) else 99
  if t>end+.45 and nxt-end>.45: return m
  if any(end-.05<=q<=t+1e-3 for q in CUTS): return m
  for s,f,tt,x,b,st,_ in chunks[i]:
    a=min(1,max(0,(t-st+.04)/.12))
    if a<=0: continue
    d=Image.new('L',(W,H),0); dd=ImageDraw.Draw(d)
    for c in s: dd.text((x,b),c,font=f,fill=int(255*a),anchor='ls',stroke_width=0 if f.path.endswith('ins.ttf') else 1,stroke_fill=int(150*a)); x+=D.textlength(c,font=f)+tt
    m=ImageChops.lighter(m,d)
  return m
OFF=0
CUTS=[c/30 for c in (180,238,301,342,384,454,555,825)]
def apply(im,t):
  m=layer(t)
  if OFF: m=ImageChops.offset(m,0,OFF)
  if not m.getbbox(): return im
  sh=ImageChops.add(m.filter(ImageFilter.GaussianBlur(20)).point(lambda v:min(165,int(v*1.5))),m.filter(ImageFilter.GaussianBlur(5)).point(lambda v:min(120,int(v*.8))))
  im=Image.composite(Image.new('RGB',im.size,(28,18,10)),im,sh)
  return Image.composite(Image.new('RGB',im.size,'white'),im,m)
if __name__=='__main__':
  import os
  o=Image.new('RGB',(360*7,640))
  for i,(f,t) in enumerate([('M1',1.3),('M2',5.9),('N4',9.8),('N5',11.2),('N10',18.2),('N9',26.9),('N9',31.4)]):
    o.paste(apply(Image.open(f'ch/{f}.png').convert('RGB').resize((W,H)),t).resize((360,640),1),(i*360,0))
  o.save('capt.jpg',quality=92)
