# Reference study: what makes the reference videos work (Dec 17, round 1)

The user asked for every reference video we have been given to be studied: concept, video quality and sound. The goal is to prompt future remakes better and to judge each new video against the references. This is round 1. The user will add more things to look for, so append to it; do not rewrite it.

## What was studied
- **Where the references came from.** Chat uploads from past sessions are gone with their containers. The surviving copies are 1,100 video items in the Higgsfield media library (Nov 15 to Dec 17) and the repo's `hooks/` and `library/refs/` folders on every branch.
- **What was kept.** 107 likely references were downloaded. After removing duplicates and our own drafts, **51 real competitor references** remain.
- **How they were judged.**
  - Each one was measured with `tools/video_qa/ref_metrics.py`: cuts, shot lengths, motion per 0.5 s, look, loudness, dynamics, and speech transcribed with timestamps.
  - Each one was also watched as a contact sheet and written up: concept, hook, beat sheet, camera, emotion, sound, captions, why it works, and prompting takeaways.
- **Comparison set.** **121 of our own finished videos** (`deliverables/*FINAL*` on all branches) were measured the same way.
- **Files.** The per-video write-ups and raw number tables stayed in the original project; this page holds the findings.

## 1. Benchmark numbers (median, with the middle 50 % in brackets)
| Measure | References (51) | Our finals (121) | Verdict |
|---|---|---|---|
| Length | 9.5 s (5.1-12.5) | 12.5 s (8.1-15.4) | Ours run about 3 s longer |
| Shots | 4 (2-5.5) | 6 (3-8) | |
| Mean shot length | 2.2 s (1.8-3.1) | 2.2 s | Same |
| First cut | 3.1 s (1.9-4.5) | 3.0 s | Same: the hook shot is the longest |
| Sharpness, frame centre (Laplacian at 540 px) | 406 (217-609) | 414 (286-623) | **Same.** Whole-frame numbers wrongly suggested ours were 2.5x softer: the app UI and captions add edges. Always compare the centre. |
| Camera shake, frame centre | 0.74 (0.45-1.17) | 0.76 (0.44-1.32) | Same |
| Saturation, frame centre | 85 (74-92) | 92 (78-106) | Ours a little hotter; the top quarter of ours reads as an AI look |
| Loudness | **-14.2 LUFS (-14.8 to -13.8)** | **-17.0 LUFS (-19.4 to -16.0)**, 35 of 101 below -18 | **Ours are about 3 dB quieter** |
| Loudness range (LRA) | **2.1 LU (1.4-4.3)** | **8.4 LU (3.0-12.2)** | References are flat and dense; ours swing |
| Share of 100 ms frames below -45 dB | **0 % (only 2 of 46 above 5 %)** | **29 % (1-52 %)** | References never go silent; ours have dead air |
| Loud vs quiet spread (p95-p10) | 10.5 dB (8-16) | 46 dB (15-164) | Same story: our quiet parts are digital silence |
| True peak | -1.0 dBTP (several above 0) | -2.0 dBTP | |

**The picture holds up against the references; the sound does not.** Most references run a trending song under everything: about -14 LUFS, flat, never silent. Our foley-only and dialogue-only mixes are correct by the user's rules (no music, no hiss bed). Measured against the references, though, they are quiet and full of dead air, and dead air is what makes a mix read as "AI slop". Section 4 has the fix.

## 2. What makes the references work (patterns across all 51)
### Concept and hook
- **Identity callout with reverse psychology is the dominant hook.** Examples: "DON'T show this to a ___ mom/fan", "If you are a NFL mom you NEED this", "Dog Moms don't walk, RUN to Target", "Hello Kitty fans, this is for you". It is the most common hook in every batch (about half the references), often stacked with a second device.
- **The other hook families:**
  - 3-2-1 countdown reveal.
  - Failure first: "idea / concept vs result", "what people think we sell vs what we sell", "1965 vs 2026", "the prototype vs".
  - A shock reaction: hands over mouth, a collapse, dropped beers.
  - A purchase ritual seen first person: cart, card tap, box pushed to the lens.
  - A suspense device: lights off, a cop stop.
  - A brand collab ("BRAND x BRAND").
- **Retail legitimacy.** Many references open in a big-box store (Target, Costco, Walmart, McDonald's, LV, Miniso) with staff uniforms and real price signs.
- **Most references show the product early.**
  - About 75 % have the product, or its shape (under a blanket, in a box), on screen at 0 s.
  - Reveals that are held back on purpose land at 2.4-4.8 s: a blanket pull, a whip-pan following a pointing arm, an unwrap, or a box handed over.
  - "Idea vs" formats hold a 4.5-6.3 s failure setup before the real product appears.
- **Proof beats that keep coming back:**
  - It packs into a bag (portability).
  - Someone takes off a puffer (warmth).
  - A kid uses it.
  - A hidden feature is shown, such as a cord release or a pocket.
  - The product is shown in quantity: a pallet, a pyramid, rows.
  - A second person reacts with envy or laughter.
- **Structure of a full ad (10-16 s):**
  1. Hook in the store or at the purchase.
  2. Home use with close-ups of the features.
  3. Emotional payoff: sleeping, laughing, a group cheer.
  4. Comment-keyword CTA in the last 20-30 %.
  - Short loopers of 3-6 s are a single take built on one reveal.

### Pacing and motion
- **Shot lengths.** The hook shot runs long (first cut at about 3 s, range 1.9-4.5 s). Later shots are 1.5-3 s, and product montages speed up to 0.5-1.2 s cuts.
- **Motion curve.** Motion is low for setup and showcase shots (0.2-0.6 px per frame). It spikes 3-10x on the product's mechanical moment: the umbrella pop, the curtain drop, the blanket fling, a fall, a kick, a whip-pan. The spike sits at the hook or just before the first cut, never randomly. Single-take reveals pay off at about 80 % of their length.
- **Countdown template** (5 references):
  - One locked take of 3.8-5.3 s.
  - "3" at 0.25 s, "2" at 1.25 s, "1" at 2.2 s.
  - The line ("Let's see how it comes out") runs about 1.3 s; the blanket goes up about 0.4 s after the line starts (3.5-4.0 s), followed by about 1 s of cheering.
  - Motion stays near 0.2 px until the lift.

### Camera and look
- **Camera and light.** Always a handheld phone, at eye level or as a POV with hands coming in from the bottom edge. Flat store or daylight. No portrait blur and no zooms except whip-pans.
- **Realism cues:**
  - People cut off at the frame edges, and the filmer's hand or a door edge in frame.
  - Background people doing their own thing; crowds holding phones up.
  - Lived-in rooms with seasonal decor; weather on the lens (rain, wet ground).
  - Ordinary, non-glam faces and believable product quantities.
- **Colour.** Muted daylight saturation, with the brand colour carried through the props. Glowing products go into dark rooms where the product is the brightest thing.
- **Many viral references are AI-made themselves.** Examples: the Hershey talking head (tagged "AI content"), BubbleBow, the LV clerk, Trumpy Cat, the muscle-arm dogs. Tight pacing, a clear hook and real-looking light carry them.

### People and emotion
- **The hero stays small and casual:** a smile, a wink, a calm pull.
- **Big emotion is short and placed on purpose:**
  - A shock face of about 1.5 s as the hook.
  - Real head-back laughs 0.5-0.8 s after the gag.
  - Arms-up cheering only on the last beat.
  - Secondary people (jealous moms, laughing family) carry the big reactions.
- **Comedy arc:** deadpan, then a grin, then a laugh, over 2-3 s.
- **Breadth:** several victims or several breeds and colours widen who sees themselves in the ad (Snoopy: 3 victims; dog hoodie: 4 breeds and colours).

### Sound
- **Music-led.** Roughly 4 in 5 references with audio are a trending or licensed song: -13.6 to -15.3 LUFS, LRA 1-4, never silent, true peaks often at or above 0 dBTP. Character foley is usually buried.
- **Speech is rare and short.**
  - It is used for a countdown line, a hook question ("What are you doing?", "Babe, are you okay?"), a quote ("This is what you spent money on?"), a device voice ("Kick-off!"), a price CTA, or a talking-head line.
  - It is always in the hook or the payoff, at about 3 words per second, with no dead air around it (music or room noise under it).
  - Voices sit 14-28 dB over the quietest parts.

### Captions (we ship without text, but they tell us the intent)
- **Form.** One white caption in the top third with 1-3 emoji. The caption changes on the format beats ("The idea" → "VS…" → "The final product"), and the CTA ("Comment 'X'", "Link in bio", "Check my profile") comes in the last 2-3 s.
- **Our remakes have no text** (user rule), so **the situation itself must explain the hook**: the failure has to be visibly a failure, and the reveal clearly the product.

## 3. Prompting playbook learned from the references (adds to CLAUDE.md)
1. **Write the reference's beat sheet with times before anything else.** For each beat, give the action path, the speed, when the product appears, the motion spike time and the emotion size. Put the times in the prompt ("press at 1.2 s, arms flip by 1.4 s, laugh from 1.6 s, head back by 2.2 s"). Add hold beats before payoffs ("no box visible before 3.9 s"), because models fire events early.
2. **Every state change gets a start still and an end still in the same framing and on the same background.** State changes include: umbrella open, curtain drop, heater on, blanket off, figure arms up, dog into a pouch, lid off, display reading changes, lights off. A still whose background differs from its pair makes the model morph mid-shot.
3. **Protect the risky beats the references depend on:**
   - Rigid boxes being handed over or tossed.
   - Readable product and box text.
   - Display digits, and the fingertip on the real control.
   - Exact person and animal counts.
   - Prop state (cap off, can seated).
   - Liquid and fog with the product still visible through them.
   - Levitation: write "a visible 2 cm air gap".
   - Pans: the pan direction follows the pointing arm.
4. **Emotion words describe the real size.** "Calm pleased half-smile" for the hero; "exaggerated playful mock-outrage, open mouths" only for the secondary people when the reference has it. Big laughs: "mouth open, eyes squeezed, hand to face, short".
5. **Realism lines that match the references:**
   - "Handheld phone footage at eye level, slight sway, flat store/day light, muted natural colour, ordinary people."
   - Background people with their own actions; the edges of the frame lived-in.
   - Never glossy, and saturation kept at reference level (see the grade in section 4).
6. **Text-free hooks.** Since we drop captions, make the hook readable without them: the failure is unmistakable, the identity shows in the outfit and setting (team jerseys, mom with a cart, gamer room), and the product is in frame or its shape is visible from 0 s.
7. **Length.** Aim at the reference's own length. When we add takes, stay at 15 s or less; the reference median is 9.5 s.

## 4. How to judge a new remake against the reference (add to the human-eye / sound-check runs)
Run `python3 tools/video_qa/ref_metrics.py REF.mp4 out/` and `... OUR.mp4 out/`, then compare:

**Picture**
- Shot count and cut times within about 0.1 s of the reference cuts.
- Product-reveal time within 0.2 s.
- The motion-spike time matches the reference.
- `sharpness_center_540` within about 25 % of the reference.
- `saturation_center` no more than about 8 above the reference.
  - Ours often run hot. Pull it down in the grade (eq saturation 0.85-0.9), not with prompt words.

**Sound** (numbers only; the user's own sound rules always win)
- Speech word times within 0.1 s of the reference.
- **Loudness rule:**
  - Master finished videos to **about -14 LUFS** instead of -16 to -20. Every reference sits at -14 and the platforms play them side by side.
  - Avoid stretches of digital silence: under 5 % of 100 ms frames below -45 dB.
  - Fill quiet gaps with sound that belongs to the scene: store walla, stadium crowd, car road noise, kitchen room sound. Do not use a hiss or room-tone bed, which the user rejected.
  - This brings our LRA from about 8 toward the references' 2-4.

## Decision

-14 LUFS is the standard for finished videos with sound, and silent gaps are filled with real scene sound, never hiss (CLAUDE.md section 11).
