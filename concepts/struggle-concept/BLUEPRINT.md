# STRUGGLE CONCEPT ("The struggle vs ... / The savior") — locked blueprint (Dec 23)

Reference: `Struggle_concept_BLUEPRINT_ref.mp4` (1080x1920, 24 fps, 274 frames = 11.42 s, -13.0 LUFS, LRA 3). Contact sheet: `contact_sheet_2fps.jpg`.
Audio = a song only (sung lyrics 0-11 s, "Stayin' drunk on a ride ... angels of the world are jealous ..."); no spoken lines. Keep the same song/audio feel; per CLAUDE.md the reference audio is kept at 0 ms when the user says "same sound".

## Take table (24 fps frames; every cut verified by frame-difference)
| # | Frames | Time | What happens | Caption |
|---|---|---|---|---|
| T1 | 0-23 | 0-1.0 | Marcus (heavy-set Black teen/young man, black JESUS LOVES YOU tee, black nitrile gloves, wood-bead bracelet) lowers the unpainted silver figurine with tweezers into a tall tub of clear resin in a workshop | The struggle vs ... |
| T2 | 24-47 | 1-2 | Close top-down: tweezers hold the figurine in a clear tub of resin | same |
| T3 | 48-71 | 2-3 | Kneeling on the laundry-room tile floor (washers behind), flexing open a white SILICONE MOLD with both gloved hands; the finished hero lamp stands at the LEFT EDGE of the frame, so it must be swapped too | same |
| T4 | 72-95 | 3-4 | Close-up: painting/detailing the small figurine with a fine brush, gold paint smears on a paper towel (gold paint going onto the bare silver figurine) | same |
| T5 | 96-119 | 4-5 | Bandsaw: pushing a red resin-wood slab through the blade, safety glasses | same |
| T6 | 120-168 | 5-7.04 | CRYING take: black zip hoodie over the tee, bare hands, wipes eyes, then hands clasped, tears; workshop shelf behind | same |
| S1 | 169-209 | 7.04-8.71 | SHOWCASE 1: finished lamp on a floral quilt bed (moss + Jesus statue lamp) | The savior 🙏🏾✝️ |
| S2 | 210-232 | 8.75-9.67 | SHOWCASE 2: nativity-star lamp, dark, on a dark wood table with old phone/books, warm light | same |
| S3 | 233-254 | 9.71-10.58 | SHOWCASE 3: Jesus statue lamp on a dresser | same |
| S4 | 255-273 | 10.63-11.42 | SHOWCASE 4: nativity-star lamp on a crocheted doily in a recliner room | same |
Hard cuts land exactly on 24/48/72/96/120/169/210/233/255. Every struggle take is exactly 1.0 s except the cry (2.04 s).
Captions (1080x1920 px, approximate, re-measure before building): white condensed grotesque with a BLACK OUTLINE, same family as the egg/mom captions. "The struggle vs ..." 0-7.04 s: left edge x~285, vertical centre y~855. "The savior 🙏🏾✝️" 7.04 s-end: left edge x~240, right edge ~845, vertical centre y~308. Emojis = folded hands MEDIUM-DARK skin tone (1f64f-1f3fe) + purple latin cross (271d-fe0f), Apple style. The egg folder only has the medium tone (1f3fd): fetch 1f3fe and 271d-fe0f. Rebuild with `concepts/egg-thrown-hook/captions/mk3.py` (font in its `fonts/`).

## Changes the user asked for (Dec 23)
1. Same concept, same takes and timing, swap the HERO lamp he is making: first version = the CRUCIFIXION lamp (L1) in every struggle take (figurine in the resin, tweezers, painted figurine, box, bandsaw slab). The figurine he dips/paints is the crucified Jesus on the cross, not the standing statue.
2. SHOWCASE ROTATION for split testing (Facebook): the four showcase slots (S1-S4, same durations as the reference) are filled with 4 of the 6 lamps below and rotated per version, so each video shows a different set/order and a different hero lamp being built.
3. Character = Marcus (JESUS LOVES YOU black tee, bracelet, gloves). Voice-free; song audio only.
4. All renders 480p then FLUX Precise 1080p; no Genjutsu/WAN 1080p. Realism + prop-continuity checks apply (the lamp in the box, the figurine in the tub and the painted figurine must be the hero lamp's own figure and colours).

## Lamp library (source photos in `lamps/`; user supplied Dec 23)
| ID | File | Lamp | Look to keep exactly |
|---|---|---|---|
| L1 | L1_crucifixion.png | Crucifixion (Jesus on the cross) | clear resin block, walnut-burl cap top with green moss edge, wooden cross with a small wood plaque (lettering not legible in the photo: keep it as unreadable carved marks or a clean INRI, ask the user), Jesus bare-chested with a crown of thorns and a cream LOINCLOTH, wrists roped to the cross, wispy golden smoke in the resin, warm glow from the top, green-gold moss base, light oak plinth |
| L2 | L2_nativity_star.png | Nativity (manger star) | irregular pentagon clear block, bark/wood edge, glowing gold 8-point star, Holy Family + animals on a snowy/wood base, warm LEDs |
| L3 | L3_jesus_statue_moss.png | Jesus statue in moss (the reference's lamp) | tall clear block, red burl top/base, bright green moss, grey robed standing Jesus with open hand |
| L4 | L4_jesus_arms_open_snow.png | Jesus, arms open on snow | white robe + cream sash, arms raised, white-grey snow/rock base and ceiling, burl wood top and bottom, cool blue light |
| L5 | L5_praying_gethsemane.png | Jesus praying (Gethsemane) | pentagon clear block, olive tree, Jesus kneeling at a rock in a red cloak, green moss, wood plinth |
| L6 | L6_saves_peter.png | Jesus saves Peter | tall clear block split by water line, Jesus (cream robe, plum sash) pulling Peter (olive tunic) from blue sea, burl wood top/bottom |
Existing masters (CLAUDE.md): Praying 978919e8, Walking on Water a472f978, Saves Peter 0695d6f9 (Higgsfield). Use the user's new photos as the source of truth for L1-L6; make a clean master still per lamp before any render.

## Rotation matrix (default; change if the user prefers)
Hero lamp is built in T1-T5 and is ALWAYS showcase slot S1 (payoff). S2-S4 = the next three lamps in the ring L1 > L2 > L3 > L4 > L5 > L6 > L1.
| Version | Hero (T1-T5, S1) | S2 | S3 | S4 |
|---|---|---|---|---|
| V1 | L1 crucifixion | L2 | L3 | L4 |
| V2 | L2 nativity | L3 | L4 | L5 |
| V3 | L3 statue | L4 | L5 | L6 |
| V4 | L4 arms open | L5 | L6 | L1 |
| V5 | L5 praying | L6 | L1 | L2 |
| V6 | L6 saves Peter | L1 | L2 | L3 |
Each showcase keeps the reference slot length (S1 1.67 s, S2 0.92, S3 0.88, S4 0.79 s) and its set style: S1 quilt bed, S2 dark wood table, S3 dresser, S4 doily/recliner (set can stay fixed or rotate with the lamp: decide per version, track in the table below).

## How to render a version first time (lessons from the egg video, CLAUDE.md "Jacob EGG v2 ROOT CAUSES")
- FLUX-clean the reference captions, cut drivers T1-T6 from the clean, edit reference frames into stills (hero lamp + Marcus anchor + SHIRT CROP attached, print readable in every still), Genjutsu flash 480p count 2 per take driven by the reference take (no WAN except lips, none needed here).
- Showcase takes: Genjutsu driven by the reference showcase clips, still = lamp placed on that set; or reuse the cut-in reference only after swapping the lamp (never keep the reference lamp visible).
- Check at 1080p chest crops for the JESUS LOVES YOU print in every frame, the hero lamp shape against its photo, caption text and emoji, cut frames, LUFS -14/TP -1.

## The user's own words (Dec 23)
"we're gonna save this video concept ... under the struggle concept ... six pictures ... for the showcase clips; for the one he's going to be working on we're gonna be using the Jesus hanging on the cross ... swap that out for the one that he's currently working on ... swapping out the rotation of those showcase clips just to see which one performs the best ... split test ... on my Facebook platform ... still going to use the Marcus character, which is this character right here ... same duration for each clip, but instead of having two items ... only gonna be four of them shown in each video ... rotating them out in each video ... The character is gonna be working on a different lamp in each one."

## Status and open points
- NOTHING rendered or generated yet. No stills, no lamp masters, no credits spent on this concept.
- The reference's 4 showcase slots only used 2 lamps (statue twice, nativity twice). Ours uses 4 DIFFERENT lamps.
- NOT confirmed by the user: that the hero lamp also fills slot S1, and the rotation matrix order. Both are proposals.
- Character: Marcus = the heavy-set young man in the reference video = locked look in `characters/jesus-lamp-kid/` (anchor job a0f263f0-711b-4008-9800-078314ca94c1). The video itself is the best face reference. Keep him heavy-set (the SLIM rule is only for Jacob).
- Captions are wanted in this concept (it overrides the general no-on-screen-text rule).
- The bandsaw slab is burl wood: it can stay in every version. The dipped/painted figure, the lamp beside the mold and the showcase lamps change.
- The tee print in T4 is drawn in a different, smaller font than the other takes: ours should be the same block print everywhere.
- Lamps L2 and L3 were photographed on AliExpress/Alibaba-type listings, L5 and L6 on Etsy; suppliers are not chosen. Do not state product facts beyond the photos.
- See `frames_numbered.jpg` for numbered frames of every take.

## Versions made
(none yet; user to approve stills first)
