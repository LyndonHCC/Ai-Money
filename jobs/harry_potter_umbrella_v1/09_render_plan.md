# Render Plan: Harry Potter Heated Umbrella Video
## (TO BE FINALIZED AFTER BLOCKERS RESOLVED)

---

## RENDER CONFIGURATION (Provisional)

### Model & Method
**Primary Model**: Genjutsu (hf_mult_motion_control)
- Motion control from cleaned reference video
- Character and product from image references
- 8.1 second duration target

**Fallback** (if Genjutsu unable to execute): Seedance omni_reference with video_references (reference) + image_references (stills)

### Resolution Strategy
**Step 1 - 480p Test Render** (MUST DO FIRST)
- Cost: ~12 credits
- Purpose: Verify speed, motion quality, emotion, consistency before spending on upscale
- Timeline: 1-2 minutes render time
- Output: H.264, 9:16, 480p

**Step 2 - Quality Check (480p)**
- Extract frames at 10 fps and 20 fps (fast segments)
- Run pose.py to verify 3.2 steps/s maintained
- Run compare.py vs. reference to check motion alignment
- Verify emotion/smile timing in 20 fps crops
- Check product consistency and design accuracy
- Check background (no recomposition, no scene changes)
- **DECISION POINT**: PASS or FAIL?
  - If PASS: proceed to Step 3 (upscale)
  - If FAIL: identify fix and re-render

**Step 3 - 1080p Upscale** (IF 480p PASSES)
- Cost: ~6 credits
- Topaz or equivalent upscaler: H.264 yuv420p 1080p
- Output: 9:16, 1080p H.264

**Step 4 - Final QA Check (1080p)**
- Spot-check a few 20 fps crops of face and product
- Verify no watermarks, text, or artifacts from upscaling
- Check sharpness and detail retained
- **FINAL**: Deliver with QA report

**Total Cost**: ~18 credits (480p + upscale)

---

## CLIP PLAN (DEPENDS ON DECISION)

### OPTION A: Single Continuous Shot (RECOMMENDED)
**Configuration**: One 8.1-second clip
- Start still: Opening pose (calm, standing, umbrella overhead)
- Motion: Continuous from start to end, all in NYC street location
- No hard cuts, no scene recomposition
- Beats flow naturally: opening → build → peak approach → transition → close

**Render**:
- One Genjutsu render, 8.1s
- Motion reference: cleaned reference video (motion timing only)
- Image references: start still, approach pose still, product still, closing still
- Result: Single 8.1s video file

**Cost**: ~18 credits (480p + upscale)
**Timeline**: 1-2 hours (approval + render + QA)

---

### OPTION B: Two-Clip Method (IF NEEDED FOR CONTINUITY)
**Configuration**: Clip A (4s) + Clip B (4.1s forward extension)

**Clip A** (0-4s):
- Start still: Opening pose
- Beats: Opening (0-1s) → Build (1-2.3s) → Fast approach (2.3-3.8s)
- End frame: Character mid-approach or at fast window end
- Motion reference: cleaned reference video (0-3.8s)
- Image references: start still, approach pose still, product still

**Clip B** (4s-8.1s, forward extension):
- Start frame: Clip A's end frame
- Mode: video_extension, forward
- Beats: Transition (3.8-5.5s) → Close (5.5-8.1s) + ~0.5s continuation
- End frame: Character with satisfied expression, umbrella overhead
- Motion reference: cleaned reference video (3.8-8.1s)
- Image references: Clip A result, closing pose still, product still

**Render**:
- Clip A: Genjutsu 4s, 480p test → check → 1080p
- Clip B: Genjutsu video_extension 4s, 480p test → check → 1080p
- Post: Join clips with ffmpeg; check seam (should be seamless if well-timed)

**Cost**: ~36 credits (2 × 480p test + 2 × 1080p upscale)
**Timeline**: 2-3 hours (render both clips, check seam, deliver)

**Use Case**: If single clip cannot maintain smooth motion through all 8.1s, or if model struggles with multi-beat structure

---

## MEDIA REQUIREMENTS (BEFORE RENDER)

### Image References (All Required)
1. **Start Still** (opening pose)
   - Character standing calm, holding umbrella overhead
   - NYC street background, rainy, wet pavement
   - Shoulder width ~31% (starting frame distance)
   - File: [START_STILL_MEDIA_ID]

2. **Fast Approach Pose Still** (mid-stride)
   - Character in running stride (one foot off ground or just leaving contact)
   - Forward lean 5-10°
   - Arms on umbrella handle, 100-120° elevation
   - Bright smile visible (or about to emerge)
   - Same NYC street background
   - File: [APPROACH_POSE_MEDIA_ID]

3. **Product Image** (Harry Potter umbrella)
   - Close-up or medium shot of umbrella dome
   - Design clearly visible: "HARRY POTTER" text in gold, lightning bolt, decorative band
   - Interior glow visible (heating element)
   - Transparent rain shield showing design
   - File: [PRODUCT_STILL_MEDIA_ID]

4. **Closing Pose Still** (end frame)
   - Character with satisfied expression, umbrella overhead
   - Rainy NYC street with buildings, yellow taxi visible
   - Relaxed, composed stance
   - Same setting as start still
   - File: [CLOSING_POSE_MEDIA_ID]

### Video References (All Required)
1. **Cleaned Reference Video**
   - Source: /root/.claude/uploads/5a0f520f-9379-5ad4-9adf-f97f1459a51d/edaea8de-IMG_1839.mov
   - Cleaned: All text ("BARBIE: Girl's RUN"), overlays, and character removed
   - Preserved: Motion timing, camera sway, handheld style, beat structure
   - File: [CLEANED_REFERENCE_MEDIA_ID]

---

## PROMPT SPECIFICATIONS

### Core Prompt Structure
1. **Header**: "One continuous handheld 9:16 vertical phone video, 8.1 seconds, no hard cuts [OR: with minimal cuts in same location]. Motion driven by cleaned reference timing; character, outfit, and product from image references only."

2. **Image Reference List**: Start still, approach pose, product, closing pose (with media_ids)

3. **Video Reference**: Cleaned reference video (media_id)

4. **Cast**: "One woman (character), 20s-30s, long dark brown hair, black coat, burgundy/gold scarf (Harry Potter colors), brown leather bag, black boots. Same person throughout. 3-6 background pedestrians (NYC street), each with own action, not cloned. Zero reference people."

5. **Product**: "Harry Potter heated umbrella: dark navy dome with gold 'HARRY POTTER' text at top, gold lightning bolt, decorative gold band, transparent rain shield, interior golden glow. Identical in every frame. Never pink. Never bubble dome. Held in both hands, bare hands, throughout."

6. **Timestamped Beats** (8 beats total):
   - 0.0-1.0s: Opening calm confident hold
   - 1.0-2.3s: Building engagement
   - 2.3-3.8s: FAST APPROACH (3.2 steps/s, ~1-2m forward, bright joy)
   - 3.8-5.5s: Reactive engagement
   - 5.5-8.1s: Satisfied close
   - Each beat includes: camera action, body position, umbrella work, expression, background details, duration

7. **Background Rules**:
   - NYC rainy street: wet pavement, buildings, yellow taxis, Empire State Building visible
   - Soft diffuse rainy daylight (no harsh shadows)
   - Muted colors (not oversaturated)
   - 3-6 unique background pedestrians (not cloned)
   - 4K sharp focus throughout
   - No text overlays, no watermarks

8. **Realism Requirements**:
   - "Real handheld phone footage, not AI-generated"
   - "Natural skin texture with pores and asymmetry"
   - "Deep phone-like focus, slight handheld sway"
   - "Wet pavement with realistic reflections"
   - "Background people moving naturally, each with their own action"
   - "No morphing, no plastic look, no CGI sheen"

9. **Do-Nots**: Extensive list including:
   - No text, captions, watermarks
   - No music or audio
   - No pink or oversized umbrella
   - No gloved hands
   - No reference person faces
   - No frozen background people
   - No hard cuts to different locations
   - No exaggerated expressions or motion

---

## SUCCESS CRITERIA (Post-Render QA)

### Speed ✅
- [ ] Pose.py confirms 3.2 steps/s during approach beat (2.3-3.8s)
- [ ] Shoulder width change matches reference (~31% → 26%, +3 points in fastest window)
- [ ] Approach window identified at 2.8-3.3s
- [ ] Overall duration is ~8.1s (not stretched or compressed)

### Emotion ✅
- [ ] 20 fps frames during approach beat (2.3-3.8s) show smile emergence
- [ ] Smile visible and bright (not exaggerated, not too subtle)
- [ ] Emotion arc matches beat sheet: calm → building → peak joy → reactive → satisfied
- [ ] No expression drift between clips

### Background ✅
- [ ] Single NYC street location maintained throughout (no recomposition)
- [ ] No hard cuts between different backgrounds
- [ ] Wet pavement, buildings, Empire State Building consistent
- [ ] Background people visible (3-6 count), each with own action, not cloned/frozen

### Product ✅
- [ ] Harry Potter umbrella design identical in every frame
- [ ] Never reverts to pink or bubble dome design
- [ ] Text "HARRY POTTER" readable and visible
- [ ] Interior glow visible (heating element effect)
- [ ] Product scale consistent (not oversized)
- [ ] Bare hands holding handle (no gloves, five fingers visible)

### Camera ✅
- [ ] Handheld sway present throughout (mild, not excessive)
- [ ] No zoom or push (camera relatively locked)
- [ ] 9:16 aspect ratio maintained
- [ ] Phone-like compression and grain visible
- [ ] Natural motion blur on fast moves

### Character ✅
- [ ] Same character throughout (no face drift)
- [ ] Outfit consistent (black coat, burgundy scarf, brown bag, black boots)
- [ ] No reference person features visible
- [ ] Natural athletic body (not exaggerated)
- [ ] Skin texture realistic (not waxy or plastic)

### Text & Audio ✅
- [ ] NO on-screen text (except product text on umbrella)
- [ ] NO watermarks, captions, or overlays
- [ ] NO music or background soundtrack
- [ ] NO comment UI or status bar elements
- [ ] Silent render (audio to be added separately if needed)

### Clips & Cuts ✅
- [ ] No hard cuts between different backgrounds (unless intentional multi-shot)
- [ ] If two-clip method used: seam is smooth, no jump or recomposition
- [ ] Timing flows naturally through all beats

---

## COST ESTIMATE

### Option A: Single Continuous Shot (RECOMMENDED)
| Item | Credits | Notes |
|------|---------|-------|
| Reference cleaning (AI video edit) | ~15 | flux_3_video_edit to remove text/character |
| Stills creation (~4 stills) | ~10-15 | Generate start, approach, closing, product stills |
| Genjutsu 480p test (8s) | ~12 | Motion control render |
| 480p QA (tools, no credits) | 0 | Frame extraction, pose.py, compare.py |
| Upscale to 1080p (480p → 1080p) | ~6 | Topaz or equivalent |
| Final QA (tools, no credits) | 0 | Spot check upscale quality |
| **TOTAL** | **~43-48** | Dependent on still generation cost |

### Option B: Two-Clip Method (Forward Extension)
| Item | Credits | Notes |
|------|---------|-------|
| Reference cleaning | ~15 | Same as Option A |
| Stills creation | ~10-15 | Same as Option A |
| Clip A: Genjutsu 480p (4s) | ~12 | First half |
| Clip A: Upscale to 1080p | ~6 | First half |
| Clip B: Genjutsu 480p (4s) | ~12 | Forward extension |
| Clip B: Upscale to 1080p | ~6 | Forward extension |
| Join + final QA | 0 | ffmpeg join, spot check seam |
| **TOTAL** | **~61-66** | Higher cost due to 2 renders |

---

## TIMELINE ESTIMATE

### Option A: Single Shot
1. User clarifications & decisions: 10 min (async)
2. Generate & approve stills: 1 hour
3. Clean reference video: 30 min + processing
4. Finalize prompt: 10 min
5. Render 480p test: 2 min
6. 480p QA analysis: 20 min
7. Upscale to 1080p: 2 min
8. Final check: 10 min
9. **Total elapsed: ~2.5 hours** (not counting async user decisions)

### Option B: Two-Clip Method
1-5. Same as Option A
6. QA Clip A: 20 min
7. Render Clip B (forward extension): 2 min
8. QA Clip B: 20 min
9. Join clips & check seam: 10 min
10. Final check: 10 min
11. **Total elapsed: ~3.5 hours**

---

## ASSUMPTIONS & RISKS

### Assumptions
1. **Reference cleaning will preserve motion timing** (no stretching or shifting)
2. **Genjutsu will obey the motion control** without deviating significantly
3. **Character still will anchor the generation** (no drift to reference person)
4. **Product image will prevent design changes** (no reversion to pink umbrella)
5. **Single NYC location will prevent background recomposition** (no scene changes mid-clip)

### Residual Risks (Cannot Guarantee Model Obedience)
1. **Speed Drift**: Model may slow down or speed up despite measured speeds in prompt
   - Mitigation: Verify with pose.py immediately; re-render if needed
2. **Product Design**: Model may try to match reference umbrella size/shape
   - Mitigation: Attach product image to all frames; use strong negative "never pink, never oversized"
3. **Background Recomposition**: Model may change background at beat boundaries
   - Mitigation: Use single continuous location; avoid multi-cut structure
4. **Expression**: Model may exaggerate or underplay emotions
   - Mitigation: Include specific guidance ("bright but natural smile, not theatrical"); verify in 20 fps crops
5. **Cut Timing**: Events may fire earlier or later than prompted
   - Mitigation: Check against reference in post-render; re-time with ffmpeg if needed (<1 credit)
6. **Multi-Beat Continuity**: Long prompts with many beats can cause model to drop constraints
   - Mitigation: Break into two-clip method if single-clip shows fatigue/drift

### Fallback Options
- If Genjutsu cannot execute: Use Seedance omni_reference instead (may lose motion fidelity)
- If two-clip method has bad seam: Re-render one clip with adjusted start still
- If product keeps reverting: Regenerate with only product image, no reference video

---

## DELIVERABLES

### Primary Deliverable
- **Video**: 1080p H.264 yuv420p, 9:16 aspect ratio, ~8.1 seconds, silent
- **Format**: MP4 or WebM
- **Filename**: `harry_potter_umbrella_v1_1080p.mp4`

### Documentation
- **QA Report** (`qa_1/report.md`): Post-render analysis
  - Speed verification (pose.py analysis)
  - Emotion timing (smile/laugh onsets)
  - Background consistency check
  - Product accuracy confirmation
  - Character consistency verification
  - Text/watermark scan
  - Overall PASS/FAIL verdict
  - Any fixes needed

- **Comparison Images**: Side-by-side reference vs. render at key timestamps
  - 1.0s (opening)
  - 2.8s (fastest approach window)
  - 5.5s (closing)

---

## NEXT STEPS

### Before Render Can Begin:
1. ✅ Obtain user decisions (shot structure, character approval)
2. ✅ Generate and collect 4 stills (start, approach, closing, product)
3. ✅ Clean reference video and upload
4. ✅ Finalize prompt with all media_ids
5. ✅ Get cost quote from Higgsfield
6. ✅ User approves final cost and credits
7. ✅ Confirm GO/NO-GO from render-gatekeeper

### During Render:
1. Submit Genjutsu job with final prompt and media
2. Monitor for errors/rejections
3. Download 480p result
4. Run QA tools immediately

### After Render:
1. Analyze post-render QA
2. If PASS: upscale to 1080p; deliver with report
3. If FAIL: identify issue; regroup fixes; re-render
4. Final QA check on 1080p
5. Deliver video + documentation

---

## SIGN-OFF

**Render Gate Status**: 🔴 **NO-GO** (Blockers remain)

**Ready to Proceed When**:
- [ ] User decisions confirmed
- [ ] All 4 stills generated and approved
- [ ] Reference cleaned and uploaded
- [ ] Prompt finalized with media_ids
- [ ] Cost approved
- [ ] Render-gatekeeper gives GO

**Estimated Credits**: 43-48 (Option A) or 61-66 (Option B)
**Estimated Timeline**: 2.5-3.5 hours
**Target Delivery**: 1080p silent video + QA report

