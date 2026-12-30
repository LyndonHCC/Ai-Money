# DAY COUNTER GARAGE REVEAL ("Day N of posting my Christian lamps until I reach the right audience")
- Daily series (user, Dec 24): Michelle, one new video a day, the day number goes up and she pulls a DIFFERENT lamp from behind her back each day. Same motions, same showcase clips, same caption and song as the user's posted Marcus "Day 3" (`reference_day3_posted.mov`).
- Lamp plan: Day 1 Bethlehem Night (nativity), Day 2 Walk on Water, Day 3 Garden Prayer, Day 4 Open Arms.
- Source without caption: `source_garage_no_caption.mp4` (from claude/great-feynman-mmcfv9). The posted cut = source frames 44-134 for the reveal (100 frames shown: 44-143), then showcase from source frame 144 (first clip 35 frames, 144-178), then 185-287 untouched. 238 frames, 24 fps, cuts 100/135/158/180/209. No crop, no speed change. Never re-render the showcase.
- Reveal: Genjutsu flash 480p count 2 (8 credits), driver `driver_reveal_100f.mp4` (media 2aa9e2e1-283b-499c-aa22-aac72dfbc472), images = start still + that day's end still + that day's lamp frame. Name the lamp and "never the blue Rescue lamp with two men" in the prompt: the driver holds that lamp.
- Caption: `caption_dayN.png` is lifted from the user's own posted video (exact font and emojis), only the digit is redrawn. Shown on the reveal only (frames 0-99).
- Audio: the posted video's soundtrack unchanged, at 0 ms.
- Stills: start 25afd3c7; ends day1 9b595663, day2 de47850f, day3 77a6a3de, day4 46e2ade2 (then aligned to the start still by ECC; use the local files, not the raw jobs, for days 2-4). Lamp media: nativity 21aaca18, walk 63c0d1bd, garden 2c6f54a7, open arms c524c28d.
- Lesson: an end-still edit with a close-up lamp photo as image 2 can blow the lamp up to giant size; restyle from a still that already has the right lamp size and say "lamp must not get bigger".

## Render log and lessons (Dec 25, Michelle)
- ROOT CAUSE of a white / see-through flash on the lamp's wood at about 2 s: the user's own Marcus clip has a milky haze on the lamp there (driver frames 46-61) and Genjutsu copied it onto every rectangular lamp. Use `driver_reveal_100f_CLEAN.mp4` (Higgsfield media 91972579-d558-408d-957a-db563c283233), never the old driver.
- Genjutsu returns 4.0 s (120 frames at 30 fps) at REAL speed and drops the last 0.17 s of the 4.17 s driver. `scripts/rt.py IN OUT` makes the 24 fps, 100-frame reveal (real speed to 3.0 s, final hold eased), so the cuts stay on 100/135/158/180/209 and on the song.
- `scripts/br.py IN OUT a b` rebuilds a few bad frames from the clean frames a and b (whole-frame motion interpolation, before the upscale). Used for Day 1, frames 64-68.
- Order: render, `br.py` if needed, Topaz 1080p (3 credits), `rt.py`, `asm.sh DAY reveal out`, `chk.py out`. The caption goes on after the upscale. The scripts expect the scratch names (garage.mp4 = source_garage_no_caption, ref.mov = reference_day3_posted, cap_dN.png = caption_dayN).
- Day 1 (gold Nativity): render 6f8bcaf6-ad7c-44fc-94c3-27103db22fc3 with mid still 1103aff1-f6ae-4aff-8e5a-30421d1eea68, Topaz ef3b8833. DELIVERED.
- Day 3 (green prayer): render 9206b7df-7dff-4e17-8eac-b9c8c6826dac, Topaz 9d44e420. DELIVERED.
- Day 2 (walking on water): render 60003f61-5402-484c-942e-f9854c3e9035, frames 60-69 rebuilt with `br.py`, Topaz 22787bcb. DELIVERED. Small leftover: pale highlight on top of the figure's hair (same in all three Day 2 renders).
- Day 4 (open arms, white): two takes joined with `scripts/hyb.py` (ff409dae up to frame 71, 901a151f from 77, positions eased over 60-90), then `br.py` 71-77, Topaz 2deb7a1d. DELIVERED.
- CORRECTION: the clean driver alone does NOT remove the white wood flash on block-shaped lamps. It still appeared in the renders made with it (Day 1 frames 63-68, Day 2 59-62 and 79-86, Day 4 75-90). The angular green lamp never had it. Plan for it: 2-3 takes per block lamp, check the wood in EVERY frame 45-95, then rebuild the bad frames with `br.py` or join two takes with `hyb.py`.
- Whole series: 13 Genjutsu renders (52) + 1 mid still (2) + 4 Topaz (12) = 66 of the 80 approved credits. human-eye PASS on all four.
