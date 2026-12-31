# "Don't show this to grandma" (faint concept, phone-style redo), Dec 31, 2026
Status: approved by the user and finished Dec 31, 2026. 13.2 s, 397 frames. Credits: 4 stills + 16 video. Finished video not stored here (song and private footage).
- Reference: facebook.com/reel/1217317440619153 (48,134 views). Opening 0 to 5.0 s, whip pan 5.0 to 5.6, reveal after.
- Start still: job d9f5f120-7f4d-4235-ae2a-0909f69d6402 (spare 8ccd75a7-0f40-4658-9037-84839ec60664), made from a caption-free frame of our store footage (media 1f60e39e-560e-4fd4-b41f-457dfe6fea09).
- Opening: clean the reference clip with flux_3_video_edit (7), then Genjutsu Lite 720p, 7 s, two tries (about 14 each). Total 35, cap 45 with fixes.
- Rest is free: our own store shot, unboxing and cup. Whip pan made in the edit.
- Captions: opening at chest height (y 740) like the reference, so faces stay clear; then top; cup shots to the right.
- Song from "She's from Texas".

## As built
- flux_3_video_edit wrongly flagged the reference clip as unsafe, so the caption was removed locally with LaMa (free).
- Genjutsu Lite 720p, 8 credits each: 24a3c0f2-ee5a-420a-9e84-4e1808e474b9 (USED, worried grandpa), bd5eab64-1f73-443c-9c3c-e1ca24dd0faa (spare, stray tag on her jacket). Drivers: media 76600e87 (caption removed), 2f637662 (raw).
- Both returned 150 frames for a 160-frame driver.
- Edit: opening 150 frames, whip over 12 frames, store shot frames 6-97, unboxing 261-385 then back to 355. Cuts at 150, 242; last caption at 312. Song from 25.66 s.
- Script: `tools/whip_pan_edit.py` (run from the scratch folder that holds the frames).
