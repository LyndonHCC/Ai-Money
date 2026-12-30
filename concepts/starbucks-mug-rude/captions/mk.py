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
# video 1 (reel "Making ... mugs is NOT art"): speaking head first
cap('v1_c1.png',[('“Nobody will ever buy your',[]),('stupid Christian mugs, please',[]),('stop making them..”',['1f979','1f494'])],262,56,68)
cap('v1_c2.png',[('Would you want some?',[]),('Handmade by me',['1f979','1f64f-1f3fe'])],300,64,76)
cap('v3_c1.png',[('What everyone sees ',['1f979','1f494'])],300,68,0)
cap('v3_c2.png',[('What no one sees ',['1f979','2764-fe0f'])],300,68,0)
cap('v3_c3.png',[('Be honest, would you',[]),('buy one? ',['1f979','1f64f-1f3fe'])],300,64,76)
