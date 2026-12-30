# 1080x1920 captions. Safe zone (user, Dec 26): text starts below the top 14 percent (270 px) that Instagram/Facebook Reels cover, sides 60 px free.
from PIL import Image,ImageDraw,ImageFont
F='fonts/metropolis.ttf'
def cap(out,lines,top,size,gap):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,size);e=round(size*.99);y=top+round(size*.72)
    for t,em in lines:
        w=f.getlength(t)+len(em)*(e+5);x=(1080-w)/2;print(out,size,round(x),round(w))
        d.text((x,y),t,font=f,fill='white',anchor='ls',stroke_width=5,stroke_fill='black');x+=f.getlength(t)+6
        for q in em:
            g=Image.open(q+'.png').convert('RGBA').resize((e,e),Image.LANCZOS);im.alpha_composite(g,(int(x),int(y-e*.82)));x+=e+5
        y+=gap
    im.save(out);print(im.getbbox())
cap('c1.png',[('What people think',[]),('I sell…',['1f605'])],310,66,76)
cap('c2.png',[('What I actually do…',['1fa9a'])],312,66,0)
cap('c3.png',[('What I actually sell…',['1f929'])],312,66,0)
