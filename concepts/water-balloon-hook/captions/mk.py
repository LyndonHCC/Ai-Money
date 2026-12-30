from PIL import Image,ImageDraw,ImageFont
def cap(o,L,s=68,top=350,gap=84):
    F=ImageFont.truetype('wix-madefor-display.ttf',s);i=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(i);e=round(s*1.05)
    for k,(t,em) in enumerate(L):
        w=F.getlength(t)+(8+len(em)*(e+4) if em else 0);x=(1080-w)/2;y=top+k*gap
        d.text((x,y),t,font=F,fill='white',stroke_width=5,stroke_fill='black',anchor='lm');x+=F.getlength(t)+8
        for q in em:
            i.alpha_composite(Image.open(q+'.png').convert('RGBA').resize((e,e),Image.LANCZOS),(int(x),int(y-e/2)));x+=e+4
    i.save(o);print(o,i.getbbox())
cap('c1.png',[('Look what happened',[]),('yesterday...',['1f97a','1f494'])],62,300,74)
cap('c2.png',[("I've been making them",[]),('for over 3 years...',['1f622'])])
cap('c3.png',[('But all I get',[]),('is hate...',['1f494'])],84,355,98)
cap('c4.png',[('Please be honest,',[]),('are they that awful?',['2764-fe0f-200d-1fa79'])])
