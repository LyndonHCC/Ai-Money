# Captions for the egg-thrown blueprint (Barlow Semi Condensed SemiBold, white + black outline), fitted to measured reference widths
from PIL import Image,ImageDraw,ImageFont
FONT="fonts/BarlowSemiCondensed-SemiBold.ttf"; W,H=1080,1920; TR=-1.5
def emo(n,s): return Image.open(n+".png").convert("RGBA").resize((s,s),Image.LANCZOS)
def tw(F,t): return sum(F.getlength(c)+TR for c in t)
def fit(txt,target):
    return int(round(60*target/tw(ImageFont.truetype(FONT,60),txt)))
def render(lines,out,size,stroke):
    # lines = [(parts, yc, x_left)]
    F=ImageFont.truetype(FONT,size); es=int(size*1.2)
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for parts,yc,x in lines:
        for p in parts:
            if isinstance(p,str):
                for c in p:
                    d.text((x,yc),c,font=F,fill=(255,255,255,255),anchor="lm",stroke_width=stroke,stroke_fill=(0,0,0,255)); x+=F.getlength(c)+TR
            else:
                e=emo(p[1],es); lay.alpha_composite(e,(int(x),int(yc-es/2))); x+=es+4
    lay.save(out)
S1=fit("This happened to me",607); S2=fit("I should just give up",633); S3=fit("Can you please be",584); S4=fit("Is this something you",633)
print(S1,S2,S3,S4)
render([(["This happened to me"],242,288),(["yesterday....",("e","1f614"),("e","1f494")],345,318)],"c1.png",S1,4)
render([(["I should just give up ",("e","1f97a")],437,182)],"c2.png",S2,4)
render([(["Can you please be"],640,278),(["honest ? ",("e","1f64f-1f3fe"),("e","1f97a")],750,322)],"c3.png",S3,4)
render([(["Is this something you"],270,225),(["would buy ? ",("e","2764-fe0f-200d-1fa79"),("e","1f979")],380,268)],"c4.png",S4,4)
