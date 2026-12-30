# Captions v2: condensed bold white with black outline, tight tracking, to match the blueprint (Barlow Semi Condensed SemiBold)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FONT="fonts/BarlowSemiCondensed-SemiBold.ttf"; W,H=1080,1920; TR=-1.5
def emo(n,s): return Image.open(n+".png").convert("RGBA").resize((s,s),Image.LANCZOS)
def tw(F,t): return sum(F.getlength(c)+TR for c in t)
def fit(txt,target):
    s=60
    for _ in range(3): s=60*target/tw(ImageFont.truetype(FONT,60),txt) if _==0 else s
    return int(round(s))
def render(lines,ycenters,out,size,stroke):
    global TR
    F=ImageFont.truetype(FONT,size); es=int(size*1.05)
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for parts,yc in zip(lines,ycenters):
        w=sum(tw(F,p) if isinstance(p,str) else es+4 for p in parts); x=(W-w)/2
        for p in parts:
            if isinstance(p,str):
                for c in p:
                    d.text((x,yc),c,font=F,fill=(255,255,255,255),anchor="lm",stroke_width=stroke,stroke_fill=(0,0,0,255)); x+=F.getlength(c)+TR
            else:
                e=emo(p[1],es); lay.alpha_composite(e,(int(x),int(yc-es/2))); x+=es+4
    lay=lay.resize((int(W*.88),H),Image.LANCZOS); o=Image.new("RGBA",(W,H),(0,0,0,0)); o.paste(lay,((W-lay.width)//2,0)); o.save(out)
T=[["POV: Your mom said nobody"],["at church wants your lamps ",("e","1f494")]]
render(T,[312,400],"h.png",80,4); render(T,[950,1038],"m.png",80,4)
for n in("h.png","m.png","c2.png"): print(n,Image.open(n).getbbox())
