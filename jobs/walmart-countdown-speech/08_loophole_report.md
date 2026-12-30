# Loophole report (speech fix, Dec 7). Evidence files in /tmp/claude-0/-home-user-Ai-Dropship-/966a26e8-2bf3-5541-94e6-5099e1c5778e/scratchpad/ref6/gate

## Diagnosis of the rejected file (Walmart_reveal_FINAL_1080p.mp4)
- Audio splice at 1.80 s: level jumps from -45.9 dBFS (1.75) to -12.7 dBFS (1.80) in 50 ms; piece B starts mid-"one". This is the "slight cut at the one".
- Video seam A->B: frames 54-57 (1.80-1.90 s) crossfade shows TWO blanket positions ghosted on top of each other and the hands jump (frame diff 7.0 at frame 56 vs median 3.4; /tmp/claude-0/-home-user-Ai-Dropship-/966a26e8-2bf3-5541-94e6-5099e1c5778e/scratchpad/ref6/gate/rej_seams.png). Also a jump inside piece A at frame 47 (1.57 s, diff 11.7) during "two"/"one".
- Seam B->C at frame 114 (3.80 s, diff 7.5) with an audio level drop from -18.5 to -28 dBFS.
- Dead digital silence -45 to -53 dBFS at 0.65-1.25 s and 2.10-2.45 s; the reference never drops below -26 dBFS (music + room). Sounds edited.
- Word onsets vs reference: three 0.22 vs 0.12 (+0.10 s), two 1.27 vs 0.90 (+0.37 s), one 1.80 vs 1.34 (+0.46 s), let's 2.47 vs 2.34 (+0.13 s). New voices, not the reference's.

## Checklist
A Speed: PASS. Motion comes from r1 (approved), timing matches the reference within 0.03 s. WAN prompt copies r1 times.
B Emotion: PASS in prompt (laughing open mouths per count, big laugh 1.75-2.0, right worker laughs 2.6-2.85). Risk: WAN made theatrical O mouths before; the prompt forbids it, judge by eye.
C Background: PASS. Start and end images are frames of r1 (same set).
D No cuts: PASS with one seam at 3.87-4.0 s (4-frame crossfade into r1 120) at the calmest frame (diff 1.9), no word within 0.3 s; audio is not cut at all.
E Product: PASS if the end image carries the boxes (r1 frame 120 shows the full pyramid). Check BALLBRELLA spelling on the WAN frames 3.25-4.0.
F/G/H: unchanged from approved r1. PASS.
I Pose stills: not applicable (frames from r1).
J Text and audio: FAIL until answered - the original audio has a MUSIC bed (steady notes ~590/730/880/1100/1450 Hz, bass pulse about every 0.6 s, never stops). House rule is no music; the user asked for the reference voices exactly. Needs the user's choice.
K Credits: estimate pending (estimate_video_cost wan2_7 720p 4 s, count 2); main assistant to quote.
L Read-back: speaker table and beat sheet (02, 04) ready to show.
M1 Speaker map: PASS (04). Pitch could not be used (locks onto music notes); speaker evidence is mouth crops. "Let's see how it comes out" = left worker, medium confidence (right worker's mouth is closed 2.3-2.5 on "Let's", laughing 2.6-2.85; both faces hidden 2.95-3.45 during "comes out").
M2 Original voices: PASS in plan (audio_references = original; final audio = original 0-5.0 s uninterrupted from 0). Fix applied: feed WAN the separated VOCALS stem, not the music mix - with music under the whole clip there is no silence and WAN may lip-move to the music (ghost talk).
M3 One continuous piece: PASS. All worker speech is 0.12-3.55 s; the 0-4.0 s piece covers it; no audio edit anywhere. 0-3 s would cut "comes out!"; 0-5 s is possible (end = r1 frame 149, no tail) but replaces more approved motion.
M4 Boundaries: start r1 frame 0, end r1 frame 120 = calm (workers posed). PASS. Risk: WAN replaces r1's blanket pull 2.6-3.25 s and may fire it early (0.3-0.5 s early in past WAN pieces).
M5 Prompt: PASS (who/when, both lips together on counts, closed smile between words, emotion size).
M6 Two takes + strips + final check: in plan (09). lipsync.py cannot measure 45 px faces: eye check at 15-20 fps.

## Added free option
r1 + original audio with no WAN at all (F0). By eye (/tmp/claude-0/-home-user-Ai-Dropship-/966a26e8-2bf3-5541-94e6-5099e1c5778e/scratchpad/ref6/gate/cmp_mouths.png) r1 already copies the reference's laughing mouths on two, one and the 1.8-2.0 laugh; misses "three" on the right worker and "let's see" on the left. Zero credits, no seam, motion 100 percent approved. Build it first and compare.

Verdict: NO-GO until the user answers the music question. Everything else is ready; after the answer it is GO.
