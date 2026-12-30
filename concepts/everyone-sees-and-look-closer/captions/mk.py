# 1080x1920 captions, IG/FB safe zone (text from y 300, 60 px sides). A = Metropolis, B = Source Sans 3
from PIL import Image,ImageDraw,ImageFont
def cap(out,F,lines,top,size,gap,sw=5):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,size);e=round(size*1.02);y=top+round(size*.72)
    for t,em in lines:
        w=f.getlength(t)+len(em)*(e+5)+(6 if em else 0);x=(1080-w)/2;assert x>=60,(out,x)
        d.text((x,y),t,font=f,fill='white',anchor='ls',stroke_width=sw,stroke_fill='black');x+=f.getlength(t)+8
        for q in em:
            im.alpha_composite(Image.open(q+'.png').convert('RGBA').resize((e,e),Image.LANCZOS),(int(x),int(y-e*.82)));x+=e+5
        y+=gap
    im.save(out);print(out,im.getbbox())
A='metropolis.ttf';B='source-sans-3-600.ttf'
cap('a1.png',A,[('What everyone sees ',['1f972','2764-fe0f'])],312,60,0)
cap('a2.png',A,[('What no one sees ',['1f972','2764-fe0f'])],312,60,0)
cap('a3.png',A,[('Be honest guys,',[]),('should I quit? ',['1f64f'])],310,60,72)
cap('a4.png',A,[('Comment “LAMP”',[]),('if you want one ',['1f64f'])],310,60,72)
cap('b1.png',B,[('everyone walks right',[]),('past the table...',['1f494'])],306,80,80)
cap('b2.png',B,[('But look a little closer...',['1f615'])],306,80,0)
cap('b3.png',B,[("There's a whole story",[]),('inside',['2728'])],306,80,80)
cap('b4.png',B,[('Be honest... would you',[]),('have stopped? ',['2764-fe0f'])],306,80,80)
cap('b5.png',B,[('Comment “Lamp”',[]),('if you want one ',['1f64f'])],306,80,80)
