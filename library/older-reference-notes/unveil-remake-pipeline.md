# Playbook: "3-2-1 unveil" reference remake (WAN speech + Genjutsu motion)

Goal: remake a reference UGC ad (blanket/cover pulled off our product, pet reacts) fast and right the first time.
Proven on: G-Wagon dog car bed (approved Dec 2). In progress: Grinch couch-protector dog bed (Dec 2).
Update this file after every job. Rules in CLAUDE.md win if they conflict.

## 0. Intake (10 minutes, before any credits)
1. Pull main, read CLAUDE.md. Run `bash tools/video_qa/setup.sh` once per fresh machine.
2. Hard cuts: `python3 -I tools/video_qa/cuts.py REF.mp4`. Contact sheet at 5 fps for the first shot: `ffmpeg -ss 0 -t 6 -i REF -vf "fps=5,scale=240:-1,tile=6x5" sheet.jpg`.
3. Write the shot table: start, end, what moves, event times (blanket lift, pet move), speed and distance of each move, emotion timeline.
4. Is there really speech? Audio often is music only. Measure speech bursts with a 50 ms loudness envelope, never trust speech-to-text timestamps.

## 1. Stills (cheap, 2 credits each at gpt_image_2_6 high 2k; 0.75 at low 1k for exploring)
Order that worked (Grinch bed): product on its own, flat blanket, our character portrait, our pet portrait, THEN the combined start still using all four as image_references, then the reveal still (blanket in the air, product uncovered). All stills share one room and one camera.
- Explore themes at 1K low first, regenerate the chosen one at high 2k.
- Our woman: ordinary, light makeup, UGC selfie look (glam reads as AI in motion).
- Pet: one animal, fully in frame, never cropped at an edge.
- Brand marks: logo patch on the product, repeated small logos on the blanket. Check spelling and consistency on every still.
- Safety filter: a character plus a pet lying together was flagged. Do not word around it; change the composition.

## 2. Gate (never skip)
Run render-gatekeeper (pre-render) and human-eye; get GO, give the user the beat sheet with speed, distance, emotion, plus the credit estimate; wait for approval.

## 3. Clean the reference
Caption over the picture: flux_3_video_edit ("Remove all on-screen text overlays ... change nothing else"), about 1 credit per second. Small leftover icons: tight cv2.inpaint box. Check start, middle, end of every shot at full size.

## 4. Render
- Motion: Genjutsu (hf_mult_motion_control) one clip per shot, cut at the exact shot boundaries (trim a few frames early). It plays at real speed; do not speed up.
- Angle-matched stills per shot; add the product image to every shot; "rigid shape, never sleek/furry" in the prompt when the reference product differs.
- Speech shot: WAN 2.7 (wan2_7, 720p, 3 s) with start_image = first frame of the Genjutsu shot, end_image = frame right before the blanket pull. Natural casual delivery, two takes, pick by mouth-to-word timing. Never stretch or boost a word, never dub over another model's mouth, never use a lip-sync tool.
- Splice WAN 3.0 s + Genjutsu from the seam frame. Check the join with a frame-difference test.
- Topaz 1080p, then re-encode H.264 high yuv420p + AAC faststart (Topaz returns HEVC).

## 5. QA after every render (before showing the user)
Side-by-side with the reference at the same timestamps: face crops (emotion size), event times, paths, one pet, product fixed and identical, text/logo/watermark scan including corners and old caption area. Fix everything in ONE re-render.

## 6. Speed tricks
- Do independent stills in one `generate_image_batch` (up to 12).
- Reuse approved stills and voice takes across variants (Grinch, pink, plaid): only the product and blanket images change, the room, woman, dog and timings carry over.
- Keep one folder of approved job IDs in CLAUDE.md so the next session never regenerates them.

## Lessons log
- Dec 2 Grinch bed: the gate returned NO-GO on stills. Fix recipe that worked: (1) rebuild the product in the reference's exact shape first (flat rectangular mat, three bolsters), (2) make the start still in the reference framing (wide, high, small woman, dog and tree on the right), (3) make the reveal still as an EDIT of the start still (first image_reference = start still), (4) make the shot 3 start still, then edit it for the leap pose, the lying pose and the close-up. All of this came out consistent in 3 rounds, about 28 credits.
- Costs seen: Genjutsu full 84 credits per 5 s, Genjutsu Flash 24 per 5 s, flux_3_video_edit 15 for 11.6 s, WAN 720p 3 s 4.5. Quote before every plan; Genjutsu full is the biggest line.
- pose.py needs libEGL (apt may fail); without it the gate measures by eye at 10-20 fps. Say so in the report.
