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
def v1():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,64);e=62
    def em(q,x,y):
        g=Image.open(q+'.png').convert('RGBA').resize((e,e),Image.LANCZOS);im.alpha_composite(g,(int(x),int(y-e*.82)))
    a=': “Making Christian';w=e+4+f.getlength(a);x=(1080-w)/2;y=600;em('1f5e3-fe0f',x,y);T=lambda t,x,y:d.text((x,y),t,font=f,fill='white',anchor='ls',stroke_width=5,stroke_fill='black');T(a,x+e+4,y)
    b='mugs is NOT art ';w=f.getlength(b)+e+f.getlength('”');x=(1080-w)/2;y+=76;T(b,x,y);x+=f.getlength(b);em('1f92e',x,y);T('”',x+e+2,y);im.save('v1_c1.png')
v1()
cap('v1_c2.png',[('My mugs:',[])],430,72,0)
# video 2 (living room floor)
cap('v2_c2.png',[('Would you want some?',[]),('Handmade by me',['1f979','1f64f-1f3fe'])],300,64,76)
def v2():
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,60);e=58;y=930
    T=lambda t,x,y:d.text((x,y),t,font=f,fill='white',anchor='ls',stroke_width=5,stroke_fill='black')
    a='“Making STUPID Christian mugs';T(a,(1080-f.getlength(a))/2,y);b='is a waste of time ';w=f.getlength(b)+2*(e+4)+f.getlength('”');x=(1080-w)/2;y+=72;T(b,x,y);x+=f.getlength(b)
    for q in('1f92e','1f602'):
        g=Image.open(q+'.png').convert('RGBA').resize((e,e),Image.LANCZOS);im.alpha_composite(g,(int(x),int(y-e*.82)));x+=e+4
    T('”',x,y);im.save('v2_c1.png');print(im.getbbox())
v2()
