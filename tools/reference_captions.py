"""Captions in the look of the reference reels (TikTok Sans, white, thin black edge, emojis).
Put next to it, in F: ttv.ttf (npm @fontsource-variable/tiktok-sans, file tiktok-sans-latin-standard-normal.woff2
saved as ttf with fontTools) and em/ (npm emoji-datasource-apple, img/apple/64). Writes 1080x1920 clear PNGs.
"""
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
F='../f/'
tags=[a.axisTag for a in TTFont(F+'ttv.ttf')['fvar'].axes]
f=ImageFont.truetype(F+'ttv.ttf',61.5);f.set_variation_by_axes([{'opsz':28,'wdth':100,'wght':600,'slnt':0}[x] for x in tags])
E={'C':'1f920','S':'1f922','K':'1f451','H':'2764-fe0f','*':'2728'}
def cap(lines,o,cx,y0=368):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,(t,em) in enumerate(lines):
        y=y0+i*75;w=f.getlength(t);g=16 if t and em else 0
        x=cx-(w+g+len(em)*70)/2
        d.text((x,y),t,font=f,fill=(255,255,255,255),anchor='lm',stroke_width=3,stroke_fill=(0,0,0,255));x+=w+g
        for e in em:
            p=Image.open(f'{F}em/package/img/apple/64/{E[e]}.png').convert('RGBA');im.alpha_composite(p,(int(x),y-32));x+=70
    im.save(o);print(o,im.getbbox())
cap([('The concept..',''),('','CS')],'C1.png',845)
cap([('Vs..','')],'C2.png',540)
cap([('The product',''),('','KH')],'C3.png',845)
cap([('Comment',''),('“rodeo” for',''),('the link','HC')],'C4.png',862,303)
