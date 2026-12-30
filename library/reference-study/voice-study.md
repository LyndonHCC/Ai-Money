# Voice study (round 2 of the reference training, Dec 17)

> Rights: keep a real person's recorded voice, or clone it, only with permission to use it (CLAUDE.md section 2). Otherwise cast an original voice and skip the steps that reuse the reference's audio.

The question from the user: many voice lines were called "AI slop", "robotic", "whispering" or "not the character". What exactly was wrong, how do our voices differ from the real people in the references, and how do we get realistic human voices every time?

Material: every version the user corrected and every version that was accepted, plus the references with speech. In total 52 clips. They were measured with `tools/video_qa/voice_metrics.py`, which separates the voice from music and foley with demucs, gets word times from whisper, and measures pitch, melody, breath, pacing, room and floor inside the spoken words.

Limit: I cannot hear. The numbers show the measurable gaps. The user's ear remains the final judge (see "Audition" below).

## 1. What the user corrected (in order)

| Video | User's words | What was actually wrong |
|---|---|---|
| G-Wagon 3-2-1 (Dec 2) | "looks horrible" | Words stretched and boosted to steer the lips; the voice was dubbed over another model's mouth; theatrical held "oo" |
| Suit-cat (Dec 3) | "directly replicate the voices" | WAN voices were brighter and cleaner than phone audio (centroid 1.7-2.1 kHz vs 1.3-1.7) |
| Walmart 3-2-1 v1 (Dec 7) | voices must be exactly the reference's; cut at "two"/"one" | New voices (correlation 0.04 with the reference), speech split into pieces, dead silence between words, a frozen grin |
| Lights-off projector v1 (Dec 13) | "AI slop / stereotyped" | Monotone TTS (pitch range 2.9 semitones vs the reference's 15.5) |
| Lights-off v2 | "garbled/robotic, not the characters" | voice_change of the reference invented words |
| Lights-off v6 | "whispering, tonality not like the reference, the turn doesn't match" | No-punctuation "rapid" reads came out breathy; lines were moved off the reference clock |
| Lights-off v7 | "'Yeah I'm fine' sounds feminine" | A woman's reference line was converted into a male voice: her delivery survived |
| Lights-off v9-v10 | "still robotic, not a real conversation" | Single-line TTS chunks were stitched together; no room |
| Lights-off v11 | "the boy's voice changes, same with the man" | One multi-speaker take switched register between turns (130 Hz vs 340 Hz) |
| Lights-off v13 | "the man sounds like a whisper; give them real African American voices" | A "[low voice]" tag made a real whisper (voiced share 0.37, breath ratio 0.40) |
| Lights-off v14 | (user picked from an audition) | **Accepted:** Seed Audio 1.5 Andre/Kayla with a voice_style that names age, ethnicity and accent |
| Lights-off v18 / v20 | "remove the white noise"; "girlfriend too fast" | Synthetic room-tone hiss; the off-camera voice was squeezed about 30 % faster than the reference |
| Oh my Lord v1 (Dec 14) | rejected the ElevenLabs line | TTS turned a breathy half-scream (reference voiced 0.20, breath 0.35) into a clean sung tone (voiced 0.80) |
| Let's hoop v3 (Dec 14) | "should sound like the kick-off line" | WAN device voice at ~430 Hz, not the reference's baritone announcer |
| No more PS5 v1-v3 (Dec 15) | "say it like the last video / exactly like the reference" | New voice instead of the approved take; I called a reference "song only" when the mom's line was under the song |
| Dad "Oh no!" (Dec 14) | "do it properly" | Adult man at 383-396 Hz; real men in the references speak at 104-226 Hz |
| Petco 3-2-1 (Dec 16) | "not natural, take the reference voice" | WAN voices at 396 Hz with half the melody of the reference (6.7 vs 15.1 semitones) |
| Coca-Cola factory 3-2-1 (Dec 16) | v1 robotic, v3 "did not look or sound real" | v1 437 Hz, v3 322-367 Hz with 41 dB of dead silence; **accepted:** the v2 WAN native voice (368 Hz, range 9.3) |
| Frost Target (Dec 16) | pasted lips "glitching", lips moving in silence | A mouth from one model pasted onto another; mouthing after the last word |
| Truck laugh (Dec 17) | laugh does not fit the dad | Library laugh at 442 Hz, WAN laughs at 430-530 Hz for a big man in his 40s |

## 2. The measured gaps (references vs ours)

1. **Wrong voice register for the character.** This is the biggest and most repeated gap.
   - Our generated voices sit much higher than the real people in the same role.

   | Role | Real person in the reference | Ours |
   |---|---|---|
   | Kid "Mom, what are you doing?" | 385 Hz | 505-569 Hz, about 6 semitones higher (sounds like a cartoon or a much younger child) |
   | Adult men shouting | 104-226 Hz | 383-442 Hz ("Oh no!", laughs) |
   | Excited women counting down | 277-387 Hz | 396-437 Hz on rejected takes |

   - The models drift up whenever the prompt says excited, shouting, panicked or whiny.
2. **Too clean, too perfect.**
   - Whisper understands our voices better than the real ones (confidence -0.3 vs -0.6). Real people slur, swallow syllables, laugh into words and breathe.
   - Real exclamations are mostly AIR: "Oh my Lord!" is 20 % voiced in the reference and 80 % in the TTS version.
   - Our voices carry slightly less air and room (breath ratio 0.17 vs 0.21).
3. **Dead air and a dry booth.**
   - Between words, the references stay only 10-19 dB under the speech (room, crowd, phone hiss of the real place).
   - Rejected takes sat 26 dB under on average. Five of our files had DIGITAL silence (the floor-gap measure read 166 dB).
   - A voice that drops into nothing between words is the strongest "studio / AI" cue. The sound rule (scene sound, -14 LUFS) now fixes the floor.
4. **Melody too flat on TTS sentences, too wild on shouted ones.**
   - The real lights-off question moves over 15.5 semitones; the first TTS version moved 2.9 (monotone).
   - Real countdown chants are narrow (3.8 semitones). A sentence a person really says has 7-15 semitones of melody.
5. **Pace.**
   - Rejected takes talked at about 5 syllables/s inside phrases; references at about 2.7. Real lines in these reels are short bursts with natural holds.
   - When a line was squeezed to fit (tempo over 1.2, pauses cut), it read as rushed and fake.
6. **Wrong pipeline choices.** Each of these was rejected every time it was tried:
   - voice_change of the reference (invents words);
   - cross-gender conversion (keeps the woman's delivery);
   - pitch-shifting (robotic);
   - lines stitched from separate TTS chunks (the voice changes between lines);
   - "low voice / quiet" tags (they whisper);
   - stretching or boosting words to steer the lips;
   - moving words off the reference's timing.
7. **Voice and face disagree.** Dubbing over another model's mouth, pasting a mouth from one model onto another, mouthing in silence, a wide theatrical "O" on a calm word.

## 3. What the user accepted

- **The reference's own audio** when it separates cleanly (Oh my Lord v2, Frost "Oh my gosh", Snoopy laughs, LV "Oh my God no way"), with WAN building the lips from that audio. Real people are the most realistic source.
- **WAN 2.7 native voice made together with the lips** (G-Wagon f81f9170, Coca-Cola v2 voice, clerk "Here you go"): casual, short, warm, lips match by construction.
- **Seed Audio 1.5 presets with a voice_style that names the person** ("Young African American man, about 25, Black American accent, warm full chest voice, never whispering, relaxed and a little annoyed"), chosen by the user from an audition.
- **One take per character holding all of that character's lines**, so the voice never changes between lines.

## 4. The voice method from now on

### Step 1: voice casting sheet (in the same approval message as the stills)
For each speaking character write:
- age, gender, ethnicity and region/accent;
- energy, and distance from the phone (near / across the room / off-camera);
- the exact words, copied from the reference, with the reference's word times;
- the target pitch band from this table:

| Character | Calm talk | Excited / shouting |
|---|---|---|
| Adult man | 95-150 Hz | 150-260 Hz, never over ~280 |
| Adult woman | 170-250 Hz | 260-390 Hz |
| Teen boy 13-16 | 140-260 Hz | up to ~330 Hz |
| Child 6-11 | 230-330 Hz | up to ~420 Hz |

When the reference has the same role, use the reference person's measured pitch (voice_metrics) as the target. Ours must sit within about 3 semitones of it.

### Step 2: pick the source, top of the ladder first
1. **Reference audio**, when the user wants the same lines and the voice separates cleanly. Check the spectrogram for flat sung lines running through the word gaps. Lips come from WAN 2.7 with audio_references = that audio.
2. **WAN 2.7 native voice + lips together**: start/end images = our render frames, count 2-3.
   - The prompt names the person (age, ethnicity, accent, "ordinary everyday voice, not an actress, casual phone video"), the exact words with times, the real emotion size, and "breathy laugh into the words, slightly slurred, natural breaths".
   - If the lips lead the voice, shift the voice as one piece and run a second WAN pass with it as audio_references.
3. **Seed Audio 1.5 preset with a voice_style describing the person** (or ElevenLabs v4 for a whole conversation), when WAN's register is wrong for the character.
   - Make one take per character containing ALL their lines, written with normal punctuation and the reference's tone ("a little annoyed, says it fast and dry").
   - Then WAN lips with audio_references.
   - Audition 2-4 voices for any new character in the approval message (about 0.2-0.7 credits each); the user's ear picks.

**Never:**
- voice_change of a reference performance;
- cross-gender conversion;
- pitch shifting;
- stitching single-line TTS chunks;
- "low / quiet / whisper" tags;
- stretching or boosting words;
- moving words off the reference timing;
- squeezing over 1.15x (1.25x for an off-camera voice);
- pasting a mouth from one model onto another.

### Step 3: realism chain (every voice, every time)
- **Phone microphone:** high-pass 90-150 Hz (higher for a far voice), low-pass 9-11 kHz, no studio presence boost.
- **Room by distance:**
  - near voice: short room, about 10-15 % wet;
  - across the room / off-camera: 25-40 % wet and 5-8 dB lower;
  - the reference's own near/far balance wins when it is measurable.
- **Scene sound under and between the words** (CLAUDE.md section 11): real location recording, never hiss, so speech sits 10-19 dB over the floor like the references.
- **Keep the breaths, laughs and slurs.** Exclamations ("Oh my God", "Oh no", laughs) should be breathy and partly unvoiced, not sung.
- Master to -14 LUFS.

### Step 4: voice QA gate (run `voice_metrics.py` on every take and on the final)

| Check | Pass |
|---|---|
| Pitch per character | inside the casting band; within ~3 semitones of the reference person in the same role |
| Same character across lines | median pitch within 25 % on every line |
| Melody of a spoken sentence | 6-15 semitones (countdown chants may be 3-6) |
| Whisper check | voiced share 0.45 or more on normal talk (unless a whisper is intended); breath ratio 0.35 or less |
| Floor between words (final mix) | 8-22 dB under the speech, never digital silence |
| Pace | within ±20 % of the reference phrase's syllables/s; every word start within 0.1 s of the reference |
| Words | whisper hears exactly the script; no invented or repeated words |
| Lips | lipsync.py limits, no mouthing in silence, no wide "O" on calm words |

A take that fails is regenerated, not fixed with processing. Then the user listens once. I never claim to have heard it.

## 5. Things to watch next (the user will add more)
- Accent and dialect authenticity cannot be measured. It goes in the voice_style and through the audition.
- Laughs: pick by measured pitch, pulse rate (real breathy laughs pulse about 4/s) and voicing, not by the file title.
