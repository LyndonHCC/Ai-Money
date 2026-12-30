# Two eliass.wood reels remade (Dec 27): Marcus + the new vitiligo character, 2 videos each = 4 videos
STATUS (Dec 27): ALL 4 DELIVERED (final/): Marcus A and B, Timothy A and B. Timothy A mom lips 4a5e49c3 (frames 80-139), Topaz 727add9a; B Topaz 8b7b15c6.
User: "same exact concepts", swap their lamps for ours. Story concept (B) = the CROSS lamp (user, Dec 27). New character = option 1 (characters/vitiligo-lamp-guy/anchor_porch.png, job 24fe9846-6b9a-4f3d-bcf0-123fdc9d5bb9); no name given yet.

## A "What everyone sees / What no one sees" (references/A, 588 frames @30, cuts 208/238/271/301/354/390/423/466/507/543; frame rate is variable, resample to 30 first)
T1 0-208 one take: boy pulls the lamp off the table, it smashes, pan to mom, pan back to the seller's hurt face | figure dipped in blue resin (gloves) | pour (gloves) | painting figure (gloves) | wipes tears on the stool | DROP 354 = 11.8 s: lamp, close, porch lamp, woman holding lamp, 2 more lamps.
Mom's line (her own recording): "Oh, it's okay sweetie. Nobody wants those ugly (?) lamps anyway." words 2.96-5.56 s; one word unclear.
Captions: What everyone sees 🥲❤️ | What no one sees 🥲❤️ | Be honest guys, should I quit? 🙏 | Comment "LAMP" if you want one 🙏. Hero lamp = Open Arms (falls, is made, first lit).

## B "everyone walks right past the table" (references/B, 495 frames @30, cuts 90/144/196/241/290/341/398/450)
Walk-bys at the table | packing at night | chisel | paint figure | pour | figure lowered in | DROP 341 = 11.4 s: lamp, second lamp, walks to camera with the lamp. Song is already "Ordinary".
Captions: everyone walks right past the table...💔 | But look a little closer...😔 | There's a whole story inside✨ | Be honest... would you have stopped? ❤️

## Picture ids
Marcus: 1 beb79050-5985-4d52-8e1a-bd205a0134e7, 2 350b608e-9ef9-4ea2-81ce-522ea792f709, 3 814bbcfd-b5b0-4454-a27d-71c076cf90d5, 4 4c1964a7-8815-4408-bbf5-897fa284d828, 5 2848a320-1b10-4da7-94b2-5f7a446fb4f9, 6 354f6093-334d-4869-a1d6-9678c5389dce
New character: 1 d0edfefe-18ff-4a52-87e2-3fcad7de4b7d, 2 2bea1966-3780-424c-b942-2b8f06d0453e, 3 185c4a99-2089-4e37-af39-21e7644a9a7f, 4 25d23707-2114-42b2-b4a3-badc7df0c7b3, 5 8ec6d6b0-5d6f-434d-bd73-40875bfeee1a, 6 7fbe4f26-7862-447a-83a8-72bb2e24a100
Lamp photos: cross f7c071a4-5784-4013-8ffe-db86582c3f41, open arms e35f4508-3009-48d6-833e-3add699bec12, rescue 23152747-5fc7-4f39-8034-56948d4eb039. No apron: it hides the shirt words.

## HOW IT WAS MADE (Dec 27)
- Character 2 is named TIMOTHY (user). `scripts/build.py m|t A|B [lip]` joins the takes, Topaz 1080p, `scripts/fin.py` adds lamps, captions and sound.
- Drop at frame 314, then the first 10 frames are cut (the song file starts with 0.3 s of silence): 466 frames, bass 10.16 s = first lamp 10.13 s. Song file ends at 15.96 s, so the whole video must fit in it.
- Mom's line = the reference's OWN voice ("Oh, it's okay, sweetie. Nobody wants those ugly lamps anyway."), song removed by subtracting reference B (same recording) from reference A (`scripts/cancel.py`). Demucs cannot do it.
- Mom's lips = WAN 2.7 2 s piece with that voice, render frames 75-134. Genjutsu kept her mouth shut.
- Genjutsu drops the gold shirt words on small figures unless the prompt says LARGE GOLD BLOCK LETTERS on three lines, "never plain black".
- The Genjutsu paint shot with the cross figure was flagged; WAN 2.7 from the still worked.
- Timothy's mallet only appears at frame 25 of tb3: use frames 28-74. Hits: Marcus 8,18,27,36,45, Timothy 8,17,27,36.
- Lip take used for Marcus A: 34583ccb. Topaz 82132f83 (A), 370f3ce4 (B). Timothy B is uploaded for Topaz as media 6e43ee2c.
- Marcus B v2 (Dec 28, user): last scene (Marcus walks up with the lamp, from 13.43 s) now says Comment “Lamp” if you want one 🙏 (caption b5). Everything else and the sound unchanged. CURRENT: final/Look_a_little_closer_Marcus_1080p_v2.mp4.
