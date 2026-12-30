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
# captions of the "Luke Makes Lamps" reel, our words (user, Dec 29), our font and place
cap('c1.png',[('This happened yesterday',['1f61e','1f494'])],312,60,0)
cap('c2.png',[('I’ve been making these for a year',[]),('and barely get any sales',['1f979'])],310,56,68)
cap('c3.png',[('Please be honest,',[]),('is it nice?',['1f979'])],310,66,76)
cap('c4.png',[('Comment “Lamp”',[]),('if you want one',['1f979','271d-fe0f'])],310,66,76)
