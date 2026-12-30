# Marcus version of "Nobody stopped" (user, Dec 26)
Same shots, Bethlehem lamp, captions, song, sounds and cuts as Michelle v3. Drivers: booth 315f727c, pack 1fd52aef, pour c1409b1f, sand 1a030019, paint 0e1b8f1e. Prompts = Michelle's with the boy words.
Pictures (nano_banana_2 swaps of Michelle's stills, face from c6baf408): 1 82a41e1d-6031-43b4-9358-694ad44f7360, 2 85ccce64-7b0f-40b9-b729-fc1b2f9ae06f, 3 9f81bcd3-81c7-4e46-a014-77d0f0b77203, 4 1c336c45-622e-49c6-a047-e8627670d15b, 5 28438eb8-8946-43f0-ba8f-e24de607dc31, 6 7692e5d1-5353-4578-9eab-3c4a09c8bb83. Saw = existing clip, v9 frames 105-130.
c6baf408 (bandsaw still) has a shaved line in the hair: always remove it.
Takes (Genjutsu flash 480p, all right first try): booth b5dcb1e0 (from frame 24; other try 5eab1f77), pack 7795fedb (other 1f566f0d), paint a1c6d7da, pour 48e19812, sand 74c58f9e. Topaz ebfa1a6d. Final: ../final/Nobody_stopped_Marcus_1080p.mp4 (411 frames, -14 LUFS), same m1.wav as Michelle v3.
Lesson: smooth.py's in-between frames show a double image on fast hand/prop swings. Run `smooth.py 93 98 127` (skip those source frames) and look at every swing.
Known: the scene inside the held lamp blurs for about 0.25 s while he swings it onto the table (frames 94-101), as in Michelle's.
## v2 (user, Dec 26): different lamps in the showcase
Ending = Walk on Water (on the beat drop), cross lamp, Garden Prayer instead of Bethlehem, Rescue at Sea, Open Arms. Clips in `showcase/`: Walk on Water + Garden from day-counter-garage/source_garage_no_caption.mp4 (frames 186-208, 209-230, slowed), cross from the caption-free upscale 38fb0afd (frames 214-243). No credits. Everything else as v1. The lamp he works on is still Bethlehem.
