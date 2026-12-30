# MOM SCOLDS IN KITCHEN: blueprint (user rule, Dec 23, LOCKED)

The user's own finished video, saved as the master blueprint for this style. Future versions use DIFFERENT characters (and at most a different environment) but keep everything else exactly the same: the mother's line (only the name changes), the music, the takes and cut times, the camera, the showcase lamps and their order, the caption wording and timing.
More variations of this concept will be uploaded and added below as `variant 2`, etc.

Files in this folder:
- `Mom_scolds_in_kitchen_BLUEPRINT_v1.mp4` (1080x1920, 24 fps, 12.46 s, original audio, captions burned in)
- `blueprint_audio_full_mix.mp3` (original mix: music + her line, -16.3 LUFS, LRA 3.0, peak -0.4 dBFS, never silent)
- `contact_sheet_2fps.jpg`, `take_starts.jpg` (first frame of each take)

## Measured facts
- 299 frames at 24 fps. Hard cuts at 3.00, 3.71, 4.75, 5.79, 6.62, 7.62, 8.71, 9.79, 11.54 s (ten takes).
- Audio: the song plays the whole video (no dead air). The mother's line sits on top of it at 0.00-2.42 s: "Nobody wants a stupid Christian lamp, Marcus." (whisper word times: Nobody 0.00-0.52, wants 0.52-0.80, a 0.80-0.94, stupid 0.94-1.28, Christian 1.28-1.70, lamp ~1.70-1.96, Marcus 1.96-2.42). No other voice. No visible sander/saw sound called out separately; the mix is music-led.
- Captions (white Proxima-style bold, two lines, centred at about 45-48 percent height, emoji at the end):
  - 0.00-~6.5 s: "Making STUPID Christian (cross) lamps is a waste of time (sick face)(rolling eyes)" (in quotes)
  - ~6.5-~10.4 s: "Would you buy one of these ? (pleading face)"
  - ~10.4-12.46 s: "They're handcrafted by me ! (praying hands)(builder emoji)" (the caption text moves to the top of the frame for these takes)
  - CAPTIONS ARE KEPT (user rule, Dec 23): same wording, same emojis, same timing and style in every version. The ONLY allowed change: the last emoji (the scientist/builder emoji after the praying hands) becomes the woman version when the character is a girl. Rebuild them locally after Topaz (Proxima-style bold white + Apple emoji PNGs, as in the Snoopy POV caption set).
  - (older note follows) Captions are part of THIS blueprint. Our standing rule is "no on-screen text unless the user asks": for this concept, captions stay on in every version. Reference-style caption overlays can be rebuilt locally and added after Topaz.

## Take table (cut times from cuts.py)
| # | Time | Shot | What happens |
|---|------|------|--------------|
| 1 | 0.00-3.00 | KITCHEN, wide-medium, locked handheld, from the side | Boy (red JESUS LOVES YOU sweater with a gold cross, jeans, blue gloves) sits at the kitchen counter dipping a figurine with tweezers into a resin tub; paint pots and brushes on the counter. Mother in a red hijab and maroon scrubs walks in from behind him, stops beside him and says the line over the first 2.4 s; the boy keeps working, then turns his head to look at her. Green crescent-and-star magnet on the white fridge. |
| 2 | 3.00-3.71 | Close-up, bedroom desk | Boy (black zip hoodie, JESUS LOVES YOU tee) paints the Jesus-saves-Peter figures on the resin water base with a thin brush. |
| 3 | 3.71-4.75 | Bandsaw | Boy cuts a wood block on the bandsaw, sawdust piles up, tan trousers in the frame. |
| 4 | 4.75-5.79 | Laundry room | Boy pours resin from a measuring cup into the lamp base on top of the washing machine. |
| 5 | 5.79-6.62 | Back porch | Boy sands the finished resin lamp with a round orbital sander on the porch rail. |
| 6 | 6.62-7.62 | SHOWCASE 1 | Nativity lamp (star, manger scene), lit, on a dark wood table in a living room. Caption: "Would you buy one of these ?" |
| 7 | 7.62-8.71 | SHOWCASE 2 | Tall block lamp with Jesus, arms open, white wave base. Same table and room. |
| 8 | 8.71-9.79 | SHOWCASE 3 | Tall green moss lamp with standing Jesus, red resin base; Jesus portrait, cross and floral sofa behind. |
| 9 | 9.79-11.54 | SHOWCASE 4 | Garden prayer lamp (Jesus praying under an olive tree, light-wood base, green glow); caption changes to "They're handcrafted by me !" about 0.7 s in. |
| 10 | 11.54-12.46 | SHOWCASE 5 | Walking on Water lamp (Jesus on blue waves, glowing blue) on a patchwork quilt with dominoes and red + black bead bracelets; dresser of Jesus portraits behind. |

Showcase shots: slightly low, locked camera at table height, warm evening practical light, shallow reflections on the polished table, Jesus portraits / crosses in every room. Each lamp keeps the exact design of its lamp master.

## How to make a new version (same blueprint, different cast)
1. Intake: pick the new characters (mother's look and clothes, son/daughter, name in the line) and say whether the environment changes. Line = "Nobody wants a stupid Christian lamp, [Name]." with the same delivery and 0.00-2.42 s timing.
2. Picture: Genjutsu driven by THIS video's takes (clean the captions first: FLUX short prompt, then re-add captions locally at the end); take-1 kitchen and the craft takes are re-cast by editing the blueprint's own frames (stills = edits of the blueprint frames); the five showcase takes use the same lamps in the same order, only the room dressing may change.
3. Voice and lips: mother's line via the Marcus Mom clone (`characters/marcus-mom/`), WAN lip piece with the continuous-speech and entry-frame rules (see CLAUDE.md "Marcus mom lamp" v7/v10 and "Hijab kitchen" v7). If the mother's mouth is hidden in the blueprint pose, say so.
4. Music: the SAME song at the SAME level and timing as the blueprint (take it from this file's audio), the new line mixed over it like the original (voice clear, song under it, -14 to -16 LUFS), no dead air. Never swap the music.
5. Props: the kitchen fridge magnet (or a different fixed prop) sits in the same spot in every still and every frame of take 1.
6. Checks: all ten cut times land within 1 frame; showcase order and lamp designs match; caption text, emoji and timing match (if kept); realism-check on stills, lipsync-check and mouthcover on the mother's take.

## Variants of this blueprint
- variant 1 = this video (boy, red-hijab mother, kitchen with crescent-and-star fridge magnet).
- variant 2+ = to be uploaded by the user.

## Name rule (user, Dec 23)
The name in the mother's line always equals the name the user gave the character (Marcus, Michelle, Jacob, ...). Everything else in the line stays identical.
- variant TIMOTHY (Dec 27): `timothy_v1/` (README there; "Ordinary" drops on the first lamp).
