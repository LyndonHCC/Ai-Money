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
    F=ImageFont.truetype(FONT,size); es=int(size*1.2)
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for parts,yc in zip(lines,ycenters):
        w=sum(tw(F,p) if isinstance(p,str) else es+4 for p in parts); x=(W-w)/2
        for p in parts:
            if isinstance(p,str):
                for c in p:
                    d.text((x,yc),c,font=F,fill=(255,255,255,255),anchor="lm",stroke_width=stroke,stroke_fill=(0,0,0,255)); x+=F.getlength(c)+TR
            else:
                e=emo(p[1],es); lay.alpha_composite(e,(int(x),int(yc-es/2))); x+=es+4
    lay.save(out)
S1=fit("“Making STUPID Christian",640); S2=fit("Would you buy one of these ?",705); S3=fit("They’re handcrafted",552)
print(S1,S2,S3)
render([["“Making STUPID Christian  ",("e","271d-fe0f")],["lamps is a waste of time  ",("e","1f92e"),("e","1f644"),"”"]],[936,1025],"c1.png",S1,4)
render([["Would you buy one of these ?",("e","1f97a")]],[352],"c2.png",S2,3)
render([["They’re handcrafted"],["by me !",("e","1f64f-1f3fe"),("e","1f468-1f3fe-200d-1f52c")]],[336,434],"c3.png",S3,3)
