import json,os,html
from PIL import Image
R='/home/user/Ai-Dropship-/concepts/ai-health-influencer/';P=R+'page/'
os.makedirs(P+'img',exist_ok=True)
for n in ['A1','A2','B1f','B2f','C1','C2']:
    Image.open(R+f'characters/{n}.jpg').resize((720,1273)).save(P+f'img/{n}.jpg',quality=82)
rows=json.load(open(R+'research/top20.json'))
for x in rows: Image.open(R+f"research/strips/{x['n']:02d}.jpg").save(P+f"img/s{x['n']:02d}.jpg",quality=72)
e=html.escape
def k(v): return f'{v/1e6:.1f}M' if v>=1e6 else f'{v/1e3:.0f}K'
chars=[("Miss Loretta","A1","A2","64, silver curls, red glasses, mustard cardigan. The neighbour who reads the label out loud and does not let you put it in the cart.","My pick. None of the 20 videos has an older Black woman, and two of the pages I found tag their posts for people over 50."),
("Mateo","B1f","B2f","38, buzz cut, moustache, olive work shirt. A tired dad who wants food his kids will eat.","Young men lead the list, but nearly all of them wear a ball cap over long locs. Mateo would not look like a copy."),
("Nia","C1","C2","29, freckles, gap in her teeth, big hair with a green scarf. A funny big sister.","The brightest look and the most energy. Best for quick kitchen tricks.")]
hooks=[("Stop buying strawberry yogurt.","Turns the cup round, finger on the added sugars line. Then plain yogurt and real strawberries.","Swap","The added sugars line is on the label. Women: no more than 6 teaspoons (25 g) of added sugar a day.",[("FDA","https://www.fda.gov/food/nutrition-facts-label/added-sugars-nutrition-facts-label"),("American Heart Association","https://www.heart.org/en/healthy-living/healthy-eating/eat-smart/sugar/how-much-sugar-is-too-much")]),
("Brown bread is not the same thing as whole wheat.","Squeezes two brown loaves at the lens, flips both, points at the first ingredient.","Never knew","Bread can be brown from molasses. Look for the word \"whole\" first in the list.",[("American Heart Association","https://www.heart.org/en/healthy-living/healthy-eating/eat-smart/nutrition-basics/whole-grains-refined-grains-and-dietary-fiber")]),
("You are washing your chicken wrong. Because you should not be washing it.","Raw chicken over the sink, tap about to open, stops. Shows the splash on the counter.","Stop / don't","Washing raw chicken can spread germs to the sink, counters and other food.",[("Cleveland Clinic","https://health.clevelandclinic.org/should-you-wash-raw-chicken")]),
("Put the dish soap down. Not on your grapes.","Soap bottle over a bowl of grapes, pulled away at the last second. Rinses under the tap instead.","Stop / don't","Rub fruit under plain running water. No soap or produce wash needed.",[("FDA","https://www.fda.gov/consumers/consumer-updates/7-tips-cleaning-fruits-vegetables")]),
("If the bottle says \"drink\", it is not all juice.","Orange drink at the lens, finger on the word. Then squeezes a real orange into sparkling water.","Never knew","A drink with less than 100% juice needs a word like \"drink\", \"beverage\" or \"cocktail\" in its name.",[("US food label rule","https://www.law.cornell.edu/cfr/text/21/102.33")]),
("Turn it around. The first word tells you everything.","Granola bar box, slow turn to the back, one finger on the first ingredient. Then homemade oat bars.","Label trick","Ingredients are listed from most to least by weight.",[("US food label rule","https://www.law.cornell.edu/cfr/text/21/101.4")]),
("This is all the added sugar you get today. Watch.","Drops 6 teaspoons of sugar in a glass, one by one. Then holds up a sweet drink.","Just watch","Women: 6 teaspoons a day. Men: 9 teaspoons.",[("American Heart Association","https://www.heart.org/en/healthy-living/healthy-eating/eat-smart/sugar/how-much-sugar-is-too-much")]),
("How old were you when you found out 5 is low and 20 is high?","Slides a finger down the percent column on three packages and sorts them left and right.","How old were you","On US labels, 5% or less is low and 20% or more is high.",[("FDA","https://www.fda.gov/food/nutrition-facts-label/added-sugars-nutrition-facts-label")]),
("That cloudy water in your bean can? It whips like cream.","Can tips over the sink, hand stops it, whips it into white peaks, folds in cocoa.","Never throw out","A recipe, no health promise. This idea reached 3.8M views, so our words and shots must be our own.",[]),
("Did you know two old bananas and a cup of oats is breakfast?","Black bananas at the lens, mash, bake, breaks a bar open.","Did you know","A recipe, no health promise. We test the recipe before it goes out.",[])]
why=[("Food moves in the first second","Something pours, tips, gets cut or gets squeezed right under the face. No hello, no introduction."),
("The first line sounds wrong","\"In France, we never eat lemon.\" \"Never pour out the water.\" You stay to find out why."),
("Everyone owns the ingredients","Lemons, eggs, oats, canned beans. Nothing special to buy."),
("Fast talk, short video","Usually about 33 seconds, about 3 words a second, and a new picture every 2 to 4 seconds."),
("The words are on screen","White text on the chest, a few words at a time, the key word in slanted serif letters."),
("They ask for one small thing","\"Comment yes and follow me.\" Many then sell a recipe e-book.")]
tot=sum(x['views'] for x in rows)
c=''.join(f'<article><div class="two"><img src="img/{a}.jpg" alt="{n} in a supermarket" width="720" height="1273"><img src="img/{b}.jpg" alt="{n} in the kitchen" width="720" height="1273"></div><h3>{n}</h3><p>{e(d)}</p><p class="why">{e(w)}</p></article>' for n,a,b,d,w in chars)
h=''.join(f'<li><b class="tag">{e(t)}</b><h3>“{e(l)}”</h3><p>{e(s)}</p><p class="src"><strong>Fact check:</strong> {e(f)} {", ".join(f"<a href={chr(34)}{u}{chr(34)}>{e(q)}</a>" for q,u in src)}</p></li>' for l,s,t,f,src in hooks)
def short(s): return s if len(s)<=150 else s[:s.rfind(' ',0,150)].rstrip(',')+' …'
v=''.join(f'''<li id="v{x['n']}"><div class="top"><span class="price">{k(x['views'])}<small>views</small></span><div><h3>“{e(short(x['line']))}”</h3><p class="meta">{e(x['page'])}, {x['date']}</p></div></div>
<img src="img/s{x['n']:02d}.jpg" alt="Five frames from the video" width="1096" height="384" loading="lazy">
<p class="nums"><span>{k(x['likes'])} reactions</span><span>{x['comments']:,} comments</span><span>{k(x['shares'])} shares</span><span>{x['sec']} s</span><span>about {x['cuts']+1} shots</span></p>
<dl><dt>Hook</dt><dd>{e(x['hook'])}</dd><dt>Where</dt><dd>{e(x['place'])}</dd><dt>Food</dt><dd>{e(x['product'])}</dd><dt>Shots</dt><dd>{e(x['shots'])}</dd><dt>Ending</dt><dd>{e(x['end'])}</dd><dt>Watch out</dt><dd>{e(x['note'])}</dd></dl>
<a class="btn" href="{x['url']}">Watch on Facebook</a></li>''' for x in rows)
w=''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in why)
doc=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>AI health creator plan</title>
<meta name="claude:search" content="Research page on 20 high-view Facebook reels by AI-style food and health creators, with links and numbers, three original character ideas with pictures, and ten opening lines with fact checks. Looks like a supermarket flyer in yellow, red and white. A content plan or competitor study.">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Barlow:wght@400;500;700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#17130c);--ink:light-dark(#1c1710,#fbf4e4);--tag:#ffd51f;--red:light-dark(#c8201a,#ff7a66);--line:light-dark(#ddd3bd,#453b28);--soft:light-dark(#fff6cf,#262014)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:16px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 Barlow,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3{{font-family:"Barlow Condensed",Impact,sans-serif;line-height:1.08;margin:0;text-wrap:balance}}
h1{{font-size:clamp(38px,6vw,52px);font-weight:800}}h2{{font-size:clamp(32px,5vw,42px);font-weight:800;margin-bottom:8px}}h3{{font-size:25px;font-weight:700}}
p{{margin:8px 0;max-width:68ch}}img{{display:block;max-width:100%;height:auto}}a{{color:var(--red)}}
section,header{{padding:clamp(28px,5vw,60px) max(5vw,16px)}}section>*,header>*{{max-width:1160px;margin-inline:auto}}
header,.y{{background:var(--tag);color:#1c1710}}header p{{max-width:1160px}}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}}nav a{{color:#fff;background:#1c1710;padding:11px 16px;text-decoration:none;font-weight:700}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:32px;margin-top:20px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:4px;margin-bottom:12px}}.why{{font-weight:500;color:var(--red)}}
ul,ol{{list-style:none;margin:0 auto;padding:0}}.hooks li{{padding:20px 0;border-top:2px solid var(--line)}}.hooks h3{{font-size:29px;margin-top:8px}}
.tag{{background:var(--tag);color:#1c1710;padding:3px 10px;font-size:15px}}.src{{font-size:15px}}
.y ul{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px 32px;margin-top:18px}}
.vids li{{padding:26px 0;border-top:2px solid var(--line)}}.top{{display:flex;gap:14px;align-items:flex-start;margin-bottom:12px}}
.price{{flex:none;background:var(--tag);color:#1c1710;font:800 34px/1 "Barlow Condensed",sans-serif;padding:10px 12px 8px;min-width:88px;text-align:center}}.price small{{display:block;font:500 14px/1.3 Barlow,sans-serif}}
.meta{{margin:4px 0 0;font-size:15px}}.nums{{display:flex;flex-wrap:wrap;gap:4px 18px;font-weight:700;max-width:none}}
dl{{display:grid;grid-template-columns:88px 1fr;gap:4px 12px;margin:10px 0 16px;font-size:16px;max-width:760px}}dt{{font-weight:700}}dd{{margin:0}}
.btn{{display:inline-block;background:var(--ink);color:var(--bg);padding:11px 18px;text-decoration:none;font-weight:700}}a:focus-visible{{outline:3px solid var(--red);outline-offset:2px}}
.note{{background:var(--soft)}}
</style></head><body>
<header><h1>The winners put food in your face in the first second</h1><p>I found 20 big Facebook reels by AI-style food and health creators. Together they have about {tot/1e6:.0f} million views. Here is what they do, and how our own creator could do it.</p><nav><a href="#people">Characters</a><a href="#hooks">Our hooks</a><a href="#why">Why they win</a><a href="#list">The 20 videos</a></nav></header>
<section id="people"><h2>Pick our creator</h2><p>Three original people. None is based on a real creator. The names are ideas, not final.</p><div class="grid">{c}</div></section>
<section id="hooks"><h2>10 opening lines for our creator</h2><p>The wording is ours. The food facts were checked at the source.</p><ol class="hooks">{h}</ol></section>
<section class="y" id="why"><h2>Why these videos win</h2><ul>{w}</ul></section>
<section id="list"><h2>The 20 videos, most views first</h2><p>Limited to 3 per page, so one creator does not fill the list. All are from Facebook. Reaction and share counts are often rounded by Facebook.</p><ol class="vids">{v}</ol></section>
<section class="note"><h2>What I could not confirm</h2><p>The AI label. Facebook only shows it inside the app. Your recording shows it on Jayden Daily Health. For the other pages I judged by eye that the person is AI.</p><p>These are the biggest I could find through search and through each page's own reels. Facebook has no full public ranking, so a bigger one may exist.</p><p>Views are the count read on December 29, 2026 and keep changing. I read each script in full and looked at frames across each video. The number of shots is counted by software.</p><p>Several winners make health promises that are not proven, such as detox drinks. We copy the pace, not the claims.</p></section>
</body></html>'''
open(P+'index.html','w').write(doc);print(len(doc),tot)
