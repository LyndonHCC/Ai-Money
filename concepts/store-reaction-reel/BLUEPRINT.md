# Store reaction reel: the format, measured, and the four Rodeo cup versions

Watched and measured Dec 31, 2026 (2 fps sheets, cut detection). Numbers read Dec 30-31, 2026.

| Reference | Numbers | Length | Cuts at (s) |
|---|---|---|---|
| Faint: facebook.com/reel/1217317440619153 (Howdy Cozy Boots) | 48,134 views, 4.1% likes, 2.5 comments per 1,000 | 13.6 | 5.3, 6.5, 8.5, 10.7 |
| Coffee drop: facebook.com/reel/1096817630059880 (Howdy Cozy Boots) | 40,589 views, 3.8%, 2.1 | 12.1 | 4.0, 6.2, 7.8, 9.5 |
| Blanket: facebook.com/reel/2391251161705385 (Howdy Cozy Boots) | 37,557 views, 4.6%, 2.3 | 12.6 | 5.6, 7.3, 9.6 |
| Concept vs product: instagram.com/reel/DhVigTmJ0EL (ranch.wallet) | 376,132 views, 6.4%, 0.3 | 14.5 | 4.0, about 9.7 |
| Same kind of cup: instagram.com/reel/DhhT3Ouo8L5 (cupscoach) | 403,399 views, 2.4%, 3.5 | 13.1 | 4.9 |

Demand for the look itself: instagram.com/reel/DgaCMVoRXDz (the_crafty_bear25), a cowhide-look tumbler craft video, 4,218,690 views, 1.5% likes, Dec 1, 2026. Caption only, not watched.

The four store reels and the cup reel look AI-made to the eye; neither site confirms it.

## What the store reels share (keep this order)
1. **0 to about 4-5.5 s, one unbroken shot.** People walk TOWARD the camera, stop, look off to one side, react. The product is not visible yet.
2. **Fast sideways pan** along their look, about half a second, landing on a shelf full of our boxes. (The blanket version reveals a stack on a table instead.)
3. **About 2 s, first-person hands** open one box.
4. **About 2 s, close-up of the product being used**, one clear feature.
5. **Last 2.5-3 s, product at home**, caption "Comment ___ if you want one".
Captions stay on the whole time, two short lines, and change with the section. Music runs throughout.

## The four Rodeo cup versions, in order
Shared parts 3 to 5, rendered once and reused: (3) hands lift the lid of the cowhide box, pull the dust bag open, cup comes out; (4) iced coffee poured in, lid on, a woman sips from the straw; (5) cup turned a quarter turn on a wooden kitchen counter, concho to camera, "Comment RODEO if you want one".

| # | Opening | Opening caption | Reference |
|---|---|---|---|
| 1 | **The concept vs the product.** 0-4.0 s: hands hot-glue a scrap of cowhide print to a plain cup, the turquoise stone slides off and drops on the table. 4.0-9.7: "Vs..", the box is opened and the cup lifted out. 9.7-14: "The product", slow turn. No store, no faces: cheapest and lowest risk | The concept.. | ranch.wallet, the strongest numbers |
| 2 | **Fainted into his arms.** Cowgirl and cowboy in their 60s walk arm in arm toward us; stop at 1.5 s; both look right; her mouth opens at 2.5; knees soften at 3.0; he catches her by 4.0 and holds; pan at 5.3 | Cowgirls when they see these | Faint |
| 3 | **Everyone drops their coffee.** Three cowgirls with takeaway cups walk toward us; stop at 1.5; look; all three cups fall at 2.0; the middle one points; pan at 3.0 | Cowgirls... look away | Coffee drop |
| 4 | **Blanket reveal.** Two staff hold a cowhide blanket over a table, crowd behind; "Three, two, one"; blanket flies off at 3.0; a pyramid of boxes; high five. Needs lip sync for the count, so make it last | Ranch moms... watch this | Blanket |

## Rules for these
- The cup from the user's own video, `products/rodeo-cup/`. Straw: an open tip people can drink from, always in frame; the purse charm hangs at the side, never on the tip.
- The references say "RUN to Tractor Supply", then "Jk, we actually sell them". Do not say a shop stocks our cup when it does not.
- Boots are heated, our cup is not: never copy the "HEATED" line. No claim about keeping drinks hot or cold until the supplier confirms it.
- New faces, no Howdy Cozy, no pink boxes.
- Everyone clearly laughing or surprised, nobody hurt; the spilled coffee stays on the floor in later frames.
- Song: add it inside the app when posting, or the user confirms the licence.

## How it was watched
`tools/find_sellers.py page` gives fresh video links. In the Higgsfield `sandbox_exec` tool: `curl` the clip, then `ffmpeg -vf "fps=2,scale=180:-2,tile=9x3"` for the sheet and `select='gt(scene,0.22)',showinfo` for the cuts.
