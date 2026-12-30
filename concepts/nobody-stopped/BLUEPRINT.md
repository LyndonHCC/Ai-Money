# NOBODY STOPPED (user, Dec 26): "POV: Not ONE person stopped" booth reel as a Jesus-lamp video
Reference `reference_small.mp4` (13.7 s, 30 fps), cuts 4.53 / 6.80 / 7.80 / 8.70 / 9.73 / 10.77 / 12.00 s.
1. 0-4.53 event booth: she offers the product, two people walk past, her smile drops, she puts it down.
2. 4.53-6.80 empty hall: closes the cardboard box, picks it up and walks off.
3. 6.80-10.77 four working clips of about 1 s: ours = SAW, PAINTING, POUR, SANDING (user's order), all on the video's own lamp.
4. 10.77-end showcase clips of the finished lit lamps.
- SOUND (user): ONLY the song "Ordinary" with the singing, exactly as in the reference (`audio/ordinary_reference_full.mp3`). No tool, pour or paper/box sounds.
- Captions in the reference: "POV: Not ONE person stopped to see my Princess rompers😔💔", then "Comment “Princess” if you want one". Ours: see version 1 below.
- Version 1 = Michelle, Bethlehem lamp. Pictures: stand a96241b9-e4b1-490f-9acb-1d4518bc9a0f, pack 2d1f1c38-0b41-49d9-b4ea-17d5a0fd85a3, pour 9c17ac25-d5f1-42a4-a8aa-0920a4a706d4, sand 731af358-1b97-46af-b7b1-1ba5b0754319; painting clip e00c4057 (Mary); lamp reference 9779bedb-8f99-4fb8-bbb9-b9eea3e15218.
- To do in the render step: picture of her lamp set down with a sad face (end of shot 1), clean the reference for motion.
STATUS: waiting for the user's yes.

## Michelle version 1 (Dec 26) `final/Nobody_stopped_Michelle_1080p.mp4`
- Caption (user's words): "POV: Not ONE person stopped to see my Jesus lamps" + sad face + broken heart; end caption: Comment "Lamp" if you want one. Font = Metropolis SemiBold 85 px on 1080, black outline 5 (closest match to the reference), `captions/mk.py`.
- Stills: 1_stand 06e264d3, 2_sets_down 6d1c22f0 (edit of 1), 3_pack e3295b35. Reference clean: FLUX da113cdf removed only the big caption; the static app icons were inpainted locally in the motion guide only.
- Takes (Genjutsu flash 480p): booth 60c88537 (used from frame 24: before that her leg goes through the tablecloth, in both tries), pack c00767d5 (the other try e29927c4 left a lamp behind on the table), pour cb40b144, sand 4343083a, painting e00c4057. Topaz b1d876a0. Built at native 30 fps, no interpolation on moving hands.
- For the next version make the near table end where the reference table ends, so she can stand in the gap from frame 0.
- `assemble.sh`: caption switch must use time (t), not frame number (n): n made the first caption flash back for a moment.
- Sound: the reference's own song track only, untouched. About 65 credits in total.
- Motion: the driver cut at 24 fps from the uneven screen recording made every 5th step in the two hall shots twice as big. `smooth.py` splits only those double steps (32 frames) and drops one tiny step after each. Next time cut drivers from the recording at its real 30 fps and run `mot.py` on the driver and the render.
- Known: "YOU" on her shirt folds under "LOVES" while she bends to lift the box (about frames 152-168).

## Version 2 (user, Dec 26): caption lower, work sounds, lamps on the beat drop
- Final `final/Nobody_stopped_Michelle_1080p_v2.mp4` (`assemble2.sh`, `mix2.py`). Caption moved down 75 px.
- In `audio/ordinary_reference_full.mp3` the bass stops at 10.0 s and the DROP hits at 10.47 s; one beat = 0.544 s. All clips = 2 beats. Cuts at 30 fps: booth 0, pack 119, saw 184, paint 217, pour 249, sand 282, DROP 314 Bethlehem, 347 Rescue at Sea, 380 Open Arms, end 411.
- Sounds in `audio/sfx/` (Epidemic): bandsaw de608bf3 (the same saw as our other lamp videos), water jug pour 04a9c934, orbital sander 8ee8534d. The older pour file is mostly low rumble and the older sander hissed: Higgsfield heard both as harsh glitches. Levels about 9-11 dB under the song, song dips to 85 percent; louder masked the singing. Sander fades before the drop.

## Version 3 (user, Dec 26): captions inside the Instagram/Facebook safe zone
- `final/Nobody_stopped_Michelle_1080p_v3.mp4`. Text starts at y 310 of 1920 (the apps cover the top 270), 2 lines at 66 px, end caption 1 line at 59 px so faces and lamps stay free. Same picture and sound as v2.
