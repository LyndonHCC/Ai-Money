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
# mopping: caption sits between chin and chest so the hat and shirt emblems stay clear
cap('m1.png',[('“Nobody wants to buy a stupid',[]),('Christian lamp from a kid like you”',['1f616','1f494'])],934,47,56)
cap('m1b.png',[('“Nobody wants to buy a stupid',[]),('Christian lamp from a kid like you”',['1f616','1f494'])],310,54,66)
cap('m2.png',[('Christian brothers and sisters',[]),('would you buy a lamp?',['1f64f'])],310,64,76)
cap('g1.png',[('Christians please stay to see',[]),('my Jesus lamps…',['271d-fe0f'])],310,66,76)
cap('g2.png',[('Most people scroll',[]),('right past them…',['1f494'])],310,66,76)
cap('g3.png',[('Please be honest…',[])],312,66,0)
cap('g4.png',[('would you buy one?',['1f64f'])],312,66,0)
