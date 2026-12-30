from PIL import Image,ImageDraw,ImageFont
def fnt(s,w=700):
    f=ImageFont.truetype('wix-madefor-display.ttf',s)
    try:f.set_variation_by_axes([w])
    except Exception:pass
    return f
E=lambda q,e:Image.open(q+'.png').convert('RGBA').resize((e,e),Image.LANCZOS)
def cap(o,L,s,top,gap):
    F=ImageFont.truetype('wix-madefor-display.ttf',s);i=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(i);e=round(s*1.05)
    for k,(t,em) in enumerate(L):
        w=F.getlength(t)+(8+len(em)*(e+4) if em else 0);x=(1080-w)/2;y=top+k*gap
        d.text((x,y),t,font=F,fill='white',stroke_width=5,stroke_fill='black',anchor='lm');x+=F.getlength(t)+8
        for q in em:i.alpha_composite(E(q,e),(int(x),int(y-e/2)));x+=e+4
    return i
def card(i,x,y,w=500):
    lines=["Nobody wants to buy","stupid Christian lamps","from a BLACK boy","like you !@"]
    s=36;g=46;h=96+len(lines)*g+16;d=ImageDraw.Draw(i)
    d.polygon([(x+4,y+h-60),(x+4,y+h+34),(x+70,y+h-4)],fill='white');d.rounded_rectangle((x,y,x+w,y+h),18,fill='white')
    d.ellipse((x+24,y+24,x+88,y+88),fill='#c9ced6');d.ellipse((x+44,y+36,x+68,y+60),fill='white');d.pieslice((x+34,y+62,x+78,y+106),180,360,fill='white')
    d.text((x+104,y+56),"Reply to a comment",font=ImageFont.truetype('wix-madefor-display.ttf',26),fill='#7c7f86',anchor='lm')
    F=ImageFont.truetype('wix-madefor-display.ttf',s)
    for k,t in enumerate(lines):
        X=x+104 if False else x+30;Y=y+122+k*g
        for c in __import__('re').split('([@#])',t):
            if c in('@','#'):i.alpha_composite(E('1f923' if c=='@' else '1f921',38),(int(X),int(Y-19)));X+=40
            else:d.text((X,Y),c,font=F,fill='#111',stroke_width=1,stroke_fill='#111',anchor='lm');X+=F.getlength(c)
P=[("POV: You're a Christian",[]),('owned business..',['1f614','1f494'])]
a=cap('',P,64,300,76);card(a,70,1000);a.save('../marcus/scripts/c1.png')
cap('',[('These lamps are',[]),('handcrafted by me',['1f64f-1f3fe'])],64,300,76).save('../marcus/scripts/c2.png')
cap('',[('Be honest.. would you',[]),('buy my lamps?',['1f97a','2764-fe0f-200d-1fa79','1f64f-1f3fe'])],64,300,76).save('../marcus/scripts/c3.png')
