# Human-eye check: Walmart blanket-reveal countdown (reference vs rejected remake), 0-3.6 s

Files: reference `scratchpad/ref6/ref.mov` (crop `ref6/crop.mp4`), ours `scratchpad/ref6/Walmart_reveal_FINAL_1080p.mp4`.
Evidence (all in `/tmp/claude-0/-home-user-Ai-Dropship-/966a26e8-2bf3-5541-94e6-5099e1c5778e/scratchpad/he6/`):
- `fs_0.png` ... `fs_5.png`: 20 fps face crops, REF L / REF R / OUR L / OUR R per row, 0-2.65 s
- `mboth_0..2.png`: 20 fps mouth-only strips, both workers, ref (top two rows) vs ours (bottom two rows), 0-2.2 s
- `ref_late.png`: reference faces 2.3-3.7 s; `wide_a.png`, `wide_b.png`: side-by-side wide 2.2-3.7 s (blanket timing)
- `nat_seam.png`, `seam_full.png`, `seam_full0.png`: our video seams at native 30 fps
- `dspec_ref.png`, `dspec_our.png`: tone-removed spectrograms 0-3.8 s; `spec_ref.png`, `spec_our.png` raw
- `ref_track.json`, `our_track.json`: two-face mouth tracking (mediapipe, crop + upscale per worker)

Not done: I cannot listen. The reference speech is buried in crowd noise and store music (steady tones near 290/590/880/1170/1470 Hz), so its word times come from mouths + tone-removed envelope + whisper on short windows, and they are less certain (about +/-0.1 s) than usual. lipsync.py found 0 % faces (workers' faces are about 70 px tall), so all lip checks are by eye plus my own two-face tracker.

## 1. What a viewer sees and hears in the REFERENCE (0-3.6 s)

Camera: phone held at chest height in the crowd, a static wide shot, no zoom and no cut. A table covered by a pink kids' blanket sits in the centre. Two female Walmart workers (blonde on the left = L, dark curly bun on the right = R) stand on each side. A crowd of about 25 sits behind them, with two phones in the foreground.

Sound: one continuous take, recorded in a loud store. Crowd murmur and store music never stop. The 100 ms level stays between -13 and -23 dB for the whole 0-3.6 s with no silence. The countdown is two women's voices together, warm and excited, at normal speaking size and not shouted. They sound slightly sing-song, with "one" rising and falling.

Speaker and word map (best estimate):
| word | time (s) | who | what the mouths do |
|---|---|---|---|
| "three" | about 0.05-0.45 | BOTH | L: lips blur with motion at 0.0-0.1, then a wide open smile with upper teeth at 0.15-0.55. R: closed smile at 0.05-0.10, opens to a toothy smile at 0.15-0.45 |
| (gap) | 0.5-0.95 | R makes small rounded movements | L relaxes to a near-closed smile from 0.75 to 1.0. R's lips narrow and round at 0.5-0.9 |
| "two" | about 1.0-1.3 (loudest speech peak 1.10) | BOTH, R clearer | R's mouth opens at 1.05-1.15. L shows a small opening at 1.0-1.1, then a closed smile at 1.15-1.45 |
| "one" | about 1.55-1.95 | BOTH | Both mouths open with a dark gap at 1.55-1.8 (L widest at 1.6-1.75). Both then go into open toothy grins at 1.85-2.2 |
| "Let's see how it comes out" | about 2.45-3.7 | probably L speaking while R laughs (low confidence) | They face each other with big open laughing mouths. R gives the widest laugh at 2.8. At 3.1-3.5 both drop their heads as they pull the blanket |

Expression size: big, real, happy. Both workers laugh and smile with teeth the whole time and look at each other, not at the camera. Brows stay near neutral. Their mouths keep changing shape: open on each word, then relaxing into a smile between words. The expression is never a frozen grin.

Blanket and hands: from 0 to about 2.6 s, both hold the front hem corners at hip height with both hands and bounce it gently. The blanket stays on the table. The lift starts at about 2.65. The bottom row of boxes shows at 2.7-2.8. The blanket goes up and over toward the camera at 2.9-3.2, the top of the stack shows at 3.2, and the blanket is clear by 3.4. Both workers bend down with it at 3.1-3.5 and come back up laughing at 3.6-3.7. The reveal happens during and after "let's see how it comes out", never before it.

## 2. What a viewer sees and hears in OUR VERSION (0-3.6 s)

Sound: this is NOT the reference audio. Cross-correlation with the reference is 0.04, so it is a different recording. It is one clean, close-mic female voice with a very high pitch (about 420-460 Hz, almost childlike), no crowd, and no store sound. Between words the level falls to dead air: -45 dB at 0.9-1.2 s and -50 to -58 dB at 2.1-2.45 s. The reference never goes below -23 dB. Word times: "three" 0.25-0.62, "two" 1.30-1.67, "one" 1.80-2.08, "let's see how it comes out" 2.50-3.50.

Audio cut at "two"/"one" (10 ms envelope, `env` output in report section 4):
- "two" ends abruptly: -25 dB at 1.66, then -34 at 1.67 and -38 at 1.68. That is a drop of 8.7 dB in 10 ms, which sounds clipped.
- 1.68-1.79: near silence (-40 to -49 dB).
- "one" starts at 1.800 with a +29.6 dB jump in 10 ms (-48.6 dB at 1.800, -14.7 dB at 1.808). There is no soft "w" glide. It is the loudest word in the track (-11 dB, about 7 dB above "two"), with a shouted pitch that falls from about 700 Hz to 200 Hz. It sounds like a separately pasted, shouted take.

Video seams:
- HARD CUT at 1.533 to 1.567 s (frame 46 to 47): the framing jumps closer by about 10-15 %. The blanket and workers get bigger, and the workers suddenly pull the blanket corners sideways. This lands in the MIDDLE of "two" (1.30-1.67).
- CROSSFADE GHOST at 1.77-1.90 s (frames 53-57): two images show at once (double blanket, double arms, see-through workers). The framing jumps back to the wide shot and the hands teleport from mid-blanket to the low hem. This lands exactly on the onset of "one" (1.80).
- Both seams are inside a word or less than 150 ms from one, so both FAIL the audio-seam rule. Together they are the "slight cut at the two and one" the user saw.

Mouths (see `mboth_*.png`):
- OUR L (auburn): a wide-open laughing grin with upper teeth and a dark gap, held almost unchanged from 0.0 to 0.6. Then a slightly smaller open grin, still nearly frozen, through 1.5. Her mouth does not open more on "three", "two" or "one" and never relaxes between words.
- OUR R: an open toothy smile, almost static from 0 to 1.8. She has small jaw twitches at 0.1 and 0.55 that do not land on our own words.
- Tracker numbers: mouth opening vs our own voice correlates -0.01 (L) and -0.16 (R) at zero lag. There is no lip-to-voice link. In the reference the opening changes per word. In ours it stays wide.
- From 2.3 s the faces turn down and away while they pull. The phrase "let's see how it comes out" plays with no visible articulation, and it plays AFTER the boxes are already revealed.

Blanket: the pull starts at about 2.2-2.3 s (reference 2.65). The blanket is mostly off by 2.7 and the boxes are fully clear by 2.9, about 0.5 s EARLY against the reference's 3.4. At 1.55-1.8 the blanket is stretched sideways, which is not in the reference. After the reveal, at 3.0-3.7, both do jazz-hands and clapping. In the reference they are still pulling the blanket down and laughing at that point.

Count: two workers in both versions, with no extra people in front. The crowd in ours is about 25 people wearing jerseys, which is fine.

## 3. Differences a viewer would notice, ranked by how obvious they are

1. **Wrong voices** (0-3.6): one squeaky, clean, studio-sounding voice replaces two women speaking together in a loud store. Dead silence between words, where the reference has constant crowd sound. The user said this directly.
2. **Cut at "two"** (1.55): the picture jumps closer in the middle of the word.
3. **Cut/ghost at "one"** (1.77-1.90): a double-exposure crossfade, plus the audio "one" starting as a hard +30 dB shout right after "two" is chopped off at 1.67.
4. **Lips do not say the words** (0-2.1): both mouths hold one open grin. There is no opening per word and no relaxing between words. In the reference both mouths open on three, two and one.
5. **Reveal 0.5 s early** (2.2-2.9 vs 2.65-3.4): "let's see how it comes out" plays after the product is already visible, which reverses the reference's suspense.
6. **Who speaks** (0-2.0): the reference has both workers counting together, and both mouths must move on every count. In ours neither visibly counts.
7. **Hands** (1.55-1.8): sideways blanket stretch and a teleport at the crossfade. The reference holds the hem and bounces it gently.
8. **Timing of the count** (0-2.0): ours is about 0.2 s late on "three", about 0.3 s late on "two" and about 0.25 s late on "one" against the reference estimates.
9. **Expression size**: ours shows the right amount of happiness but it is frozen. The reference is equally big but alive: laughing, looking at each other, mouths changing all the time.

## 4. What the re-render must get right (one grouped pass)

AUDIO
- Use the reference's ORIGINAL audio for 0 to at least 3.7 s, unedited and as one continuous slice, at offset 0 +/- 20 ms. Confirm by cross-correlation on the final file (it must be high, not 0.04). No generated voice, no chopped words and no silence. The crowd bed stays in.
- Drive WAN 2.7 with that original audio as audio_references so the lips are built to the real voices (49ers method). Make two takes per piece and keep the better one.

SPLICES
- No video seam may fall inside a word or within 150 ms of one. Word windows to avoid: 0.05-0.45, 1.0-1.3, 1.55-1.95, 2.45-3.7. Safe gaps for a join: about 0.55-0.85 s, and 1.35-1.45 s only if it is unavoidable (it is tight). Better still, make ONE WAN piece cover 0 to about 2.3 s, then join at about 2.2-2.35 s. That join should happen before the lift starts at 2.65 and should use the render's own frame as the end image, so the framing matches exactly.
- Use no crossfades. If a crossfade is needed to hide a mismatch, the start or end image is wrong. Check the frame difference at every join and the camera scale before and after it (no zoom jump).
- Keep the camera static and wide for the whole clip, at the same scale as the reference.

LIPS AND FACES (per word, both workers)
- "three" (0.05-0.45): BOTH mouths open from a smile into a wide toothy "th-ree" with a spread-lip "ee" and teeth showing.
- 0.5-0.95: L relaxes into a near-closed smile. R may round her lips slightly (lead-in to "two").
- "two" (1.0-1.3): BOTH round their lips into a small "oo". R is clearer. Then both relax into a closed smile at 1.15-1.45.
- "one" (1.55-1.95): BOTH start with w-lips, then open to "uh" with a dark gap. Then both go into an open laughing grin at 1.85-2.2.
- "Let's see how it comes out" (2.45-3.7): mostly L talking through a smile while R laughs with her mouth wide open (around 2.8). Confirm the speaker with the user if it matters. Both keep facing each other.
- Expression: big, genuine laughing smiles with teeth, eyes on each other and not on the camera, brows near neutral. Not a frozen grin and not a theatrical round "O". No talking movement in the gaps beyond the small relaxed smile changes.

BLANKET AND HANDS
- From 0 to 2.6 s both hold the front hem corners at hip height and bounce it gently. No sideways stretch and no lifting.
- Lift starts at 2.65 s (after "let's see"). Bottom boxes show at 2.7-2.8. Up and over toward the camera at 2.9-3.2, top of the stack at 3.2, blanket clear at 3.4. Both bend down with it at 3.1-3.5 and come up laughing at 3.6-3.7.
- Add a hold beat to the prompt ("they keep the blanket down on the table and only bounce the hem until 2.6 s, until she says 'let's see'"). Models fire the reveal early, and ours was 0.5 s early.

CHECKS BEFORE SHOWING THE USER
- Cross-correlate the final audio with the reference: offset 0 +/- 20 ms, high correlation. Check the 10 ms envelope at every seam (no level jump, no cut word).
- Make 20 fps mouth strips of BOTH workers next to the reference (`mboth` layout). lipsync.py cannot see faces this small, so judge by eye.
- Check the frame difference at each seam at native fps. There must be no ghost frames.
