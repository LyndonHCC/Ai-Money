# Mom scolds in Kitchen: JACOB version, SLIM stills (Dec 23)
User: Jacob must be slim, not heavyset. Slim edits of the first set (kept in heavy_old/).
- T0 c6d5eb3a (kitchen start), T1 3edbc4d8 (mother beside him), T2 f60f23ad (painting), T3 fa0c3a3f (bandsaw, made visibly thin, face matched to Jacob; alts c0a8c978, 76876ecc; nano_banana_2, gpt flags it nsfw; alt 0bb896ae), T4 f35fbf6e (resin pour), T5 ee5a8731 (sander)
- Same mother, kitchen, crescent-and-star magnet, black JESUS LOVES YOU tee. Line: "Nobody wants a stupid Christian lamp, Jacob."
- Render rule: 480p, then Topaz 1080p.

## Video v1 (Dec 23) - Jacob_Mom_scolds_in_kitchen_1080p.mp4
- 299 frames, 24 fps, 1080x1920, -14.8 LUFS, cuts on the blueprint frames 72/89/114/139/159/183/209/235/277.
- T1 kitchen: Genjutsu flash 480p (d1debfd8 / 34ff19cc, picked 34ff19cc) then ONE WAN 2.7 720p 3 s lip piece (557734b7, start = render f0, end = render f70, audio = "Nobody wants a stupid Christian lamp, Jacob." Marcus Mom clone, tempo 1.15). T2 painting 36eba07f, T3 bandsaw deda577d, T4 laundry c47a5a84, T5 porch f6e996bb (Genjutsu flash 480p, drivers = FLUX-cleaned blueprint takes 3e9ef97a). T6-T10 showcases = the blueprint's own lamp takes, FLUX-cleaned of captions (650d4c6c), unchanged.
- Topaz bd6255dd (480p to 1080p), captions re-added after Topaz (captions/ folder: Inter SemiBold 55 px + Apple emoji, same emojis and timing as the blueprint).
- Music: instrumental (demucs no_vocals) until 2.4 s, crossfade to the original mix; the singing under the first 2.4 s is lost.

## v2 (Dec 23): caption font + pour target
- User: captions must be the exact blueprint font; the laundry take must pour into the REFERENCE item (the burl-wood + blue-resin Jesus-saves-Peter block), not a clear container.
- Cause of the container: the first T4 render prompt never described the block, so Genjutsu invented a clear tan bin on every frame. Fix: re-render T4 (Genjutsu flash 480p, job d18ee84e) with the still + a crop of the block as image refs, the cleaned reference driver, and a prompt that names the block and says "never a clear container". Topaz 519fa129 on the whole 480p master.
- Captions: `captions/mk2.py` (Barlow Semi Condensed SemiBold, white fill, black outline, tight tracking, sizes fitted to the blueprint's measured line widths and y positions). Proxima itself is not available.
- v3 (Dec 23): first-scene legs fixed with a flux_3_video_edit pass on take 1 (job 40bd1f97, legs-only prompt), scaled 480x832 -> 480x854, whole take replaced; Topaz b7a98ea4.
- v4 (Dec 23): sharper pass (cas 0.7 + unsharp 5:5:0.7, crf 13) on the same Topaz 1080 picture; Laplacian sharpness +15-130%. Topaz 2160p was refused (out of credits, 4.04 left).
- v5 (Dec 23, user: upgrade quality with Higgsfield only): FLUX Video Upscaler, creativity 0 (Precise), 1080p, on the 480p master (job a808b2c5) instead of Topaz; faces/text kept, Laplacian sharpness ~2-3x Topaz. Captions + audio re-applied. Rule: for quality upgrades try flux upscale Precise (cheap, faithful) before Topaz.
- v6 (Dec 23): maroon smear by the chair seat was ONLY in the first 2 frames of take 1 (WAN start frames); FLUX removal edits did not clear it, so frames 0-1 now repeat frame 2; master re-upscaled with FLUX precise (job 514aa73a). Lesson: scan the first frames of every WAN take for artifacts; a start-frame smear is fixed by dropping/holding frames, not by edits.
