# CHARACTER + VOICE: "MARCUS MOM" (LOCKED Dec 20)
- Voice (Higgsfield cloned voice, USE THIS EVERYWHERE this mother speaks): name "Marcus Mom (reference clone)", voice_id `be1d0084-5a0a-4dba-8a9f-bce7a1e3be5b`, voice_type `element`. Use with generate_audio (seed_audio or text2speech_v2) via voice_type "element" + voice_id, or voice_change.
- Source: reference mother's clean stem (reference_stem_3s.wav, 3.3 s) repeated 4x to 15.7 s (voice_clone_source.mp3, media 918d9e35-176d-4da5-9a27-ff1968ba6851). Tone: flat, dry, unimpressed, everyday (Black mother, mid-30s-40s).
- Look: hijab (mauve) + long mauve abaya, black shoulder bag. Video recipe: Genjutsu flash 1080p reference-motion render + ONE short WAN 2.7 piece for the talking stretch (see CLAUDE.md v5 notes).

## HOW TO GENERATE HER LINES (tested Dec 20)
- BEST: `generate_audio` model `text2speech_v2`, variant `minimax`, voice_type `element`, voice_id `be1d0084-5a0a-4dba-8a9f-bce7a1e3be5b`, plain text prompt (no tags). Line "Nobody wants those stupid Christian lamps, Marcus." came out with the exact words, median f0 211 Hz (reference mother 211 Hz) and word times within ~0.1 s of the reference (file in this folder). Job 3f65e0a9.
- seed_audio with this voice BLEEDS the reference's own words ("black culture lamp") and mangles text: do not use. ElevenLabs variant followed words but swapped "lamps" for "lance"/"markets" and sat at ~190 Hz.
- ALWAYS verify a new line: faster-whisper words + pyin f0 vs the reference stem (reference_stem_3s.wav).
