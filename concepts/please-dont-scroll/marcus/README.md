# "Please don't scroll" with Marcus (Dec 26): two remakes, waiting for approval
RULE (user): anywhere the reference says "black / Black family", ours says "Christian". User states a McDonald's advertisement: Marcus wears the same McDonald's cap and shirt as the reference.

| video | reference | line (Marcus' clone 1557b30f, text2speech_v2) |
|---|---|---|
| Mopping selfie | @kindredlamps DhJbE82sQa_, 14.93 s, cuts 4.82 5.73 6.75 7.82 8.87 10.58 11.53 12.47 13.67 | "Christian family, please don't scroll. I just want to show you my lamps." reference words 0.0-4.3 s |
| Garage crouch | @faithwoodcarvings DY2L-9RKZZN, 14.03 s, cuts 2.97 3.87 4.73 5.57 6.37 7.1 7.93 8.77 10.1 11.1 12.03 12.97 | "Please don't scroll, I just wanted to show you my lamps. All I need you to do is just watch this video and interact with it. If you can find it in your heart to give me a share, I would really appreciate it." 0-10 s, first sentence on camera |

Voices: Mopping 1 = a32d8c84 (184 Hz, 4.2 s), 2 = f1dd6788 (206 Hz, 5.5 s); Garage 1 = fde44a76 (170 Hz, 11.4 s), 2 = e4eb986d (191 Hz, 12.3 s). All words exact by whisper.
Stills: garage start 1bb8cf71-1e49-4c1e-b2bc-88f1f6a230c6, end db12d8ff-cf51-425d-b76c-e57f42ef06f0. Mopping start 9871bfe1-b18a-4eb1-a5d7-da1cb35c64c6 (McDonald's uniform + arches on the hat). APPROVED voices: Mopping 1 and Garage 1. Keep the caption off the hat and shirt emblems (between chin and chest).
Drivers uploaded: mopping 7838a406-49e6-4cf8-89f3-50ac850237ad (4.8 s), garage 9f09a028-1f62-4deb-afb2-6e7c1d16d248 (2.95 s); captions still on both, clean before driving.

LESSON: Instagram downloads through Apify can be VIDEO ONLY (separate `audioUrl`). Check for an audio stream before saying a reel has no speech.

## DELIVERED (Dec 26): final/Mopping_Marcus_1080p.mp4 (428 frames) and final/Garage_Marcus_1080p.mp4 (473 frames)
- Captions cleaned with FLUX: 8facfd02-4901-4116-973b-490511e5610d, ee490683-05d0-4bad-81bb-2bc46d54cfb9 (used as motion drivers).
- Openings Genjutsu flash 720p: mopping 9a0d6361-e186-4a47-b470-ac50aec4190c (134311a7 had a jump at 138), garage d18591d7-2047-4973-a13e-c1daf0a6c9a0 (ffe1d423 fine too). Topaz 2bbd1d94 / afd17952. Lips sync_so on a face crop put back whole: 925cfcb8 (crop 900 at 180,180), 78cc66d9 (crop 480 at 430,680, enlarged to 960).
- Song "Ordinary" (drop at 10.47 s of the full file) lands on the first lamp: frame 266 / 342. Clips are 2 beats. mix.py, assemble.sh, captions/mk.py rebuild both from marcus/takes.
- Traps: minterpolate smears fast hands (sanding, mallet): duplicate frames instead. Switch captions by frame number (n), with -framerate 30 on the PNG inputs, never by time. The church-table "mix" clip has a light stirring hand: do not use it for Marcus.
- Cost about 85 credits for both.
