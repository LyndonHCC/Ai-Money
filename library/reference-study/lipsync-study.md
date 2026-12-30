# Lip-sync study: why our talking characters keep failing, and the one method that works

> Rights: keep a real person's recorded voice, or clone it, only with permission to use it (CLAUDE.md section 2). Otherwise cast an original voice and skip the steps that reuse the reference's audio.

Built Dec 19 from every lip-sync note in the original project, about 25 videos and 60+ WAN takes. The BARKFLEX bulldog trooper line was the test case. Read this before ANY video where a character on screen speaks, laughs or counts.

## 1. The failures, grouped by root cause

| # | Root cause | Where it happened | What the viewer saw |
|---|---|---|---|
| A | **No lip pass at all.** Genjutsu copies body motion but NOT speech on small or medium faces. We laid the reference audio over a closed mouth. | Bulldog trooper (Dec 19), 49ers countdown girl (Dec 6), Suit-cat woman | Voice plays, mouth shut |
| B | **Voice dubbed over another model's mouth** (Seedance/Genjutsu + TTS, sync_so lip tool) | G-Wagon v1 (Dec 2) | Mouth never matches |
| C | **Pasted mouths** (WAN lips composited onto the render face) | Basketball v3-v12, Coca-Cola Frost v2 | "Glitching", lips stuck open, face looks like someone else |
| D | **Music or other voices in audio_references.** WAN mouths whatever it hears: song, the other speaker, crowd | Walmart v1, Petco v2 (held sung note), basketball (off-camera voice) | Talking in silence, listener mouthing the other person's line |
| E | **Start/end image with an open mouth or a mid-motion pose** | Basketball round 4, Coca-Cola Frost v3 (end image mid whip-pan) | Mouth held open through pauses; WAN invents its own motion and the splice jumps |
| F | **No silence beat in the prompt** | Coca-Cola Frost v4, basketball v13 | Lips keep moving after the last word |
| G | **Intensity words in the prompt** ("eyes widen", "squinting", "shouting", "whiny") | G-Wagon, basketball v16, Walmart take 1 | Theatrical O, eyes shut, yawn mouth |
| H | **Picked by one number.** The best correlation take had a yawn mouth; whisper-only pick missed a stuck mouth | Basketball V1 v15 | Wrong take shipped |
| I | **Stretched/boosted words, words moved off the reference clock** | G-Wagon, basketball v6 | Robotic voice, wrong beats |
| J | **WAN piece too long or across a turn/push-in.** It turns the head or zooms in, then snaps back at the splice | Basketball v13/v16 (push-in), v17 | Zoom jump, face out of frame |
| L | **Speaker absent or turned away in the end image / tiny face.** WAN walks the speaker out of frame and turns the head while the voice plays (walking-mother video v2, Dec 20: face found in 44% of frames, corr -0.14, lag -0.30 s) | walking-mother video v2 | Voice plays over a mouth nobody can see |
| M | **No pre-submit image gate.** Start/end stills went to WAN without checking face size, direction, mouth state or presence | walking-mother video v2 | Credits spent on takes that could never pass |
| N | **Judged by a 6 fps contact sheet only; the final file was never scored** | walking-mother video v2 | "Lip sync done" was reported without a measurement |
| K | **No checker for small faces.** lipsync.py and mouthopen.py found 0 faces in wide shots, so we judged by eye or not at all | Every wide multi-person shot | Failures reached the user |

## 2. The method (do all of it, every time)

1. **Speaker map first.** Whisper the reference with word times. Then look at 8 fps mouth crops of EVERY person, so you know who says each word. A word nobody on screen mouths is a song lyric or off-camera; it needs no lips (bulldog: "Awww, no!" at 3.1 s was the song).
2. **Clean voice for WAN, never the mix.** Use the demucs vocals stem. Remove song partials with the STFT excess mask (keep > 1.6x the 0.8 s time median, close/open/dilate, gaussian 1). Zero everything outside the speaker's own line (20-60 ms fades). Look at the spectrogram: no flat horizontal lines may remain. Whisper must hear every word. This track only DRIVES WAN; the final video keeps the reference's own audio at 0 ms (WAN keeps the audio at 0 ms offset).
3. **Whole-frame WAN piece, spliced as whole frames.** wan2_7, 720p, 9:16, duration = the line plus about 0.3 s before and after (2 s minimum).
   - start_image = our render frame just before the line; end_image = the first CALM frame after it.
   - Both images need closed or near-closed lips, the face visible, and no motion blur or pan. Take them from the 1080p final for sharpness.
   - audio_references = the clean voice slice cut to the same window.
   - No mouth pasting. No Genjutsu for speech.
4. **Prompt template (order matters):**
   - camera line ("locked in the same position and zoom as the start image, no zoom, no pan");
   - the cast and everything that must not change;
   - "ONLY <speaker> speaks, the voice in the audio is his";
   - the exact words and the word times IN PIECE TIME;
   - mouth shapes per word, small-to-medium openings, "never a held O, never a wide yawn or grin";
   - silent beats before and after with "lips fully closed", and the end pose "exactly like the end image";
   - "his face, mouth and chin stay visible";
   - every other person "lips closed the whole time";
   - the props that must not move.
   - Never write intensity words (squint, shout, eyes wide); describe the real, small size of the expression.
5. **Three takes.** Small faces fail often. Check every take has its start_image, end_image and audio_references before you submit (a take without them is wasted credits).
6. **Score every take with `tools/video_qa/lipcheck.py`** (tracks ONE face through a close crop; works on 40-80 px faces in wide shots):
   ```
   python3 tools/video_qa/lipcheck.py TAKE.mp4 --face X,Y --t0 T --audio voice_slice.wav --out take1
   ```
   Pass: corr >= 0.45, lag -0.20..+0.06 s (lips may lead slightly), act_si/act_sp < 0.6 (no ghost talk), open_sp > 1.3x open_si.
   Then LOOK at take1_strip.jpg: the mouth must change shape on every word and be closed in the silences. The numbers alone do not pick the take (failure H).
   Also run it on the reference, to see what the real person did. The reference can itself be weak, as the bulldog reel's cop was after 2.1 s.
7. **Splice check.**
   - Frame difference at both seams must be no bigger than normal motion; if the end frame was missed, ECC-ramp the last 10 frames.
   - Measure the brightness of the WAN piece against the render.
   - Make sure the props (pistols, products) did not change inside the piece.
   - Then re-run lipcheck on the FINAL file with the final audio.
8. **Upscale.** Assemble the affected take at 720p (the render frames upscaled to 720), Topaz to 1080p, and splice it in by frame range. Never downscale the WAN piece to 480p first.

## 3. Animal sounds (barks, meows) on screen
- The reel's own bark can be in the audio while our animal sits still. Find it the same way as speech: a broad burst with falling harmonics in the vocals stem, plus a head jerk or open mouth in the reference frames. Whisper may write it as a word (bulldog: "Awww"), and Higgsfield video analysis said "no dog sounds". Trust the user's ear and ask WHEN.
- NEVER put a person's words and an animal's sound in the SAME WAN piece. The animal is usually the biggest face in frame, and WAN gives it part of the speech: in 6 of 6 takes the dog mouthed the trooper's words (or panted) before its bark.
- Do it as two pieces:
  - the speech piece ends after the last word, on a frame where the lips are closed;
  - the animal piece starts there, and its audio holds ONLY the animal sound.
- When the window is shorter than WAN's 2 s minimum, slow that audio to fit 2 s (rubberband, pitch kept), render, then speed the picture back to real time (setpts + minterpolate). Bulldog: 1.5 s at 0.75 speed, three takes:
  - one over-threw the whole body;
  - one barely opened the mouth;
  - one matched the reel's head jerk.
- Prompt the animal with only the head moving ("body, arms and props stay still") and "the troopers never speak".

## 4. Decision tree

- Is the speaker's face visible while they speak? No: the voice is off-camera, so no lips are needed. Yes: steps 1-8.
- Does the reference audio separate cleanly (no sung notes under the words)? Yes: use the reference voice. No: WAN native voice, or a TTS take of the character, run through the same lip pass. Pick the voice first (voice-study.md), then make the lips from it.
- Is the line longer than about 5 s, or does it span a big head turn or pose change? Then split it at a silence into two pieces, each with calm start/end frames.

## 5. Worked case: BARKFLEX bulldog trooper (Dec 19)
- Problem: the reel's reference audio was kept, but Genjutsu's trooper never opened his mouth (open 0.01-0.03 while speaking).
- Speaker map: the front male trooper says "Sir, let me see your license and registration, please" (0.80-3.12 s). "Awww, no!" at 3.1 s is the song (nobody mouths it). The laughs from 4.7 s were already copied by Genjutsu.
- Voice for WAN: demucs vocals, excess mask (removed the held sung note at about 520/1000 Hz), line window only, 3.0 s slice from 0.5 s.
- WAN 2.7 720p 3 s, start = final frame 12, end = final frame 84, 3 takes:
  - take 1 d61c1989: FAIL. Mouth opened in the silence before "Sir" and held a toothy grin after "please" (corr 0.39).
  - take 2 81c8a5f6: numbers PASS (0.50) but the strip showed the mouth open 0.3 s before the first word. Rejected by eye.
  - take 3 adf4c77f: PASS and picked. Closed before, opens on "Sir", moves on every word, closes into a small smile (corr 0.48, lag 0.00).
- The reel's own cop scored corr 0.32: his face tips under the hat after 2.1 s. Our fix moves the lips on more words than the reference.
- Spliced into frames 12-83 with the colour/sharpness match and eased offsets. On the final shot, with the reel audio: corr 0.51, lag +0.04 s, no ghost talk.
- Mistake to avoid: one batch item went out with no medias (text-to-video, wasted). Check every item's medias before submitting.
- Bark (Dec 19, user: "the dog bark needs to be replicated"): the reel's bulldog barks at 3.30-3.42 s (and 3.52-3.66 s), with the head jerking up and back.
  - 4 s cop+bark pieces (6afac55f, 2040f7b4, e8dc09a5) and 2 s please+bark pieces (d1184efe, 642b9433, eed936ef) all had the dog mouthing or panting during speech.
  - The fix: the cop piece kept up to frame 71, then a bark-only piece from frame 72 (3.0 s) to 108 (4.5 s), audio slowed 0.75 to 2 s. Picked take c749c11f, sped back 1.333x. Seams 3.8 and 4.7.
  - Topaz f36dd676. File ..._FINAL_1080p_v3_bark.mp4.

## 6. Two-week audit (Dec 6 - Dec 20) and the new gate (Dec 20)
- Of the 25+ talking shots in that period, every failure the user reported maps to rows A-N. The repeat offenders were A (no lip pass), C (pasted mouths), D (wrong audio in audio_references), E/L (bad start/end images), and K/M/N (no check before or after).
- New rules: the `lipsync-check` agent (`.claude/agents/lipsync-check.md`) runs BEFORE every lip generation (lipgate.py on both images, audio, blocking, prompt) and AFTER every take (lipcheck.py on a tracked face + strip + final file re-score). No lip take is shown to the user without its numbers.
- walking-mother video v3 (Dec 20): v2's WAN end image had no mother, her face was ~6% of the frame width and turned away. Rebuilt: mother big (face about 20% of width, fully inside) and facing the camera in both images, same approved cloned voice (Seed Audio 1.5 clone, tempo 1.15) as audio_references, 3 takes, scored with lipcheck.

## ROOT CAUSE O (Dec 20, walking-mother video v6): the lips said the first word, then stopped
- Symptom (user): after "Nobody" her mouth did not move; it did not look like a real line.
- Measured causes (all three were in the take, none showed in the single correlation number):
  1. END IMAGE MOUTH CLOSED AND FACE TILTED DOWN: WAN converges to the end image's mouth, so the lips relax toward closed long before the last word. Fix: edit the end still so the mouth is OPEN MID-WORD with the face level (nano_banana_2 "change ONLY her mouth ... lips parted mid-speech"), same face and framing.
  2. OCCLUSION: WAN walked her lower than the render and the boy's head hid her mouth for ~0.3 s. Check the REFERENCE: if it hides her too, that is faithful; if not, the prompt must keep her face above his head.
  3. PROMPT without a continuous-speech demand: write "talks CONTINUOUSLY for the whole clip with no pause, lips keep moving on every syllable from the first frame to the last, never stopping after the first word" plus a per-syllable open/close line.
- New gate: `python3 tools/video_qa/mouthcover.py VIDEO AUDIO [--face top|largest] [--allow-hidden A-B]`. It splits the speech into 0.30 s windows and FAILS if any window has the mouth hidden (visible < 0.6) or frozen (openness range < 0.03). Run it on EVERY talking take and on the FINAL file; list any --allow-hidden range only after checking the reference shows the same occlusion. A take that fails is regenerated, never delivered. walking-mother video v6 take Q2 failed it (dead 0.13, 0.67, 0.80 s); v7 take R4 passes (4 takes, only one passed).
