# Changes Map: Harry Potter Umbrella Video
## User Request → Specific Changes Required

---

## User's Stated Objectives

**Reference Video**: Barbie "Girls Run" promo (7-8 seconds, rainy street, oversized pink umbrella)
**Goal**: Adapt for Harry Potter heated umbrella product
**Method**: Genjutsu motion control using reference for motion/timing

**Character Still Provided**: Woman under Harry Potter umbrella, NYC street, Empire State Building visible

---

## Detailed Changes Mapping

### 1. CHARACTER SWAP
**Reference**: Barbie actress (not to be used as identity source)
**Our Character**: Woman, Harry Potter style outfit
**Character Still Provided**: /tmp/claude-0/-home-user-Ai-Dropship-/5a0f520f-9379-5ad4-9adf-f97f1459a51d/scratchpad/char_under_umbrella_design2.png

**Characteristics** (from still):
- Age: Young adult (20s-30s)
- Hair: Long, dark brown/chestnut
- Outfit: Black coat, burgundy/gold striped scarf (Harry Potter colors)
- Bag: Brown leather crossbody
- Footwear: Black boots
- Overall: Casual, Harry Potter themed, natural look

**Consistency Requirement**: 
- ✅ Same character in every frame/scene
- ✅ Same outfit throughout (Harry Potter themed)
- ✅ Anchor to character still (not to previous renders)

**Status**: Approved still provided, ready for stills approval step

---

### 2. PRODUCT SWAP
**Reference Product**: Pink oversized bubble dome umbrella (Barbie product)
**Our Product**: Harry Potter heated umbrella (dark navy, gold details)

**Reference Product Details**:
- Oversized pink bubble dome
- Changes size/appearance through video (bubble shape varies)
- Large enough to cover 2 people in opening shot

**Our Product Details** (from character still):
- Dark navy/black with gold decorative elements
- "HARRY POTTER" text in gold at top
- Lightning bolt symbol in gold
- Decorative gold band around middle (possibly "Marauder's Map" or castle design)
- Transparent rain shield showing interior
- Golden/warm interior glow (heating element visible)
- More compact than Barbie dome (covers one person + product visible)
- Handle: Likely dark wood or matte material

**Consistency Requirement**:
- ✅ Exact design match to character still in every frame
- ✅ Never reverts to pink or Barbie design
- ✅ Interior glow consistent throughout
- ✅ Text and symbols readable
- ✅ Held in both hands, bare hands (no gloves)
- ✅ Overhead position maintained

**Critical Issue**: 
Reference umbrella is MUCH LARGER (bubble dome covering 2 people) than our product (heating umbrella, one person scale). Using Genjutsu motion with reference might pull toward larger size/bubble shape. **FIX**: Attach product image reference to every frame; specify "compact heating umbrella, never oversized bubble dome, stays at this scale throughout" in prompt.

**Status**: Product image needed; must be attached to render

---

### 3. SETTING SWAP
**Reference Settings**: Multiple locations (gray street, rainy NYC street) with 6+ hard cuts
**Our Setting**: NYC street with wet pavement, Empire State Building, rainy weather

**Reference Setting Details**:
- 0-1.07s: Gray paved street, urban buildings, dry
- Multiple scene changes (hard cuts at 1.07s, 2.27s, 3.83s, 5.47s, 6.47s, 6.90s)
- Transitions from dry to rainy
- Yellow taxi cabs visible in later scenes
- Background people visible (man in black, pedestrians)

**Our Setting Requirements** (from character still and CLAUDE.md):
- Single continuous location: NYC street with rain
- Rainy throughout (not dry → rain transition)
- Visible: Empire State Building, American flag, lit building windows
- Wet pavement with reflections
- Yellow taxi cabs in background
- 3-6 background pedestrians (each with own action)
- Street-level setting (not store aisle)
- Soft rainy daylight (no harsh shadows)
- 4K sharp detail throughout

**Key Difference**: 
Reference has 6+ hard cuts between different scenes/backgrounds. Per CLAUDE.md: "all stills share one set, one layout, one lighting, one cart position. If a start still and a reference still show different shelves, signs or crowds, the model re-composes the scene (this caused the shelf change when the product appeared)."

Our character still shows ONE setting. Using multi-cut reference might cause background recomposition issues.

**Decision Needed**: 
- **Option A** (Recommended): Render as single continuous shot or minimal cuts (1-2) all in same NYC street location, using the 2-clip method (clip A starting, clip B continuation with extension) if motion spans > 4-5 seconds
- **Option B** (If user wants multi-cut structure): Create multiple stills all from same NYC setting and render separately, then join

**Status**: Character still matches single-location requirement; Genjutsu with multi-cut reference needs clarification

---

### 4. TEXT AND OVERLAYS REMOVAL

**Reference Video Text/Overlays**:
- "BARBIE: Girl's RUN" caption (top-left area, throughout)
- Comment UI (hearts, counts)
- Status bar elements
- Possible watermarks

**Removal Requirement** (per CLAUDE.md):
- ✅ Remove ALL text before using reference for motion
- ✅ Remove ALL overlays, captions, handles
- ✅ Method: crop and AI video edit (flux_3_video_edit) OR local inpaint
- ✅ Check cleaned reference at full resolution before uploading

**Our Video Requirements**:
- ✅ No on-screen text (user spec)
- ✅ No captions, no titles
- ✅ No watermarks or app UI
- ✅ Product name ("HARRY POTTER") appears only on umbrella itself (product design element)
- ✅ No music (user spec: silent render)

**Action Item**: Clean reference video before uploading for Genjutsu motion control

**Status**: Not yet done; must be completed before gate approval

---

### 5. MOTION & TIMING REQUIREMENTS

**What Stays Identical** (from reference):
- ✅ Total duration: 8.1 seconds
- ✅ Running/jogging pace: 3.2 steps per second
- ✅ Approach window: 2.8-3.3s is fastest (shoulder width +21 points)
- ✅ Forward movement: ~1-2 meters forward during main approach beat
- ✅ Energy level: High during main beat (2.3-3.8s), dynamic throughout
- ✅ Umbrella work: Held overhead in both hands throughout
- ✅ Handheld camera style: Phone camera with sway, grain, compression
- ✅ Emotional arc: Calm opening → building energy → energetic joy peak → reactive engagement → satisfied close

**Motion Measurements** (must be maintained):
- Step rate: 3.2 steps/s (not 2.0 walking, not faster)
- Approach: Shoulder width changes from ~31% to ~12% (closing distance)
- Fastest window: 0.5s duration at 2.8-3.3s mark
- Arm elevation: 100-130° mostly (variable during adjustments)
- Torso lean: -21° to +10° during main approach (dynamic, not stiff)
- Foot contact: One foot always planted (jogging, not full sprint)

**Critical Measurements from Post-Mortem** (CLAUDE.md "Reach for the box" reference):
- Previous error: Wrote "walks steadily" instead of measured speed → got slow walk instead of run
- Previous error: Over-applied "natural, small" rule to locomotion → created wrong pace
- **Solution**: Write specific speed in prompt: "about four steps in 0.7 s, about four meters, one foot always planted, 3.2 steps per second, quick springy jog"

**Status**: Motion data extracted, measurements documented in beat sheet and motion table

---

### 6. EMOTION & EXPRESSION

**Reference Emotion** (from body language, face occluded):
- Opening: Calm confidence
- Building: Increasing engagement
- Peak (2.3-3.8s): **Bright, energetic joy** - high energy, broad smile suggested, possibly laughing
- Transition: Reactive engagement
- Closing: Satisfied confidence

**Our Character Expression Requirements**:
- Must match the reference's emotional arc
- Opening: Calm confidence, slight forward tilt
- Peak beat (2.3-3.8s): Bright smile visible (eye-crinkling), energetic joy
- Energy matched to 3.2 steps/s running pace
- No exaggeration (small, natural, not theatrical)

**Potential Issue**: 
Character still shows calm, composed expression. Final render must show emotion CHANGE throughout video (smile emerging, energy increasing during approach). Still approval will check starting expression; render will show emotion growth.

**Status**: Emotion arc documented; needs to be verified in render against measured reference timing

---

### 7. SUPPORTING CHARACTERS & BACKGROUND

**Reference Background People**:
- Man in black coat (appears in multiple frames)
- Other pedestrians (less prominent)

**Our Setting Requirement** (per CLAUDE.md realism rules):
- 3-6 background pedestrians
- Each with own action, direction, speed
- Different clothing colors and body types
- Nobody frozen, cloned, or cropped at edges
- Correct shadows and scale

**Decision**: 
- Remove reference man in black (not part of our character's story)
- Create 3-5 original background pedestrians for NYC street scene
- Each engaged in own activity (walking, shopping bags, standing, checking phone, etc.)

**Status**: Character-focused; background people designed by AI but should be unique per CLAUDE.md rules

---

### 8. AUDIO & MUSIC

**Reference Audio**:
- Background music (Barbie promo soundtrack)
- Possible voice/dialogue
- Sound effects (rain, footsteps, etc.)

**Our Recording Requirements**:
- ✅ No music (user spec: silent render)
- ✅ No on-screen dialogue
- ✅ Audio generated false (silent video)
- ✅ Foley/sounds added separately if needed (not in render)

**Status**: Silent render; no audio in Genjutsu generation

---

## Questions for User

### Question 1: Reference vs. Single Location
**Issue**: Reference video has 6+ hard cuts between different scenes/backgrounds. Our character still shows one location (NYC street). Using multi-cut reference with Genjutsu might cause the model to re-compose the scene between clips.

**Options**:
- **A) Single Continuous Shot** (Recommended per CLAUDE.md): Render as one 4-5s clip or use 2-clip method (clip A, then forward extension clip B). All scenes in same NYC street location. Timing may need adjustment (reference stretches across multiple cuts; single-location version might be faster).
- **B) Multi-Shot Structure** (If you want cuts): Create multiple stills all from same NYC setting, render as separate clips, then join in post. More time/credits but preserves structure.
- **C) Use Reference Without Multi-Cuts** (Simplest): Tell Genjutsu to ignore the hard cuts and create smooth continuous motion through the street scene.

**What's Your Preference?**
- Keep it as one smooth shot with minimal/no cuts?
- Or preserve the shot-change structure from the reference?

---

### Question 2: Product Size Consistency
**Issue**: Reference umbrella is a MASSIVE pink bubble dome (covers 2 people in opening). Our product is a compact heated umbrella. The model might try to match the bubble dome size/shape from the reference.

**Requirement**: Character still shows compact umbrella (heating element visible, one-person scale). This must stay consistent.

**Confirmation**: Should we attach the product image to every frame of the render to anchor the size/design? (Answer: Yes, per CLAUDE.md "Attach the product image to EVERY shot")

---

### Question 3: Cleaned Reference for Genjutsu
**Issue**: Reference contains the Barbie actress and "BARBIE: Girl's RUN" text. Per CLAUDE.md, we must clean the reference before feeding it to Genjutsu motion control.

**Cleaning Method Needed**: 
- **Option A**: Crop to 9:16 and use AI video edit (flux_3_video_edit, ~15 credits for 8s) to remove text overlays and character, leaving motion-only
- **Option B**: Do frame-by-frame face swap (paste our character over Barbie actress)
- **Option C**: Extract motion from reference and describe it in prose; build from stills only (traditional method, no reference video fed to model)

**Which method do you prefer?** (I recommend A: AI video edit to remove overlays and character while preserving motion/background)

---

### Question 4: Exact Duration
**Reference Duration**: 8.1 seconds total
**Our Duration Target**: Should we match exactly 8.1s, or is 7-9s acceptable?

**Note**: If we simplify the multi-cut structure into one location, the pacing might naturally adjust. We can re-time with ffmpeg if needed.

---

## Summary of Changes

| Element | Reference | → | Our Recreation | Status |
|---------|-----------|---|-----------------|--------|
| Character | Barbie actress | → | Harry Potter outfit woman | Approved still provided |
| Product | Pink bubble umbrella | → | Harry Potter heated umbrella | Still needed |
| Setting | Multiple locations (6+ cuts) | → | Single NYC street (rain) | Needs decision: single shot vs. multi-shot |
| Text/Overlays | "BARBIE: Girl's RUN" + UI | → | None (silent, no text) | Needs cleaning before use |
| Motion | 3.2 steps/s, forward approach | → | Same (measured & documented) | Captured in beat sheet |
| Emotion | Calm → energetic joy → satisfied | → | Same arc (must be verified) | Documented; needs render check |
| Duration | 8.1 seconds | → | ~8.1 seconds (target) | Flexible based on structure |
| Audio | Background music + sounds | → | Silent render | Per user spec |

---

## Status Summary

✅ **COMPLETE**: 
- Reference analyzed and measured
- Motion data extracted (steps/s, approach window, timing)
- Emotion arc inferred from body language
- Camera and setting documented
- Changes clearly mapped

❓ **NEEDS CLARIFICATION FROM USER**:
1. Single continuous shot or multi-shot structure?
2. How to clean reference for Genjutsu use?
3. Confirm product image will be attached to every frame?
4. Confirm target duration 8.1s?

🚫 **NOT YET DONE**:
1. Character still approval (pending user review)
2. Product image/still (not provided yet; must be created)
3. Reference cleaning (crop + AI edit to remove character and text)
4. Stills for each key beat (start, fast approach, closing)
5. Genjutsu motion control setup (after above items)

