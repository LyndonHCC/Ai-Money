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
# captions of the @joesephslamps reel, same words and emojis (user, Dec 29), our font
cap('c1.png',[('2% Vs...',[])],312,76,0)
cap('c2.png',[('98.9% ',['1f924'])],312,76,0)
cap('c3.png',[('Comment "FAITH" ',['271d-fe0f'])],312,72,0)
