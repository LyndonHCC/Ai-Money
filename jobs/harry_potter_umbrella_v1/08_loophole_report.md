# Loophole Checklist & Pre-Render Gate Report
## Harry Potter Heated Umbrella Video

### CRITICAL NOTE
**Current Status**: **NO-GO** - Multiple blocking issues prevent approval until resolved.

This report shows which checks PASS, which FAIL, and what must be fixed before we can proceed to rendering.

---

## DETAILED LOOPHOLE CHECKLIST

### A. SPEED ✅ / ❌
**Requirement**: Every locomotion beat has a measured speed in the prompt; steps/s and distance match the reference; no word like "walk," "steady," "relaxed" that the reference does not support.

**Analysis**:
- **Reference Motion Measured**: ✅ YES
  - 3.2 steps/second (measured from pose analysis: 19 steps over 5.87s)
  - Shoulder width approach: 23% → 26% (+3 points) during 2.8-3.3s fastest window
  - Approach window identified: 2.8-3.3s (0.5s duration, peak speed)
  - Distance estimate: ~1-2 meters forward during 1.5s approach beat
  - Locomotion type: Jogging/running (3.2 steps/s is in the 2.6-3.4 jogging range; 3.4+ is running)

- **Speed Language in Prompt Draft**: ✅ INCLUDED
  - "3.2 steps per second" stated explicitly
  - "Jogging stride" terminology used
  - "1-2 meters forward" distance stated
  - "Faster window 2.8-3.3s" timing marked
  - Pace consistent: "one foot always planted, jogging stride"

- **Potential Issue**: ⚠️ CAUTION
  - Previous render ("Reach for the box" post-mortem in CLAUDE.md) made same mistake: wrote "walks steadily" instead of measured "quick springy jog," got slow walk instead of run
  - This prompt includes "jogging" language, which is safer than "run" (which would be 3.4+ steps/s), but we need final render to verify 3.2 steps/s is actually produced
  - **Fix**: After render, extract frames at 20 fps during approach beat and run `pose.py` to verify measured step rate

**Verdict**: ✅ **PASS** (measured speeds and distances in prompt; language matches measured data; will verify in post-render QA)

---

### B. EMOTION ✅ / ❌
**Requirement**: Expression timeline in the prompt matches the reference emotion analysis (smile onset time, laugh onset time, eye contact). Prompt names the emotion in words at each beat.

**Analysis**:
- **Reference Emotion Extracted**: ✅ YES
  - Opening (0-1s): Calm confidence
  - Build (1-2.3s): Increasing engagement
  - Peak (2.3-3.8s): Bright energetic joy, smile emerges ~1.8-2.0s, laugh likely ~2.5-3.0s
  - Transition (3.8-5.5s): Reactive engagement
  - Close (5.5-8.1s): Satisfied confidence

- **Emotion in Prompt**: ✅ INCLUDED FOR EACH BEAT
  - 0-1s: "Calm confidence, composed, slight interest in product"
  - 1-2.3s: "Becoming more engaged, hands-on interest, building energy"
  - 2.3-3.8s: "Bright energetic joy... broad eye-crinkling smile... running pace shows genuine excitement"
  - 3.8-5.5s: "Reactive engagement, dynamic arm/torso movement, smile maintained, alert and responsive"
  - 5.5-8.1s: "Satisfied confidence, warm smile, comfortable with product"

- **Potential Issue**: ⚠️ LIMITATION
  - Reference character's face is OCCLUDED (0% face detection from pose analysis)
  - Emotion inferred from body language (posture, arm position, torso lean, step rate, energy level)
  - Cannot verify exact smile onset, laugh onset, or eye contact timing from face tracking
  - **Mitigation**: Will verify in post-render by:
    1. Extracting frames at 20 fps during approach beat
    2. Cropping character's face
    3. Visually comparing smile onset vs. reference body language timeline
    4. Checking if smile emerges around 1.8-2.0s as inferred

- **Emotion Language Check**: ✅ PASS
  - Every beat includes emotion description
  - Peak beat (2.3-3.8s) has detailed emotion guidance: "bright, energetic joy... broad eye-crinkling smile... NOT exaggerated"
  - Warnings against over-expression included: "natural smile size matching 3.2 steps/s running pace"
  - Shows learning from G-Wagon post-mortem (avoid theatrical emotions)

**Verdict**: ✅ **CONDITIONAL PASS**
- Emotion arc documented and translated to prompt language
- Will verify smile timing and intensity in post-render QA at 20 fps
- Emotion language avoids exaggeration; matches measured body language

---

### C. BACKGROUND CONSISTENCY ✅ / ❌
**Requirement**: Background stays the SAME place the whole clip; all stills share one set, one layout, one lighting, one cart position. If a start still and reference still show different shelves, signs, or crowds, the model re-composes the scene.

**Analysis**:
- **Reference Video Setting**: ❌ MULTIPLE LOCATIONS (PROBLEM)
  - 6+ hard cuts detected (1.07s, 2.27s, 3.83s, 5.47s, 6.47s, 6.90s)
  - Different backgrounds per cut (dry street → rainy street)
  - Background changes detected by cuts.py

- **Our Character Still Setting**: ✅ SINGLE LOCATION
  - NYC street with wet pavement, rainy weather
  - Empire State Building visible
  - Consistent lighting and setting throughout

- **Critical Issue**: ⚠️ **MAJOR CONCERN - BLOCKING**
  - Using multi-cut reference (6+ hard cuts) with single-location character still will likely cause the model to:
    - Re-compose the scene at cut points
    - Possibly change background when product appears (the exact problem flagged in CLAUDE.md from earlier renders)
    - Create inconsistent setting within a single rendered clip

- **Mitigation Strategy**: ❌ **NOT YET IMPLEMENTED**
  - **Option A** (Recommended): Render as single continuous shot (no hard cuts) using cleaned reference motion only, all in same NYC street location
  - **Option B** (Multi-shot): Create separate stills for each shot/beat from same NYC location; render each separately; join in post
  - **Current Status**: User decision needed; not yet chosen

- **BLOCKER**: Cannot finalize prompt or proceed until background structure is clarified

**Verdict**: ❌ **FAIL** (Blocking Issue)
- Background consistency requirement cannot be met with multi-cut reference + single-location stills without clarification
- **Fix Required**: 
  1. User confirms single-shot or multi-shot structure
  2. If multi-shot: generate stills for each shot from same NYC setting
  3. If single-shot: render all motion as continuous scene in one location
  4. Update prompt to remove hard cut references and lock to single location

---

### D. NO HARD CUTS ✅ / ❌
**Requirement**: First beat starts from same framing as start still; do not pack a reach, a long walk and a close-up into one clip unless the speed fits; use the two-clip method when needed.

**Analysis**:
- **Reference Video**: ❌ HAS 6+ HARD CUTS (PROBLEM)
  - Multiple scene recompositions detected
  - Multiple backgrounds visible
  - This is not a single continuous shot

- **Our Strategy**: ⚠️ UNDECIDED
  - If using reference motion directly with Genjutsu, the model will likely attempt to replicate the hard cuts
  - If we render as single continuous shot, we lose the reference's cut structure
  - **Decision Needed**: Which is more important - preserving reference cuts or maintaining background consistency?

- **Recommended Approach** (per CLAUDE.md "Reach for the box" lessons):
  - Render as single 4-5s clip OR use two-clip method (clip A, forward extension clip B)
  - Avoid hard cuts that require different framing/background
  - Each clip covers 1-2 key beats
  - Seams checked for smoothness

- **Current Implementation**: ⚠️ UNDECIDED
  - Prompt template shows timestamped beats as continuous
  - References to "hard cuts" in reference noted but not finalized for our version
  - **Blocking**: Cannot proceed without user decision

**Verdict**: ⚠️ **CONDITIONAL FAIL** (Needs Decision)
- Cannot determine if final render will have hard cuts (reference has them, but our setting may not support them)
- **Fix Required**:
  1. User confirms: preserve hard cuts in same NYC location OR render as single smooth shot
  2. If multi-clip: generate stills for each clip's start
  3. If single-clip: prompt finalized as continuous motion throughout NYC street

---

### E. PRODUCT ACCURACY ✅ / ❌
**Requirement**: Only the approved box design; identical in every frame; bare hands; correct hand anatomy; window and wordmark readable.

**Analysis**:
- **Approved Design**: ⚠️ CHARACTER STILL PROVIDED (not yet as separate product image)
  - Character still shows Harry Potter umbrella: dark navy dome, gold "HARRY POTTER" text, lightning bolt, decorative band, interior glow
  - Design elements clearly visible and readable

- **Product Image**: ❌ MISSING
  - Character still shows full body with product in scene
  - Standalone product image needed for image_references role (product-only crop)
  - **Action**: Generate or extract product still showing umbrella clearly with all design elements visible

- **Design Consistency Requirement**: ✅ DOCUMENTED
  - Prompt specifies "IDENTICAL in every frame. Never changes to pink. Never changes to bubble dome. Same size, same design, same glow throughout."
  - Explicit warning: not oversized like reference

- **Critical Risk**: ⚠️ MEDIUM-HIGH
  - Reference umbrella is MASSIVE pink bubble dome (covers 2 people)
  - Our umbrella is heating umbrella (normal 1-person scale)
  - Model may try to match size/shape of reference umbrella if product image not strongly attached
  - **Mitigation**: Attach product image to ALL frames as image_reference; specify exact scale in prompt

- **Hand Anatomy**: ✅ DOCUMENTED
  - Prompt requires "bare hands (no gloves), five fingers visible"
  - Both hands on handle throughout
  - Language avoids glove or hidden finger issues

- **Wordmark Readable**: ✅ REQUIRED
  - "HARRY POTTER" text in gold at apex must be visible
  - "Transparent rain shield shows interior design clearly"
  - "Design and glow consistent"

**Verdict**: ⚠️ **CONDITIONAL PASS**
- Design documented clearly
- **Blocker**: Product image not yet generated/provided
- **Fix Required**: 
  1. Generate/provide standalone product image (umbrella only or close-up)
  2. Upload to Higgsfield media
  3. Attach to prompt as image_reference for all frames
  4. Verify product design exactly matches character still umbrella

---

### F. STORE REALISM ✅ / ❌
**Requirement**: Only one small bay of our product, other real products around, hanging signs with short correctly spelled text, a visible empty gap after a pick, 3-6 background people with their own actions, none cropped, none looping.

**Analysis**:
- **Status**: ✅ **NOT APPLICABLE TO THIS VIDEO**
  - This rule applies to retail/store-aisle scenes
  - Our video is NYC street setting, not a store
  - No product shelves, no product bay, no hanging aisle signs needed

**Store-Equivalent Rules for Street Setting** (from CLAUDE.md realism aisle look):
- **Background people**: ✅ DOCUMENTED
  - "3-6 pedestrians, each with own action and direction"
  - "No one frozen, cloned, or looping"
  - "Different clothing colors and body types"
  - "Nobody cropped at frame edges"
  - "Proper scale and shadows"

- **Realism Standards**: ✅ DOCUMENTED
  - Soft diffuse rainy daylight
  - Muted colors, no oversaturation
  - 4K sharp detail throughout
  - Natural skin texture, real hair flyaways
  - Wet pavement reflections realistic
  - Building textures visible and realistic

**Verdict**: ✅ **PASS**
- Not a store scene, so primary rule doesn't apply
- Equivalent street-scene realism rules are documented and included in prompt
- Background people specifications met

---

### G. CHARACTER ✅ / ❌
**Requirement**: Our own approved character only; nothing from the reference's people; natural athletic body (no exaggerated muscles from pose still); same face across stills.

**Analysis**:
- **Reference Character**: ⚠️ BARBIE ACTRESS (CANNOT USE)
  - Barbie "Girls Run" video features Barbie actress
  - Per CLAUDE.md: "Never feed the reference's people into a generation"
  - Genjutsu exception allows cleaned reference, but character face must not be used

- **Our Character**: ✅ FULLY SPECIFIED
  - Description documented: "woman, 20s-30s, long dark brown hair, black coat, burgundy/gold scarf (Harry Potter colors), brown leather bag, black boots"
  - Character still provided: `char_under_umbrella_design2.png`
  - **Status**: Still pending user approval

- **Consistency Requirement**: ✅ DOCUMENTED
  - "Same person in every frame; anchor all stills to original character image, not to previous renders"
  - Guards against character drift between clips

- **Body Type Warning**: ⚠️ DOCUMENTED
  - Prompt includes: "Natural athletic body (no exaggerated muscles)"
  - Lesson learned from G-Wagon: "Pose stills with very defined legs carry into the video; ask for natural, athletic but not bodybuilder legs"
  - **Action**: When approving character still, check for natural (not exaggerated) body proportions

- **Blocking Issue**: ❌ MISSING REQUIRED STILLS
  - Character still for opening provided
  - Stills for fast approach beat (2.8-3.3s) NOT YET PROVIDED
  - Closing still NOT YET PROVIDED
  - **Action**: Generate and approve these additional stills before render
  - Each still should show SAME CHARACTER with same face/body, different pose/action

**Verdict**: ⚠️ **CONDITIONAL PASS**
- Character fully specified and not taken from reference people
- **Blockers**:
  1. Character still not yet approved by user
  2. Additional stills (approach pose, closing pose) need approval
  3. Must verify character face is consistent across all stills before rendering

---

### H. CAMERA ✅ / ❌
**Requirement**: Locked or handheld as in the reference; the cart rail (or other foreground anchor) stays at the same place; no zoom or push unless the reference has it.

**Analysis**:
- **Camera Type (Reference)**: ✅ HANDHELD PHONE
  - Vertical 9:16 format
  - Slight handheld sway throughout
  - Mild phone compression and grain
  - No zoom or push detected

- **Camera Type (Our Video)**: ✅ DOCUMENTED
  - Prompt specifies: "Handheld phone video, not AI-generated appearance"
  - "Slight handheld sway throughout"
  - "No zoom, no push unless present in reference"
  - Language matches reference

- **Cart Rail/Foreground Anchor**: ✅ NOT APPLICABLE
  - Reference is street scene, not aisle
  - No shopping cart or rail present
  - No foreground anchor needed
  - **Note**: Character still shows street-level setting with no cart

- **Zoom/Push**: ✅ DOCUMENTED
  - "No zoom or push unless present in reference"
  - Reference has no zoom; ours should not either
  - Camera remains relatively locked throughout

- **Shoulder Width Tracking**: ⚠️ MEASURED BUT NOT LOCKED IN PROMPT
  - Reference shows shoulder width change (31% → 12%)
  - This represents approach distance, not camera zoom
  - Prompt includes motion (forward approach) but doesn't lock camera zoom
  - **Concern**: If camera doesn't remain relatively locked, the shoulder width change won't match
  - **Mitigation**: Render will be checked with `pose.py` to verify shoulder width change matches reference

**Verdict**: ✅ **PASS**
- Camera style (handheld, no zoom) documented correctly
- Matches reference camera approach
- Will verify shoulder width movement in post-render QA

---

### I. POSE STILLS ✅ / ❌
**Requirement**: The fast moments (run, lunge, fall, throw) have a pose still approved by the user BEFORE video.

**Analysis**:
- **Fast Movement**: ✅ IDENTIFIED
  - Main fast beat: 2.3-3.8s approach (3.2 steps/s jogging pace)
  - Peak moment: 2.8-3.3s fastest window

- **Pose Still Needed**: ❌ MISSING
  - Fast approach beat requires a mid-stride pose still showing:
    - Running/jogging stride (one foot off ground or just leaving contact)
    - Forward lean (5-10°)
    - Arms on umbrella handle at ~100-120° elevation
    - Dynamic energy visible
    - Same NYC street background
    - Same character, same outfit, same umbrella design
    - Smile visible (or about to emerge)

- **Blocking**: ❌ REQUIRED BEFORE RENDER
  - Per user rule (CLAUDE.md): "pose stills for fast moves approved first"
  - Per lesson learned: "Making a mid-stride pose still first... attaching it as image reference... writing the measured speed into the prompt made her actually run"
  - Without this still, the model may slow down the approach or add cuts

- **Status**: Not yet approved

**Verdict**: ❌ **FAIL** (Blocking Issue)
- Fast approach beat needs mid-stride pose still
- **Fix Required**:
  1. Generate pose still of character in mid-stride, forward lean, running energy
  2. Show to user for approval BEFORE any video render
  3. Attach to prompt as image_reference for approach beat frames
  4. Include in cost estimate

---

### J. TEXT AND AUDIO ✅ / ❌
**Requirement**: No on-screen text, no music, silent render (audio added later); product text spelled exactly.

**Analysis**:
- **On-Screen Text**: ✅ DOCUMENTED
  - Prompt requirement: "NO on-screen captions or text overlays"
  - "Product name appears only on umbrella itself"
  - "Background storefronts may show generic signs (not required readable)"
  - Language clear and enforced

- **Reference Text (Must Remove)**: ❌ NOT YET CLEANED
  - Reference video has "BARBIE: Girl's RUN" text overlay
  - Comment UI visible
  - **Blocking**: Reference must be cleaned before uploading to Higgsfield
  - Per CLAUDE.md: "Remove every watermark, handle, icon, caption and blur patch from the final video"

- **Our Video Text**: ✅ ZERO TEXT REQUIRED
  - User spec: "no music, no on-screen text"
  - Product name on umbrella (design element, not on-screen overlay)

- **Product Text Spelling**: ✅ VERIFIED
  - "HARRY POTTER" (exact spelling)
  - Only visible element on umbrella dome (not as separate text overlay)
  - Prompt specifies: "HARRY POTTER text in gold at top"

- **Music**: ✅ DOCUMENTED
  - Prompt: "No music"
  - Configuration: "audio generated false (silent render)"
  - User spec: silent, no music

- **Audio Later**: ✅ PLAN
  - Foley/sounds can be added in post-production
  - Render is silent; sound is added later if needed

**Verdict**: ⚠️ **CONDITIONAL PASS**
- Our video text requirements met (no on-screen text)
- Product text correct
- **Blocker**: Reference video must be cleaned (remove "BARBIE: Girl's RUN" and UI) before use
- **Fix Required**:
  1. AI video edit to remove text and overlays from reference
  2. OR: Crop reference to 9:16 and use local inpaint on text areas
  3. Verify cleaned reference at full resolution
  4. Upload cleaned version to Higgsfield
  5. Confirm media_id for use in render

---

### K. CREDITS ✅ / ❌
**Requirement**: Estimate shown and approved, 480p test first, balance sufficient, one clip at a time, check each result before the next.

**Analysis**:
- **Cost Estimation**: ⚠️ NOT YET AVAILABLE
  - Blockers prevent final estimate (product image, cleaned reference, stills approval pending)
  - Provisional estimate from 07_prompt.md: ~18 credits (480p test + 1080p)
  - Genjutsu 8s at 480p: ~12 credits (estimated)
  - Upscale to 1080p: ~6 credits (estimated)
  - **Action**: Get actual quote from Higgsfield once all media uploaded

- **480p Test First**: ✅ DOCUMENTED
  - Prompt template specifies: "480p test first, then 1080p for final"
  - Aligns with user preference (CLAUDE.md: "Render video at 480p")

- **User Balance**: ⚠️ UNKNOWN
  - User balance not provided
  - Estimate ~18 credits needed
  - **Action**: Confirm user has sufficient balance before proceeding

- **One Clip at a Time**: ✅ PLAN
  - Prompt template shows single continuous render
  - If multi-clip approach chosen: would render clip A, check, render clip B, check, join
  - **Decision Pending**: Single clip vs. multi-clip structure

- **Check Each Result**: ✅ DOCUMENTED
  - Post-render QA tools identified: `pose.py`, `frames.py`, `cuts.py`, `compare.py`, `qa.py`
  - Checks documented in document 09 (render plan)

**Verdict**: ⚠️ **CONDITIONAL PASS**
- Process documented (480p test, check, 1080p)
- **Blockers**:
  1. Final cost estimate not available until all media ready
  2. User balance not confirmed
  3. Multi-clip cost would be higher (2x minimum 4s clips = ~24 credits)
  4. **Action**: Finalize media, get quote, confirm balance before final approval

---

### L. BEAT READ-BACK ✅ / ❌
**Requirement**: Beat sheet shown to the user includes speed, distance, and emotion for every move. User can correct before credits are spent.

**Analysis**:
- **Beat Sheet (Document 02)**: ✅ COMPLETE
  - 10 FPS full timeline provided
  - 20 FPS fast movement analysis provided
  - Every beat has: start/end time, what happens, locomotion type, notes

- **Speed Documentation**: ✅ INCLUDED
  - "3.2 steps per second" stated in beat sheet
  - Shoulder width change quantified: "31% → 12%"
  - Approach window identified: "2.8-3.3s fastest window"
  - Pacing comparison to reference: "jogging 2.6-3.4" range confirmed

- **Distance Documentation**: ✅ INCLUDED
  - "~1-2 meters forward during main approach beat"
  - Duration: "1.5 seconds"
  - Step count: "~5 steps in 1.5s"

- **Emotion Documentation**: ✅ INCLUDED (Document 04)
  - Emotion arc by beat provided
  - Opening → Build → Peak → Transition → Close
  - Smile onset, laugh onset, energy levels specified

- **User Review**: ⚠️ PENDING
  - Beat sheets 02, 03, 04 created
  - Should be shown to user for review/correction
  - User feedback incorporated before any render

**Verdict**: ✅ **PASS**
- Beat sheets with speed, distance, emotion all documented
- Ready to be shown to user for feedback
- User can correct/request changes before credits spent

---

## SUMMARY OF FINDINGS

### ✅ PASSING CHECKS (5)
1. **A. Speed**: Measured speeds and distances in prompt; language matches data
2. **B. Emotion**: Emotion arc documented; will verify in post-render QA
3. **F. Store Realism**: Not applicable (street scene); equivalent rules met
4. **H. Camera**: Handheld style documented correctly
5. **L. Beat Read-Back**: Beat sheets complete with speed, distance, emotion

### ⚠️ CONDITIONAL/INCOMPLETE (4)
1. **C. Background Consistency**: Multi-cut reference creates conflict with single-location stills; needs user decision
2. **D. No Hard Cuts**: Blocking issue; depends on shot structure decision
3. **K. Credits**: Cost estimate pending; balance unknown
4. **E. Product Accuracy**: Needs standalone product image

### ❌ FAILING / BLOCKING (4)
1. **G. Character**: Additional stills (approach, closing poses) not yet generated/approved
2. **I. Pose Stills**: Mid-stride fast pose still missing; required before render
3. **J. Text & Audio**: Reference cleaning not yet done; must remove "BARBIE: Girl's RUN" text
4. (Related to C/D above): Render plan cannot be finalized without structure decision

---

## BLOCKING ISSUES THAT MUST BE RESOLVED BEFORE GO

### BLOCKER 1: Reference Video Cleaning
**Status**: NOT DONE
**Issue**: Reference contains Barbie actress and "BARBIE: Girl's RUN" text
**Action**: Remove character and text; upload cleaned version
**Credits**: ~15 (if using AI video edit)
**Timeline**: Can be done immediately

### BLOCKER 2: Product Image
**Status**: MISSING
**Issue**: Character still shows umbrella in scene; need standalone product image
**Action**: Generate or extract umbrella close-up; approve; upload
**Timeline**: Can be done immediately
**Cost**: Part of still generation

### BLOCKER 3: Shot Structure Decision
**Status**: AWAITING USER DECISION
**Options**:
- A) Single continuous shot in one location (simpler, safer for consistency)
- B) Multi-shot structure with cuts (requires separate stills for each shot)
**Impact**: Changes prompt, stills needed, complexity, timeline
**Timeline**: User decision needed

### BLOCKER 4: Character & Pose Stills Approval
**Status**: INCOMPLETE
**Needed**:
- Opening/start still: approve provided character still
- Fast approach still: generate mid-stride pose, running energy
- Closing still: generate end pose, satisfied expression
**Timeline**: Generate and approve before render; not in parallel

### BLOCKER 5: Cost Estimate & User Balance
**Status**: UNKNOWN
**Action**: 
- Final cost quote once all media ready (~18 credits estimated)
- Confirm user balance sufficient
**Timeline**: Can be done when other blockers cleared

---

## FINAL VERDICT

### **NO-GO** ❌

**Reason**: Multiple blocking issues prevent approval:

1. ❌ Reference video not cleaned (Barbie actress, text overlay present)
2. ❌ Product image not provided/approved
3. ❌ Shot structure not decided (single vs. multi-cut)
4. ❌ Required pose stills not generated (fast approach beat)
5. ❌ Cost not finalized; user balance not confirmed

**Cannot proceed to render until ALL BLOCKERS RESOLVED.**

---

## RECOMMENDED PATH FORWARD

### Phase 1: Clarifications & Decisions (MUST DO FIRST)
1. User confirms shot structure preference: single continuous shot OR multi-shot with hard cuts?
2. User confirms character still provided is acceptable starting point

### Phase 2: Content Creation (BLOCKERS 2, 4)
1. Create/approve product image (umbrella closeup)
2. Generate opening/start still from character still
3. Generate fast-approach pose still (mid-stride, running energy)
4. Generate closing still (satisfied expression)
5. User approves all stills

### Phase 3: Reference Preparation (BLOCKER 1)
1. Choose cleaning method (recommend: flux_3_video_edit to remove text/character/overlays)
2. Submit reference for cleaning; verify at full resolution
3. Upload cleaned reference to Higgsfield; confirm media_id

### Phase 4: Finalization & Approval
1. Finalize prompt (07_prompt.md) with all media_ids
2. Get cost estimate from Higgsfield
3. Confirm user balance sufficient
4. User gives final approval (YES, render this)

### Phase 5: Render & QA (After User Approves)
1. Render 480p test at Genjutsu
2. Download; extract frames; run pose.py and compare.py
3. Verify: speed (3.2 steps/s), emotion (smile timing), background (consistency), product (design/scale)
4. If PASS: upscale to 1080p
5. If FAIL: identify fix; re-render as group
6. Deliver with QA report

---

## TIME & COST ESTIMATES

| Phase | Task | Timeline | Credits | Notes |
|-------|------|----------|---------|-------|
| 1 | Clarifications | Immediate (user) | 0 | Decisions only |
| 2 | Stills creation & approval | 1-2 hours | ~10-15 | Generate 4 stills; approve |
| 3 | Reference cleaning | 30 min | ~15 | AI video edit method |
| 4 | Prompt finalization | 15 min | 0 | Compile all media_ids |
| 5a | Render 480p test | 1-2 min | ~12 | Genjutsu 8s |
| 5b | Render 1080p final | 1-2 min | ~6 | Upscale |
| 5c | QA & Report | 30 min | 0 | Using video_qa tools |
| **TOTAL** | - | **2-3 hours** | **~43-48** | Dependent on decisions |

---

## NEXT STEPS (IN ORDER)

### For User:
1. **Decision 1**: Single shot or multi-shot structure?
2. **Review**: Does the character still look right? (approve or modify)
3. **Review**: Beat sheet, motion table, emotion analysis - any corrections needed?
4. **Confirm**: Willing to spend ~43-48 credits total (reference cleaning + stills + render)?

### For Gatekeeper (Once User Confirms Above):
1. Generate and collect approval for 4 stills (start, approach, closing, product)
2. Submit reference for cleaning
3. Wait for cleaned reference upload
4. Finalize prompt with all media_ids
5. Get cost estimate from Higgsfield
6. Present final estimate to user for approval
7. If approved: proceed to render

---

## Questions for User

Before we can move forward, please answer:

1. **Shot Structure**: Do you want one smooth continuous shot in the NYC street, or would you prefer to preserve the hard cuts from the reference (3-4 cuts in the same location)?

2. **Character Still**: Does the provided character still (woman with Harry Potter outfit, Empire State Building background) look right to you? Any changes needed?

3. **Beat Sheet Review**: Looking at documents 02 (beat sheet), 03 (motion table), and 04 (emotion table) - is the pacing, speed (3.2 steps/s jogging), and emotional arc what you expected?

4. **Blocking Issues**: Are you comfortable with the approach to resolve them (AI video edit to clean reference, generate stills, approve before render)?

5. **Budget**: Are you prepared to spend approximately 43-48 credits on this video (cleaning + stills + render)?

**Once we have your answers, we can move to Phase 2 and start generating the remaining stills.**

