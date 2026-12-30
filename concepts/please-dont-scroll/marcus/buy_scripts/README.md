# Marcus "buy the lamp" scripts (user, Dec 28: sell the lamp instead of asking for a share). Shown as text, waiting for the pick.
1 (recommended, takes 1-2.mp3): Please don't scroll, I just wanted to show you my lamps. I cut the wood, I paint Jesus, and I pour every single one by hand. If you've got a spot in your home for Him, tap the link and take one home.
2 (3-4.mp3): You know somebody who's been praying really hard? Give them one of my lamps. I make each one by hand, so when they turn it on at night, they'll remember Jesus is right there with them. Tap the link and pick theirs.
3 (5-6.mp3): If you love Jesus, please don't walk past my lamps. A lot of people tell me they're beautiful, but then they just keep going. If you really like one, don't just like the video. Tap the link and order yours. It would mean everything to me.
Captions for 1: Christians please stay to see my Jesus lamps…✝️ / I make every one by hand…🙏 / Got a spot for Him in your home? / Tap the link to get yours
The user wants the SCRIPT as text first, then the voice, then the video. Voice = Marcus clone 1557b30f, text2speech_v2 minimax.

## USER'S PICK (Dec 28)
"Please don't scroll, I just wanted to show you my lamps. I work on these daily but still have no sales. If you could help me by taking just one home, it would mean the world to me."
Told the user the store already has orders, so "no sales" is not accurate (safer: "I barely get any sales"). They sent back the "no sales" wording; both recorded, waiting for the voice pick.
Voice 1 = 45745be2-c264-4363-a4f5-4212247e785f (11.6 s, "lamps" ends 3.22 s), 2 = 26b90599-7e53-4bee-a073-8e8f9c8bc0ac (14.3 s, 195 Hz, closest pitch), 3 = 4aa6cd59-6d1a-4a42-b06c-0cd7b20c5a18 (11.1 s, "barely").

## VOICE REDO (user: "use the Marcus voice from our video")
The three samples above were REJECTED: made with the flat minimax setting. The approved Garage voice 1 was text2speech_v2 variant ELEVENLABS on clone 1557b30f with "[sincere, emotional, a little nervous, talking to his phone]" in front of the line. ALWAYS use that recipe for Marcus (likeness to the video voice 0.89-0.94 instead of 0.80-0.84).
New 1 = af437ef3-5c09-49c7-b84a-471b679161d8 (9.3 s, likeness 0.937, "lamps" ends 2.62 s), New 2 = 6c866864-df3c-4a9f-a0bb-dc814547c267 (8.8 s, deeper 148 Hz, "lamps" ends 2.14 s). Wording: the user's "still have no sales".

## DELIVERED (Dec 28): ../../final/Garage_Marcus_BUY_1080p.mp4 (user picked New Marcus 1 and these captions)
Same shots, cuts, lamps and song as Garage_Marcus v2; only the voice, the lips of the opening and captions 2-4 changed. Lips: sync_so c6b1ec05-5327-4cb3-9c55-66673c2c9cdb on the 480 px face crop (430,680) of GT.mp4, audio cut to the first sentence. Captions: captions/mk_buy.py. Build: mix.py, assemble_buy.sh. 473 frames, -14.0 LUFS, drop on the first lamp (frame 342). Only one paid render (the lips).
The same voice line can be put on the Timothy version by redoing his lips and voice.

## v2 (user, Dec 28): last caption is now: Comment “Lamp” to get one (instead of Tap the link). File ../../final/Garage_Marcus_BUY_1080p_v2.mp4. Use this comment call to action on lamp videos unless told otherwise.

## v3 (user, Dec 28): second caption = I work on these daily / but I get no sales…💔 (matches what he says). File ../../final/Garage_Marcus_BUY_1080p_v3.mp4 = the current version.
