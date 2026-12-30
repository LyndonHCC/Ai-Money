from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('wix-madefor-display.ttf',105)
for n,t in(('c1','The mess vs...'),('c2','The masterpiece')):
    i=Image.new('RGBA',(1080,1920),(0,0,0,0));ImageDraw.Draw(i).text((540,360),t,font=F,fill='white',stroke_width=6,stroke_fill='black',anchor='mm');i.save(n+'.png');print(i.getbbox())
