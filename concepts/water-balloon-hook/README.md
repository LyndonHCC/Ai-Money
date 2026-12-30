# WATER BALLOON HOOK, "Look what happened yesterday" (user, Dec 27)
Reference @celin_ewatson 20.4 s, 30 fps, cuts 126 / 177 / 231 / 282 / 330 (first lamp) / 384 / 438 / 492 (end card, dropped). Hook 0-126: passenger lifts a red water balloon in a car, throws it (balloon leaves the hand ~47, hits ~54), the seller is soaked, the passenger laughs.
Captions: "Look what happened yesterday...", "I've been making them for over 3 years...", "But all I get is hate...", "Please be honest, are they that awful?" (`captions/mk.py`).
## Timothy: STATUS pictures sent, waiting for the user's yes
Outside a red-brick Black Baptist church (New Hope Baptist Church, members in Sunday best). The thrower is a Black teen on purpose: a white teen throwing at a Black man at a Black church reads as a hate attack.
Pictures: 1 956a9a1c-1c9e-4cf5-a8ea-a463779066f9, 2 af84c130-da6f-4733-9645-d22b0b3cefae, 3 91ed8c2d-996f-4306-92d5-d6f7e24cfb04. Reference frames ff52c41c / 8bf9378d / decc1592.
Plan: only the hook is rendered (driver = reference frames 0-126). Rest = frames of `mess-vs-masterpiece/timothy/` (carve 126-180, pour 227-284, dip 44-126, paint 180-227, ranch, organ, window). Song intro before the drop is only 10.2 s, so hook 126 + four clips = 304 frames max.

## DELIVERED (Dec 27): timothy/Water_balloon_Timothy_1080p.mp4 (464 frames, 15.5 s, -14.0 LUFS, drop and first lamp at 10.13 s)
Picture 1 dried off: 29eea280-176e-4ed6-b003-f02af5428afc. Driver ceecaecc-527d-4c91-a11f-e868fdc90181. Hook = Genjutsu flash 720p 5a020521-6fae-4617-91bd-bcc8deddd48e, Topaz b9515418-7438-48a2-a761-395ccd5480d8. Rejected 2ed7ef7d: a pink hand-like smudge inside the splash for 6 frames. LESSON: zoom on every frame of a splash before sending, contact sheets hide it.
Cuts: hook 116, carve 47, pour 47, dip 47, paint 47, lamps 49/49/62. No splash sound (user rule). ch.mp4 in fin.py = the sharpened caption-free join of mess-vs-masterpiece.
## v2 (Dec 27): the thrower's LINE was missing (user caught it)
Reference line under the song: "Nobody wants your ugly lamps, man!" 1.04-2.9 s + a laugh 3.2-3.6 s, loud mocking young man, about 340 Hz, his mouth is out of frame. Ours: seed_audio_1_5 with the reference line as audio_references (media fbe237f6-f67c-41bb-a347-ba8496ecce24), take 6e029fc6-17c5-4706-855e-9ef5d0729e8f, placed at 1.04 s, song dipped to 0.5 until the hook ends.
LESSON: run whisper on the demucs vocals of EVERY reference before building, also when it looks like song only.
## v3: thrower's lips fixed (Dec 27, user: "you didn't follow the reference as far as lip syncing the character that throws the balloon")
Genjutsu copied the reference's turned-away kid, so nobody saw him speak. Fix: opening = two WAN 2.7 720p pieces with OUR line as audio_references.
1. Frames 0-53: 77a96b1d-59cb-4bd8-984c-b89f739bc3e6 (4 s, picture 29eea280 to 91ed8c2d, line media b5d5ec55-6286-44b4-9586-ed1bfb784197 at 1.04 s, "his nose, lips and chin stay visible").
2. WAN kept the balloon WHOLE after the hit in both takes. So: frame 54 edited to "balloon just popped, clear water" with gpt_image_2_6 (6efa4b58-9df7-46ad-827b-6abb8510b370; it keeps the frame exactly, nano_banana_2 moved the car roof), then WAN 3 s from that picture with the rest of the line: 2b4a8586-4660-4556-ab5e-f51b920cbb6d, 62 frames. Colour matched with a 3x4 fit on the still parts of the seam frame.
Joined, Topaz 967ab40d-86ee-453f-8a25-95f40cc5850f. -14.1 LUFS, 15.5 s.
RULE: anyone who says a line in our videos must have a visible mouth that shapes it, side characters included. For a burst, give WAN a start picture where the thing is already broken.
