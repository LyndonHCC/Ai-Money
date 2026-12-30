# video_qa: measure a reference and check a render

Setup once: `tools/video_qa/setup.sh` (and on a fresh Linux box `apt-get install -y libegl1 libgles2`).

| Tool | Use |
|---|---|
| `frames.py VIDEO OUT --fps 10` | timestamped frames and sheets; use `--fps 20 --start S --end E` on fast moves, `--crop x,y,w,h` to zoom on a face |
| `pose.py VIDEO` | approach speed, steps/s, lean, arm heights, smile / laugh / eye timeline |
| `cuts.py VIDEO` | hard cuts, re-compositions, background changes |
| `compare.py REF RENDER OUT.png` | reference row over render row on one timeline |
| `lipcheck.py VIDEO --face X,Y --t0 T --audio VOICE.wav` | lip check for ONE chosen face, including 40-80 px faces in wide multi-person shots (lipsync.py finds none there): tracks the face through a close upscaled crop, scores mouth opening vs the clean voice (corr, lag, ghost talk, open in speech vs silence) and writes a mouth strip with dB per frame. Run it on the reference, every WAN take and the final. See library/reference-study/lipsync-study.md |
| `lipsync.py VIDEO [--ref REF]` | speech check: lip motion vs voice offset (overall and per word), frozen mouth, talking in silence, held shapes in pauses, emotion per word vs the reference. PASS/FAIL. Run it on every speech take and on the final file |
| `qa.py REF RENDER OUTDIR` | all of the above with flags (speed, approach timing, smile timing, cuts, background) |

Walking is about 2 steps/s, jogging 2.6 to 3.4, running 3.4 and above. The tracker can miss frames when the person is small or covered, so always also look at the sheets.

Lip-sync limits (lipsync.py): lips at most 45 ms behind the voice overall and 80 ms on any word; lips leading by up to about 0.2 s is natural (people shape w, m, b, oo before the sound). Tested Dec 3 on the approved G-Wagon countdown (WAN f81f9170: PASS) and on three broken copies of it (voice 0.3 s late, voice 0.2 s early, frozen face: all FAIL). It tracks lip SHAPE change (gap, width, rounding), not only how far the mouth opens, because "two" closes and rounds the lips. Faces that are small or turned away weaken it, so always look at a mouth-crop strip too.

| More tools | Use |
|---|---|
| `lipgate.py START.png END.png` | before a lip pass: is the speaker's face there, big enough and turned to the camera |
| `mouthcover.py VIDEO AUDIO` | after a lip pass: does the mouth keep moving through every part of the line |
| `lipstuck.py` | stuck mouth, open mouth in pauses, missing b/p/m closures in fast speech |
| `mouthopen.py VIDEO OUT.npy` | mouth opening per frame |
| `ref_metrics.py VIDEO OUTDIR` | cuts, motion, look, loudness and speech of any clip |
| `voice_metrics.py VIDEO --out x.json` | pitch, melody, breath, pace and room of a voice |
| `char_sounds.py`, `sound_mix.py` | pull out and place character sounds, compare a mix with the reference |
