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
# captions of our egg video (jacob_v2), same words and emojis, our font and place
cap('c1.png',[('This happened to me',[]),('yesterday....',['1f614','1f494'])],258,62,70)
cap('c2.png',[('I should just give up',['1f97a'])],312,64,0)
cap('c3.png',[('Can you please',[]),('be honest ?',['1f64f-1f3fe','1f97a'])],310,64,76)
cap('c4.png',[('Is this something',[]),('you would buy ?',['2764-fe0f-200d-1fa79','1f979'])],310,64,76)
