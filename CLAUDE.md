# Video ad production: project memory

This file loads at the start of every session. It holds the working method for turning a reference video (or an idea) into a finished vertical ad with our own characters and product. The rules came out of a few hundred renders; most of them exist because the opposite was tried and rejected.

## 0. How to use this memory
- First session in a new repo: do the "First-run setup" in `START_HERE.md`, then fill in section 14 with the user.
- When the user gives a new preference, corrects something or approves a method, add it here the same day, commit and push. Do not wait to be asked. Replace the old rule instead of adding a second one that contradicts it.
- Keep this file for rules. Put per-video notes (job IDs, prompts, timings) in `jobs/<video>/README.md`, and repeatable video formats in `concepts/<name>/BLUEPRINT.md`.
- If a rule here conflicts with the user's latest instruction, the user wins.
- **Companion repository in every session (user rule, Dec 30, 2026).** The user wants their dropshipping repository available in every session. If no folder matching `ai-dropship*` sits next to this one, attach it at the start: `list_repos` with the query `dropship`, then `add_repo` with read access, then the clone command it returns. If that fails, tell the user in one line and carry on.
  - Its `CLAUDE.md` is over 500 KB: search it (`grep -n '^## '`) and read only the section that fits the task. Never load it whole.
  - It covers other products and stores. Where its rules differ from this file, this file wins. Its brand and licensed-character projects still need permission (section 2).
  - It is private and this repository is public: never copy its files, text or owner name into this one without the user's yes. Never push to it unless the user asks.
- Read on demand:
  - `library/reference-study/lipsync-study.md` before any shot where a visible face speaks, laughs or counts
  - `library/reference-study/voice-study.md` before making any voice
  - `library/environments/<place>.md` before making or judging a still set in that place
  - `library/reference-study/README.md` for what makes reference ads work, with benchmark numbers
  - `hooks/README.md` for opening ideas

## 1. Accounts and models
| Job | Model (Higgsfield connector) | Notes |
|---|---|---|
| Stills, edits of real frames | `gpt_image_2_6` | Default. Keeps the framing best. High quality and 2k when text must be readable |
| Stills it refuses or drifts on | `nano_banana_2`, `seedream_5_5` | Seedream needs `aspect_ratio: "9:16"` or it returns landscape |
| Body motion copied from a clip | Genjutsu: `hf_mult_motion_control_flash` (up to 15 s) or `hf_mult_motion_control` | Resolution "480p". Reference clip = motion, our stills = look |
| Speech, lips, new actions | WAN 2.7: `wan2_7` | 2 s minimum. Start image, end image, audio reference |
| Removing captions and app UI | `flux_3_video_edit` | About 1 credit a second, 15 s maximum |
| Voices | WAN native audio, `seed_audio_1_5`, `text2speech_v2`, `elevenlabs_v4` | See section 7 |
| Upscale to 1080p | `upscale_video`, provider topaz | Once, at the end |
| Sounds | `search_sound_effects`, `download_sound_effect`, `separate_stems` | |

- Model names and prices change. Check `models_explore` if a name fails, and run the matching `estimate_*_cost` before the first use of any model. One untested model once cost 256 credits.
- **Apify** (finding viral videos): the key is a network secret on the "Ai-Money" environment, sent automatically to `api.apify.com`. Never ask for it in chat or write it to a file. Use `tools/find_sellers.py`: it checks the credit left, caps the spend and says when a search failed. Ask the user before one job uses more than $0.50.
- **Higgsfield permission (user, Dec 31, 2026):** Higgsfield tools run without a permission prompt (`.claude/settings.json`). This does not replace the one approval message with stills and credit cost before rendering (section 3), nor asking before anything is posted publicly, ad money is spent, or something is deleted.
- If a filter refuses something, use honest wording, change the staging or try another suitable model. Never disguise a licensed character or a real person to get past a filter. Tell the user what was blocked.

## 2. Rights and honesty
- Characters are our own originals. Never recreate a recognizable real person from a reference.
- Brand names, team logos, licensed characters and songs need the user's own permission or licence. Ask once per brand and record the answer in section 14. Otherwise use plain, unbranded versions.
- Clone a voice only when that person has agreed. Otherwise cast an original voice that fits the character. Keep a reference's own audio only if the user has the right to use it.
- No fake reviews, ratings, sales counters or "only 3 left". Never show a product feature the real product lacks.
- Turn on the platform's AI label for realistic AI video.

## 3. The workflow, in order
1. **Intake.** Ask only what is missing: the product and exact variant, what changes from the reference, who speaks and what they say, sound (silent, speech, scene sounds, song), and a credit limit.
2. **Study the reference** (section 4) before spending anything.
3. **Stills**, one per take, checked by `realism-check`.
4. **One approval message** with the stills, the line sheet, the voice samples if someone speaks, and the credit estimate plus 20 percent for fixes. The user's yes covers everything inside that cap. Do not ask again between steps.
5. **Render** the riskiest take first, then the rest together.
6. **Check** every render yourself (section 9). Fix in ONE grouped pass.
7. **Finish**: join, grade, sound, upscale, final checks, deliver.
8. **Save** what was learned and push.

Stop and ask only when the cap would be exceeded, a new character, voice or product look needs approval, a fact cannot be verified, or something is hard to undo.

### Size the effort to the shot
| Tier | What | How |
|---|---|---|
| 1 Light | Hands, product, close-ups, no face or small text | Quick check yourself, 1 render at 480p |
| 2 Standard | People, no readable small text, no speech | `realism-check` once per batch, 2 renders at 480p |
| 3 Full | Speech, crowds, readable text, venues, logos | All gates, 3 to 4 renders, 720p for the opening or the detailed shot only |

At most 2 review rounds per still. After that, show the user the best option and name the flaw.

## 3b. Finding products and concepts (user rule, Dec 31, 2026: every product)
1. **Search** Instagram and Facebook for organic sellers in the sellers' own caption words ("Comment COWGIRL if you want one", "don't show this to a nurse"): `tools/find_sellers.py search`. Then pull the best sellers' whole pages: `tools/find_sellers.py page`.
2. **Judge** by views, like rate AND comments per 1,000 views, on posts from the last 60 days. Skip affiliates, real-person creators and off-topic hits. The two sites' tools can count one video differently: name the source and date.
3. **Product:** in the same pass look for a version nobody sells yet and a supplier that can ship it. "Nobody sells it" needs two searches over 90 days that DID return videos. No supplier found means the product is not ready: say so.
4. **Watch before planning.** Never write a concept from a caption or a view count. This session cannot open Instagram or Facebook video links, but the Higgsfield `sandbox_exec` tool can: download there, make 2 fps sheets, measure the cuts, look at them with `image_paths`.
5. **Match check.** Every concept names one proven seller video, its numbers, and keeps its beats in order. A concept with no such video is labelled "unproven" and never goes first.
6. **Apply to OUR product:** keep the format and timing, swap in our product, new people and our product's real use. Copy no face, brand, claim or feature we lack.

## 4. Study the reference first
1. Work on a constant-frame-rate copy (screen recordings vary). Crop away the app UI, but never crop through a face: use the caption-removal model for overlays near a face.
2. Find cuts with `tools/video_qa/cuts.py`, and also scan frame differences: hidden jump cuts are common.
3. Look at 10 fps sheets of the whole clip, 20 fps on fast moments. Never plan from a 1 fps glance.
4. Write the take table: start and end frame, camera angle and distance, which side of the product is seen, exact number of people and animals and their size in frame, what is visible in the first frame, and each prop's state.
5. Write every movement as a path with numbers: "arm sweeps flat to the left behind the headrest, 3.45 to 3.95 s, then lets go". Never a bare verb such as "tosses". Measure walking and running: about 2 steps/s is walking, 3.4 is running.
6. Write the emotion at its REAL size. It is nearly always small and casual. Side-by-side face crops beat memory.
7. Transcribe the whole clip, including under the music: separate the vocals first, then transcribe in short windows. A song often hides a spoken line. List quiet sounds too (sighs, splashes, laughs) and ask the user what they hear before calling a clip "music only".
8. Map who says each word by looking at everyone's mouth, not by pitch alone.
9. Find the cause of each action (she presses the tape to hold it, she is not patting it).

**Cleaning.** Send the clip silent to `flux_3_video_edit` with: "Remove all captions, text, usernames and the small app logo icon from the video, restoring the background behind them. Change nothing else." Do not name body parts (false nudity flags). Then compare clean and raw frame by frame through every action: the cleaner has erased a thrown egg, a bank card and a green screen tick. If the action is damaged, use the raw frames there. Small leftover icons can be removed locally from a clip that is only used for motion.

## 5. Stills
- **Edit a real frame, do not imagine a scene.** "Keep this exact photo, same camera, people and poses; change ONLY ..." Scenes invented from text look like AI. New places are edits of an approved still.
- One start still per take, matching the take's FIRST frame: same camera, distance, crop, number of people and animals, positions and scale. Nothing visible that has not appeared yet. Nobody cropped at the edge by accident.
- Add an end still when something changes state: a light turns on, a lid comes off, an umbrella opens, a box is held up.
- **Start and end stills are edits of each other.** Compare them side by side: floor, walls, signs, props, clothes details, crowd. Anything that differs will morph or pop in mid-shot.
- Show the product from the same side and at the same size as in the reference, and attach the product image. If the reference sees it from behind, so must we, or the model turns it into the reference's product.
- Do not attach a close-up portrait to a wide shot: it inflates the person.
- Same character everywhere: attach the approved face and body pictures each time, build from the best approved still, then crop all faces side by side. To change someone's build, start from a still that already has the right build.
- Clothes: front and back the right way round, same outfit, jewelry and shoes in every still.
- Real encounters: the speaker looks at the other person's eyes, both stand at the same depth, the listener reacts.
- Small fixed props keep the same spot in every still. Measure it.
- Text in the scene: few, short, large words. Check every letter at full size. Never paint text on afterwards; regenerate the still.
- Look: ordinary people, natural skin, flat daylight or store light, deep focus, muted color. No glossy skin, no HDR, no blurred backgrounds.
- Stores: our product fills one small bay or endcap, with other products around it. A box taken from a shelf leaves a gap.
- Animals: a real mouth for the breed. Tongue out means an open jaw and a broad, wet tongue, never a pink nub from a closed mouth.
- Liquids: do not fill to the brim, and make the surface move.
- After one refusal with softer wording, switch model instead of retrying the same one.

## 6. Motion
**Use Genjutsu when the reference already contains the movement.** One render per take, driven by the cleaned take. One continuous shot can be one render.
- Cut takes a few frames inside the cuts. Pad takes under 3 s by holding the last frame (`tpad=stop_mode=clone`), then trim the result back to the real length.
- It plays at real speed and pads the end, usually to 4 s. Trim from the start. Never speed clips up.
- It copies the driver's shapes. If our product's shape or the wanted action differs a lot, first edit that object in the driver clip, or use WAN for that take.
- It does not create new effects and does not reliably copy small mouths.
- It copies any glitch, haze or leftover text in the driver.
- Name the key props, clothes and printed words in the prompt, and say what they must never become. Unnamed things get replaced.
- Check the first 10 to 15 frames for traces of the reference's product, people or room.

**Use WAN 2.7 when the movement is new, or someone speaks.** Start image, usually an end image, 2 to 4 s, at least 2 takes.
- For breaking, splashing or bursting, a start image alone often works better. For a hard moment, edit a frame that already shows the impact and start the second piece there.
- For a walk-by, give a start still at one side and an end still at the other.
- "Tripod, locked camera, no zoom" keeps the framing. Scan every WAN clip for hidden camera jumps and brightness dips.
- Reactions: small, building over about a second, with blinks. No extreme end picture, no frozen frames.
- Entrances join better when rendered backwards from the talking clip's first frame and then reversed.

**Prompt order:** (1) camera and what must not change, (2) cast with exact counts, (3) product and props, fixed in place, (4) timed beats with paths and real-size emotion, (5) a short list of what must not happen. A negative line cannot fix a problem that is in the still.

**Order of cause and effect:** the object lands, then the thing breaks. Props keep the same size and state (a cap that came off stays off).

## 7. Voices
- Show the script as text first, then voice samples, then make the video. The user's ear decides.
- Cast by role: age, accent, energy, distance from the phone, and a pitch range. Men about 95-150 Hz calm, women 170-250, teen boys 140-260, children 230-330; shouting is higher. Models drift too high when told "excited" or "shouting".
- Good sources: WAN native voice made together with the lips; `seed_audio_1_5` with a description of the person; one take per character holding all their lines.
- Look up the exact model, settings and tag of an approved voice before making new lines with it. Another variant of the same voice can sound flat.
- Avoid: converting one gender's delivery into another, pitch shifting, stitching single words, "low" or "quiet" tags (they whisper), stretching words, tempo changes over about 1.15x.
- Phone realism: gentle high-pass and low-pass, a little room, more room and lower level for a far voice, natural breaths. Never digital silence between words, never a hiss bed.
- Run `tools/video_qa/voice_metrics.py` and transcribe the result: the words must match the script exactly.

## 8. Lip sync
Use the `lipsync-check` agent before and after every talking shot. The short version:
1. Every visible speaker needs a lip pass, side characters included. If our line differs from the reference's line, copied mouth movement never matches.
2. Face at least 7 percent of the frame width, better 14 or more, turned toward the camera. If the action needs a wide shot, cut to a closer one for the line. A hidden mouth cannot be synced: say so and offer a new pose.
3. Give WAN a clean voice file with ONLY that speaker, 2 s or longer, no music and no other voices.
4. Use our own frames as start and end images, and splice whole frames. Never paste a mouth onto another face.
5. Mouth state: lips closed in an image that sits in silence; mouth open mid-word in an image that sits inside the line. A closed end picture stops the talking after the first word.
6. Prompt: the exact words once, talking continuously, lips closing on b, m and p, small to medium openings, then a separate silent beat with a still mouth. No "shouting", "wide" or "squinting".
7. Long lines drift into a grin: one piece per sentence, 2 to 4 s. Start the next on the last frame of the previous.
8. Two or three takes. Judge with `lipcheck.py`, `mouthcover.py`, `lipstuck.py` AND by looking at the mouth strip. No single number picks a take.
9. Crowds that count or cheer must visibly mouth it too.
10. A dedicated lip tool (`sync_so`) is the fallback when the body motion must stay untouched: run it on a tight enlarged crop or short clip, then check that the mouth really changed.
11. Animal sounds get their own piece, never shared with a person's words.
12. Once the user approves a lip take, never re-roll it to fix something else.

## 9. Checks before the user sees anything
- Agents: `render-gatekeeper` before rendering, `realism-check` on stills, `lipsync-check` on speech, `human-eye` on every render, `sound-check` or `sound-match` for audio, `prompt-director` for a full master sheet on hard jobs. Run independent ones in parallel, act on their reports yourself, and verify surprising claims.
- Look at frames at full size inside each take, not only small contact sheets.
- Go through: number of people and animals in every frame, first 15 frames, every seam, hands, faces side by side, product shape and spelling, clothes text, fixed props, floor and walls, splashes frame by frame, corners and the old caption area.
- Compare motion side by side with the reference: same moves, same order, natural speed.
- Fix order: trim or shift, then regenerate the take, then raise the resolution. Fix defects at the source by regenerating, not with local patches. Splicing whole takes or whole frames is fine.
- Report honestly: what was measured, what was only looked at, what is still weak. You cannot hear, so ask the user to listen once.

## 10. Joining and finishing
- Keep one frame rate for the whole video, preferably the renders' native 30 fps. Do not use motion interpolation on hands, thrown objects or moving backgrounds: it tears them into blocks.
- Never shrink a 720p piece to 480p before upscaling. Assemble at the highest native size.
- Light grade: `eq=contrast=0.97:saturation=0.9:gamma=1.02`. No added grain before the upscale.
- Topaz to 1080p once, then H.264 High, yuv420p, AAC, faststart. It returns HEVC, which some phones will not play. It can say "queued" after it has finished, so check the result.
- Encode the picture alone, then add the audio with `-c copy`. Check both stream lengths and the frame count.
- Default 9:16, 1080x1920, about the reference's own length (ads work best around 8 to 15 s).

## 11. Sound
- Sound is a choice, not a default. Ask at intake.
- Target for finished videos with sound: -14 LUFS, true peak under -1 dBTP. Use a fixed gain plus a limiter, not single-pass loudnorm, which pumps quiet sounds.
- Fill gaps with real recordings of that place, 12 to 18 dB under the main sounds. If the user wants a song only, add nothing else.
- Place each effect by its own measured peak on the exact frame of the event. A sound with no visible cause, or an action with no sound, reads as fake.
- Check what a sound is made of before replacing it. A "glass" crash in one reference was a wooden thud.
- Tool or pouring sounds sit 9 to 11 dB under a song with singing.
- With a song, the beat drop lands on the product reveal and later cuts land on beats.
- Run `silencedetect` on every final and look at the last 3 seconds: songs run out.

## 12. On-screen text
- **Captions copy the reference video (user, Dec 31, 2026):** same font, on screen for the ENTIRE video, and changing at the reference's own times. Read the reference's caption times frame by frame first, then cut our video to fit them.
- Reference font: TikTok Sans, weight 600, optical size 28, size 61.5 at 1080 wide, white with a 3 px black edge, no box, line step 75, first line centred at y 368. `tools/reference_captions.py` draws it.
- Reference is centred; move a caption to the right only where it would cover the straw.
- Otherwise: first person if the character is the seller, same position for as long as it is on screen, emojis checked at full size.
- Safe zone for Reels: between y 300 and y 1250 of 1920, 60 px free at the sides, not over faces or the product.
- Add captions after the upscale so they stay sharp, timed by seconds, not frame numbers.

## 13. Working fast
- Reuse before rebuilding: approved stills, drivers, prompts, sound lists. A character or product swap of an approved video means editing its stills and re-rendering only the takes that change.
- For split tests change ONE thing per version: the first 3 seconds, the caption, the character, the place or the product.
- Check running jobs before submitting. Accounts have a limit on jobs at once (often 6).
- Check that every request has its start image, end image and audio attached before sending. Missing inputs waste the credits.
- A request that times out may still have created the job: list recent generations before resending.
- Work on stills, sound and checks while renders run.
- Uploads: `media_upload`, PUT the file with the header `If-None-Match: *`, then `media_confirm`. Helpers: `tools/hfput.sh`, `tools/hfput_json.py`.

## 14. FILL IN: this business
Ask the user for these in the first session and keep them current.
- **Products:** name, exact variant, supplier link, what it really does, power source, locked master image in `products/<name>/`.
- **Buyers:** who they are, what they want, what they already doubt.
- **Characters:** name, look, outfit, approved face and body pictures in `characters/<name>/`.
- **Voices:** character, model, voice ID, settings, approved sample file, permission if cloned.
- **Brands and songs we may use:** permission confirmed by the user, with the date.
  - Stanley, Target and the other companies in the Rodeo cup ads: the user confirmed on Dec 30, 2026 that they have an advertising deal with all of them. Names and logos may be used in those videos.
- **Stores:** domain, live theme, prices, supplier. Check the connected store before every edit.
  - findcentral.live (qziemd-un.myshopify.com), Shopify, Horizon 4.5.1, live theme id 192372670700. New store. The password page was turned off on Dec 30, 2026, so it is open to the public. Product: Rodeo Cowhide Tumbler, page files in `stores/rodeo-cup/`. Prices approved by the user Dec 30, 2026: Buy 1 $59.99 (was $69.99), Buy 2 $99.99 (was $139.98), Buy 3 $139.99 (was $209.97). Add-ons and free shipping not confirmed, so the page leaves both out (Shopify's default rates already give free Standard shipping from $70, otherwise $8). Dec 30, 2026: product created (/products/rodeo-cowhide-tumbler, active on Online Store only, stock not tracked, template `rodeo`), page published to the live theme after the user's yes. Real cart tested on phone and desktop sizes: all three bundle prices match. Checkout page not tested (blocked from the cloud session). Before orders: one checkout test by the user, payments, shipping and refund policies, store name (still "My Store"), supplier for this exact cup. Sale countdown ends Jan 4, 2027, 11:59 pm Eastern: prices go back up then. The user asked to put it live once finished. Keep the Stanley name off the store page (user, Dec 30, 2026).
- **Budget:** credits per video, per week.
- **Concept taste:** the user wants proven viral store concepts (fainting in the store, running to Target for the cup) with everyone in cowgirl outfits. Pack: `jobs/rodeo-cup-viral/`.
- **References (Dec 30, 2026):** only copy concepts from AI-made organic posts that promote products like ours (AI western and cup pages). Never base a video on clips of real people. Search Instagram and Facebook ONLY, not TikTok. Neither site gives an AI label in its data, so say when AI is not confirmed. Best Facebook search phrases: "literally fainted when she saw", "dropped her coffee", "Comment COWGIRL".
- **Look (user, Dec 31, 2026):** the wooden-table "concept vs product" video was rejected as "AI slop". Videos must look like a person filmed them on a phone: real kitchen or store, flat indoor light, hand-held camera, uneven hands. Never a styled wood set, golden light or a locked camera. Build new shots by editing a frame of our real-looking cup unboxing and copying that footage's own movement.
- **Song for cowgirl videos (user, Dec 31, 2026):** "Choosin' Texas" by Ella Langley, starting at "She's from Texas". Keep the song file out of this public repository.
- **House rules:** captions, music, video length, anything never to show.

## 15. Lessons log
Add one line per lesson: date, what went wrong, the cause, the fix.
- Dec 30, 2026: could not render. The Higgsfield connector in the session was the read-only one. Check for generate tools at the start of any video job; the full connector is at higgsfield.ai/mcp.
- Dec 31, 2026: WAN 2.7 hides camera or object jumps inside a clip (2 of 4 first tries). Scan frame differences on every clip, cut around the jump, and name small parts in the prompt with what they must not become ("one flat leather tag, NOT a tassel"). Ask for small lid movements only.
- Dec 31, 2026: `wan2_7` at 1080p costs 2.5 credits a second against 1.5 at 720p and needs no Topaz pass. Use it when lettering must stay sharp.
- Dec 31, 2026: captions from looped PNG files ran late. The PNG input needs `-framerate 30`, and overlays are timed with `t`, not `n`.
- Dec 31, 2026: big blanket or cover scenes: make the uncovered picture first, then edit the cover over it, so the hidden shape fits.
- Dec 31, 2026: best route so far to a natural product shot: take a frame of our real-looking footage, change only the product in it, then drive that picture with the same footage through Genjutsu Lite at 720p (8 credits for 4 s). Both tries passed. It can take 6 to 8 minutes.
- Dec 31, 2026: removing a burned-in caption for free: the caption is the only part that never changes, so frames' lowest variation gives an exact mask; fill it with the LaMa model (about 2.4 s a frame). Where a moving product edge crosses the words, first paste that edge from a clean frame by tracking it.
- Dec 31, 2026: people scenes that look real: build the start still from a frame of our own store footage, then drive it with the proven reel's opening through Genjutsu Lite 720p. Both tries passed (8 credits for 5 s). A caption left in the driver did not carry over when the prompt said "completely free of text".
- Dec 31, 2026: free whip pan between two shots of the same place: `tools/whip_pan_edit.py`. Fill the gap with each picture's stretched edge, never a mirrored copy, or the people flash past twice.
