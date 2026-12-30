import json,subprocess,shutil,base64,io,statistics
from PIL import Image
S='/tmp/claude-0/s/489678521369/scratchpad/'
T=json.load(open(S+'top.json'));cuts=dict(l.split() for l in open(S+'cuts.txt'))
# hook type, setting, product, shots, ending, note
M=[
("Just watch","Kitchen","Oranges, cinnamon","Oranges in his palm, close-up of cinnamon, blender, the glass at the lens, talk to camera","\"Drop a follow or else I can't reach you\"","Unproven claims: detox, blood pressure, pharmacies"),
("In France we never","Chef's kitchen","Boiled whole lemon cake","Lemon in tongs, pot, blender, bowl, oven, cake cut open, talk to camera","\"Comment yes and follow me\"","Recipe is fine; the \"In France\" line is unproven"),
("Just watch","Kitchen","Vaseline, baking soda","Pours the powder into the open jar, mixes, puts it on his face, talks with the mask on","\"Drop a follow or else I can't reach you\"","Do not copy: baking soda on skin can irritate"),
("Never throw out","Kitchen sink","Chickpea water mousse","Two cans pour into the sink, whipping, cocoa, spoon at the lens, glass","E-book link, or \"comment yes\"","Recipe works; \"high in protein\" is doubtful"),
("Did you know","Chef's kitchen","Banana French toast with no bread","Toast lifted at the lens, mash, batter in pan, plate, talk to camera","Cookbook link","The history claim is unproven"),
("Swap","Family kitchen","Boxed mac and cheese for a cottage cheese version","Cheese pull, throws the box away, blender, pot, bowl at the lens","\"Follow me so you don't miss the next swap\"","No health promise beyond protein"),
("If you eat this","Kitchen","Four plates of food","One new plate pushed at the lens every 5 seconds","\"Comment yes and hit follow\"","Do not copy: \"strength doubles in 7 days\" is false"),
("Series","Family kitchen","Slow cooker beef and broccoli","Lifts the lid, steam, first-person hands, plate, bite","\"Save this one\" and follow","No health claim"),
("How old were you","Kitchen","Apple and oat muffins","Grates the apple under his face, bowl, tin, muffin at the lens","E-book link, or \"comment yes\"","Mostly fine"),
("Did you know","Kitchen","Cottage cheese chips","Spoons it on the tray, bakes, crunchy chip at the lens","E-book link, or \"comment yes\"","Mostly fine"),
("Stop / don't","Kitchen, then a deck by a lake","Broccoli in salt water","Broccoli pressed into a glass tank, bugs float up, tap, talk outdoors","\"Have you ever soaked your broccoli?\" Save and follow","The bug shots are AI pictures"),
("Stop / don't","Family kitchen","Wings simmered in pineapple juice","Holds up the can, pours it on the wings, spices, sticky wing at the lens","\"Follow me for more\"","No health claim"),
("In France we never","Chef's kitchen","Boiled whole orange cake","The same shots as the lemon cake, with oranges","Cookbook link","Same script again, 3 days later: 1.6M"),
("Nobody tells you","Kitchen","Coconut oil, baking soda, lemon on teeth","Giant model of dirty teeth turns white under water, mix, talk to camera","\"Drop a follow or else I can't reach you\"","Do not copy: lemon juice on teeth can harm enamel"),
("Did you know","Kitchen","Coconut milk mousse","Can opened inside a big glass bowl, solid cream drops out, whisk, glass","\"Comment yes\" and follow","The sleep claim is a stretch"),
("Swap","Kitchen sink","Bottled coffee creamer for homemade","Pours the bottle down the sink, jar, shake, coffee, mirror selfie","E-book link, or \"comment yes\"","\"Cheap oils your body doesn't need\" is opinion"),
("Swap","Kitchen","Costco pumpkin pie for a crustless one","Store pie at the lens, dish, oven, slice at the lens","E-book link, or \"comment yes\"","Names a real store: avoid"),
("Body sign","Pool deck, then kitchen","Sock marks, ginger water","Points at a leg with a stick, jeans, bin, pot, glass pipe model","\"Comment yes and follow me\"","Do not copy: a body sign used as a diagnosis"),
("Did you know","Kitchen, then sofa","Refried bean soup","Can of beans slides into the pot, whisk, spinach, bowl on the sofa","\"If you're from the US, comment yes\"","Weight loss promise: avoid"),
("Did you know","Kitchen","Banana, egg and blueberry cake","Eggs cracked on bananas, pour, oven, slice at the lens","\"Comment yes\" and follow","Mostly fine"),
]
FIX={'florids':'florets'}
rows=[]
for i,(r,m) in enumerate(zip(T,M),1):
    v=f'{S}v/{r[8]}.mp4';d=r[7];ims=[]
    for t in(.4,2.2,d*.3,d*.6,d*.88):
        p=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',v,'-frames:v','1','-vf','scale=216:384','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        ims.append(Image.frombytes('RGB',(216,384),p))
    s=Image.new('RGB',(5*216+16,384),'white')
    for j,x in enumerate(ims): s.paste(x,(j*220,0))
    s.save(f'research/strips/{i:02d}.jpg',quality=78)
    tr=open(f'{S}tr/{r[8]}.txt').read();open(f'research/transcripts/{i:02d}_{r[8]}.txt','w').write(tr)
    txt=' '.join(l.split(' ',1)[1] for l in tr.split('\n'))
    import re
    line=re.split(r'(?<=[.!?])\s',txt)
    o=line[0]+(' '+line[1] if len(line[0])<34 and len(line)>1 else '')
    rows.append(dict(n=i,page=r[0].strip(),url='https://www.facebook.com/reel/'+r[8],date=r[6],views=r[1],likes=r[3],comments=r[4],shares=r[5],sec=round(d),cuts=int(cuts[r[8]]),line=o,hook=m[0],place=m[1],product=m[2],shots=m[3],end=m[4],note=m[5],followers=r[10]))
json.dump(rows,open('research/top20.json','w'),indent=1,ensure_ascii=False)
from collections import defaultdict
g=defaultdict(list)
for x in rows: g[x['hook']].append(x['views'])
for k,v in sorted(g.items(),key=lambda t:-sum(t[1])): print(k,len(v),sum(v),statistics.median(v))
for x in rows: print(x['n'],x['line'])
