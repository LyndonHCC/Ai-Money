from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",55)
W,H=1080,1920
def emo(n,s):
    return Image.open(n+".png").convert("RGBA").resize((s,s),Image.LANCZOS)
def line(parts):
    # parts: str or ('e',name). return width & items
    items=[];w=0
    for p in parts:
        if isinstance(p,str):
            l=F.getlength(p);items.append((p,l));w+=l
        else:
            s=int(F.size*1.18);items.append((p,s+4));w+=s+6
    return items,w
def render(lines,ycenters,out):
    lay=Image.new("RGBA",(W,H),(0,0,0,0));sh=Image.new("RGBA",(W,H),(0,0,0,0))
    d=ImageDraw.Draw(lay);ds=ImageDraw.Draw(sh)
    for parts,yc in zip(lines,ycenters):
        items,w=line(parts);x=(W-w)/2
        for it,l in items:
            if isinstance(it,str):
                ds.text((x+0,yc+3),it,font=F,fill=(0,0,0,150),anchor="lm")
                d.text((x,yc),it,font=F,fill=(255,255,255,255),anchor="lm")
            else:
                e=emo(it[1],int(F.size*1.18));
                for L,off in ((sh,3),(lay,0)):
                    if L is sh:
                        a=e.split()[3].point(lambda v:int(v*0.35));blk=Image.new("RGBA",e.size,(0,0,0,255));blk.putalpha(a);L.alpha_composite(blk,(int(x+3),int(yc-e.height/2+4)))
                    else: L.alpha_composite(e,(int(x),int(yc-e.height/2)))
            x+=l
    sh=sh.filter(ImageFilter.GaussianBlur(4))
    sh.alpha_composite(lay);sh.save(out)
render([["“Making STUPID Christian ",("e","271d-fe0f")],["lamps is a waste of time ",("e","1f92e"),("e","1f644"),"”"]],[930,1030],"c1.png")
render([["Would you buy one of these ?",("e","1f97a")]],[411],"c2.png")
render([["They're handcrafted"],["by me !",("e","1f64f-1f3fe"),("e","1f9d1-200d-1f52c")]],[243,340],"c3.png")
