# Render Prompt Template: Harry Potter Heated Umbrella Video
## (INCOMPLETE - Awaiting Reference Cleaning, Product Still, and Key Decision Points)

---

## BLOCKING ISSUES - Cannot Finalize Prompt Until These Are Resolved

### BLOCKER 1: Reference Video Cleaning Required
**Status**: INCOMPLETE
**Issue**: Reference video contains:
- Barbie actress (real person - cannot feed to generation)
- "BARBIE: Girl's RUN" text overlay
- Comment UI and engagement elements

**Per CLAUDE.md Rule**: "Never feed the reference's people into a generation. The user's direct instruction overrides the older 'never feed the reference clip' rule for Genjutsu motion transfer; still clean the clip first (captions, handles, app UI) and check every render for any trace of the reference person's face or body."

**Action Needed**:
1. Choose cleaning method (recommend: AI video edit with flux_3_video_edit to remove text, character, and overlays while preserving motion)
2. Upload cleaned reference to Higgsfield media
3. Confirm cleaned reference at full resolution shows NO text, NO Barbie actress, motion preserved
4. Get media_id of cleaned reference for use in render

**Credits**: ~15 credits if using flux_3_video_edit (estimated)

---

### BLOCKER 2: Product Image/Still Required
**Status**: MISSING
**Issue**: Character still provided shows Harry Potter umbrella, but we need a standalone product image for image_references role in Genjutsu.

**Requirements**:
- Clean shot of the Harry Potter heated umbrella (dome visible, text readable, interior glow visible)
- 9:16 aspect ratio or close-up that can be framed
- Matching lighting and setting to character still (rainy NYC street)
- Shows design detail: gold "HARRY POTTER" text, lightning bolt, decorative band, interior glow

**Action Needed**:
1. Generate or provide product still of Harry Potter umbrella
2. Upload to Higgsfield media
3. Get media_id for use as image_references in render

**Current Source**: Extract from character still or generate new still of product only

---

### BLOCKER 3: Shot Structure Decision
**Status**: AWAITING USER DECISION
**Issue**: Reference has 6+ hard cuts between multiple locations. Our character still shows ONE setting (NYC street). 

**Options**:
- **Option A (RECOMMENDED)**: Single continuous shot
  - All action in same NYC street location
  - Smooth handheld motion throughout
  - Render as one 4-5s clip OR two clips using 2-clip method (clip A, forward extension clip B)
  - Timing: May adjust slightly from reference's 8.1s due to fewer/no recompositions
  - Complexity: Lower; better consistency
  
- **Option B**: Multi-shot structure
  - Preserve hard cuts from reference (3-4 cuts in final video)
  - Each cut = new framing or angle in same NYC location
  - Requires separate stills for each shot (start, beat 1, beat 2, beat 3, closing)
  - Complexity: Higher; more renders needed

**Question for User**: Which approach do you prefer?

---

### BLOCKER 4: Key Beat Stills Not Yet Approved
**Status**: PENDING USER REVIEW
**Stills Needed**:
1. **Start Still** (0.0s): Character in calm confident pose holding umbrella, NYC street background, rainy
2. **Fast Approach Still** (2.8s): Mid-stride pose during 3.2 steps/s running, forward lean, arms on umbrella handle, Harry Potter outfit
3. **Closing Still** (8.0s): Character with umbrella in final pose, satisfied expression, rainy NYC street background
4. **Product Still** (optional but recommended): Umbrella only, showing design details

**Action**: Generate and approve these stills before render

---

## PROVISIONAL PROMPT TEMPLATE
**(To be finalized once blockers are resolved)**

---

### HEADER / SHOT DESCRIPTION

**Shot Type**: One continuous handheld 9:16 vertical phone video, 8.1 seconds total, no hard cuts (or minimal cuts all within same NYC street location).

**Motion Reference**: Cleaned reference video [MEDIA_ID - awaiting upload] drives the motion timing, pacing, and camera style only. Identity, outfit, and product come from image references.

**Visual Style**: Real handheld phone footage, not AI-generated. Soft flat rainy-day light. Muted natural color. Natural skin texture. Deep focus sharp background. Background shoppers moving naturally. No captions, no music. Bare hands. Product consistent in every frame.

---

### IMAGE REFERENCES

**Image 1 - Character Start Pose** (pending approval):
- Role: Woman, Harry Potter outfit character
- Description: Standing calm and confident, holding umbrella overhead with both hands, rainy NYC street background
- File: [START_STILL_MEDIA_ID]

**Image 2 - Fast Approach Pose** (pending approval):
- Role: Woman mid-stride, running/jogging pose
- Description: One foot off ground (or just left contact), forward lean, arms elevated on umbrella handle, dynamic athletic energy, same NYC street background
- File: [APPROACH_STILL_MEDIA_ID]

**Image 3 - Product: Harry Potter Heated Umbrella** (pending approval):
- Design: Dark navy/black dome with gold "HARRY POTTER" text at top, gold lightning bolt symbol, decorative gold band, transparent rain shield, interior golden glow from heating element visible
- File: [PRODUCT_STILL_MEDIA_ID]
- **Critical**: Must attach to EVERY frame of render; product never changes design or size

**Image 4 - Closing Pose** (pending approval):
- Role: Woman with satisfied composure
- Description: Holding umbrella in final position, rainy NYC street with buildings and yellow taxi visible, end-of-sequence pose
- File: [CLOSING_STILL_MEDIA_ID]

**Video 1 - Motion Reference** (pending cleaning):
- Role: Motion control guide for Genjutsu
- File: [CLEANED_REFERENCE_MEDIA_ID]
- **Critical**: Must be cleaned of all text, overlays, and Barbie actress before upload
- Usage: Motion timing, camera sway, handheld style, beat structure

---

### CHARACTER & CAST

**Primary Character**: 
- One woman, 20s-30s, long dark brown hair
- Outfit: Black coat, burgundy/gold striped scarf (Harry Potter colors), brown leather bag, black boots
- Expression: Starts calm, builds to bright energetic joy during main beat, closes with satisfaction
- Hands: Always bare (no gloves); five fingers visible
- Same person in every frame; anchor all stills to original character image, not to previous renders

**Background People**: 
- 3-6 New York street pedestrians, each with their own action
- No one frozen, cloned, or cropped at frame edges
- Different clothing colors and body types
- Examples: person with shopping bags walking, person checking phone, person waiting, etc.
- Correct shadows and scale

**NOT in render**: 
- Reference video's man in black coat (not part of our story)
- Reference video's Barbie actress (not our character)

---

### PRODUCT & PROPS

**Product: Harry Potter Heated Umbrella** (must match Image 3 exactly)
- **Design**: Dark navy/black dome with gold decorative elements
- **Top**: "HARRY POTTER" text in gold at apex
- **Symbol**: Lightning bolt in gold
- **Band**: Decorative gold border around middle (Marauder's Map or castle design)
- **Rain Shield**: Transparent, shows interior design clearly
- **Interior Glow**: Golden/warm light from heating element visible inside dome
- **Handle**: Dark (wood or matte material), held in both hands throughout
- **Consistency**: IDENTICAL in every frame. Never changes to pink. Never changes to bubble dome. Same size, same design, same glow throughout. Not inflatable. Not oversized.

**Hand Position**: Both hands on handle, bare hands (no gloves), held overhead covering character's head and upper body

---

### TIMESTAMPED BEATS

**(Measurements from reference at 10 fps and 20 fps for fast segments; motions described with MEASURED speeds and distances)**

#### **0.0-1.0s: OPENING - Calm Confident Hold**
- **Camera**: Handheld locked position, slight sway, character centered in frame
- **Character Position**: Standing on wet NYC street pavement, feet hip-width apart, weight balanced
- **Umbrella**: Held overhead in both hands, dome covers head and upper body, still and steady
- **Torso**: Upright with slight forward tilt (2-3°), calm and stable
- **Arms**: Both arms at ~120° elevation, hands on handle, sustained hold
- **Head**: Neutral position, slightly tilted looking at/past umbrella, calm expression
- **Legs**: Standing, no motion, feet planted
- **Expression**: Calm confidence, composed, slight interest in product. Neutral or slight smile.
- **Background**: Wet paved NYC street, buildings visible, rain/wet conditions, 3-4 background pedestrians going about their own actions in soft rainy light
- **Duration**: 1.0 second, no motion

#### **1.0-2.3s: BUILD - Increasing Engagement**
- **Camera**: Slight handheld sway continues, stable framing
- **Character Movement**: Minor weight shifts and repositioning, beginning to transition into motion
- **Umbrella Work**: Subtle rotation and angle adjustments, still held overhead
- **Torso**: Forward lean increasing gradually (2-5°), more engaged posture
- **Arms**: 100-120° elevation, hands adjusting on handle, increasing dynamic engagement
- **Head**: Forward tilt increasing, eyes on product/ahead
- **Legs**: Standing with subtle weight transfer, preparing for motion, feet still planted
- **Expression**: Becoming more engaged and animated. Slight smile forming.
- **Energy**: Building from calm opening to readiness
- **Background**: Same NYC street, rain visible on pavement, background pedestrians continue own activities
- **Duration**: 1.3 seconds, gradual build

#### **2.3-3.8s: PEAK - FAST APPROACH & DYNAMIC JOY** ⭐ **CRITICAL BEAT**
- **Camera**: Handheld phone sway maintained; camera relatively stable as subject moves toward it
- **Character Movement**: RUNNING/JOGGING forward toward camera
  - **Speed**: **3.2 steps per second** (measured from reference)
  - **Distance**: Approximately **1-2 meters forward** during this 1.5-second window
  - **Step Pattern**: Jogging stride (one foot always planted, not full sprint)
  - **Shoulder Width Approach**: Visibly closes from ~31% to ~26% (significant forward progress)
  - **Fastest window**: 2.8-3.3s shows +21 shoulder width points (peak approach speed)
  - **Foot Contact**: Rolling contact; steps visible in gait
  
- **Umbrella**: Held overhead throughout, never released, both hands on handle
  - Maintains dome position while moving
  - Minor adjustments for momentum but held aloft
  - Design and glow consistent

- **Torso**: Forward lean **increases to 5-10°** (dynamic, responding to running momentum)
  - Slight forward flex, athletic posture
  - Responsive to movement, not stiff

- **Arms**: Maintained at **100-120° elevation** with dynamic motion (responding to stride)
  - Both hands on handle throughout
  - Arm position changes slightly with gait (natural running motion)

- **Head**: Looking forward with determined focus
  - Eyes ahead toward destination
  - Head responds naturally to running motion (slight bob with gait)

- **Legs**: Running stride pattern
  - **~5 steps in 1.5 seconds** (consistent with 3.2 steps/s)
  - Forward motion on each stride
  - One foot always in contact (not full leap)
  - Natural athletic gait

- **Expression**: **BRIGHT, ENERGETIC JOY**
  - **Smile emerges**: Around 1.8-2.0s, before the fastest approach window
  - **Smile Size**: Broad, eye-crinkling smile (not small; matching the high energy)
  - **Smile Duration**: Maintained through 2.3-3.8s beat
  - **Laugh Onset**: Likely present during 2.5-3.0s fastest approach (peak joy moment)
  - **Eye Expression**: Eyes engaged, bright (even if partially obscured by umbrella angle)
  - **Overall**: Natural, genuine joy and excitement - like someone who is delighted with the product and the moment
  - **NOT exaggerated or theatrical; natural smile size matching 3.2 steps/s running pace**

- **Energy Level**: **HIGH** - athletic, energetic, playful
  - Genuine excitement about the product
  - Confident, comfortable stride
  - Engaged and present in the moment

- **Background**: NYC street with wet pavement continuing
  - Rain visible (wet reflections)
  - Buildings and storefronts in soft focus background
  - Yellow taxi cab(s) visible
  - 3-4 background pedestrians, each with own movement and direction
  - Street elements: wet curb, reflective pavement, street-level setting

- **Duration**: 1.5 seconds
- **Note**: This is the emotional peak and primary product engagement moment. Everything hinges on accurate speed (3.2 steps/s, not slower), visible joy, and confident umbrella handling.

#### **3.8-5.5s: TRANSITION - Reactive Engagement**
- **Camera**: Handheld sway, following character through scene changes
- **Character Movement**: Mixture of walking, possible reaching, and umbrella adjustments
  - Slower than peak beat but still engaged
  - Continuing forward motion at moderate pace (slower than 3.2 steps/s)
  - Some pausing or repositioning as scene changes occur

- **Umbrella**: Held aloft with active manipulation
  - Possible angle adjustments
  - Both hands maintain contact
  - Design consistent

- **Torso**: Variable lean (-14° to +4° range indicates dynamic response)
  - Responding to umbrella work and scene changes
  - Some backward tilt (reaching motion) visible
  - Overall moving through space with purpose

- **Arms**: Variable position (60-130° range)
  - More dynamic arm work than opening beat
  - Responding to umbrella adjustments and movement

- **Head**: Variable position, still engaged with product
  - Responding to actions and scene transitions

- **Legs**: Mixture of walking and standing
  - Forward motion present but less urgent than peak beat
  - Feet in contact with pavement

- **Expression**: Engaged, possibly reacting to environmental change (rain)
  - Smile continues from prior beat (possibly waning slightly)
  - Alert and responsive
  - Natural reactions to weather and product interaction

- **Environment Change**: Transition visible from initial street setting to continued rainy NYC street
  - Rain more prominent (wet pavement, rain streaks visible)
  - Buildings and taxi cabs remain visible
  - Soft rainy daylight continues

- **Background**: NYC street elements, background pedestrians continuing own activities

- **Duration**: 1.7 seconds
- **Note**: Connecting beat between peak excitement and closing satisfaction; dynamic but slightly more grounded

#### **5.5-8.1s: CLOSING - Satisfied Confidence**
- **Camera**: Handheld sway maintained, relatively stable framing
- **Character Movement**: Final movement/pose settling
  - Less dynamic than peak beat
  - Standing or final stride position
  - Settling into comfortable end pose

- **Umbrella**: Held in final position overhead
  - Both hands on handle
  - Dome maintained
  - Design and glow consistent to final frame

- **Torso**: Settling into comfortable position
  - Some variation (10° lean range) but moving toward neutral/stable
  - Upright or slightly forward tilt by end
  - Responsive but controlled

- **Arms**: Sustaining umbrella hold at 100-120°
  - Maintained position through closing seconds
  - Final frame holds arm position steady

- **Head**: Looking forward or at product
  - Eyes engaged with moment or beyond
  - Calm, satisfied expression

- **Legs**: Standing or final stride
  - Feet planted by end
  - No more major motion
  - Settled stance

- **Expression**: Satisfied Confidence
  - Warm, genuine smile (product successfully used and appreciated)
  - Composed, present, comfortable
  - Eyes engaged, calm
  - Not exaggerated or over-energetic
  - Natural contentment with product interaction

- **Final Frame**: Character with umbrella overhead, rainy NYC street background visible
  - Empire State Building or NYC landmarks visible in background
  - Yellow taxi cabs visible
  - Wet pavement and urban setting
  - Rain visible (wet conditions)
  - Other pedestrians visible at appropriate scale and distance
  - Held pose shows confident, satisfied engagement with product

- **Background**: Full NYC street scene with rain, buildings, vehicles, and pedestrians
  - 4K sharp detail throughout
  - Soft diffuse rainy daylight
  - Muted colors (not oversaturated)
  - Wet reflections on pavement

- **Duration**: 2.6 seconds

---

### BACKGROUND & SETTING DETAILS

**Location**: NYC street in rainy weather
- Wet paved sidewalk/street
- Historic stone/brick buildings with lit windows
- Street-level commercial settings
- Urban canyon feeling (tall buildings visible)
- Visible landmarks: Empire State Building in background, yellow taxi cabs
- American flag visible (optional, if visible in building/setting context)

**Lighting**: 
- Soft diffuse light from overcast/rainy conditions
- No harsh shadows
- Wet surfaces show natural reflections
- Muted, natural color (not oversaturated)
- Matching light on character and background

**Weather**: 
- Rain visible throughout (not dry to rainy transition; wet throughout or consistently rainy)
- Wet pavement with reflections
- Possible light rain streaks visible

**Background Activity**:
- 3-6 pedestrians, each with own action and direction
- None frozen or cloned
- Different clothing and body types
- Proper scale and shadows
- Examples: shopping bags, checking phone, walking, waiting at storefront
- Nobody cropped at frame edges

**Signs/Text**:
- NO on-screen captions or text overlays
- NO watermarks or app UI
- Product name appears only on umbrella itself
- Background storefronts may show generic NYC business signage (not required to be readable)

---

### CONSTRAINTS & DO-NOTS

**MUST NOT**:
- ❌ Show any text, caption, or on-screen overlay (product name on umbrella only)
- ❌ Include music, background soundtrack, or audio (silent render)
- ❌ Revert to pink or bubble dome umbrella design (must stay dark navy Harry Potter design)
- ❌ Change product appearance between frames (consistency required)
- ❌ Show Barbie actress or reference person's face/body (use own character only)
- ❌ Oversized umbrella dome (heating umbrella scale, not bubble dome scale)
- ❌ Frozen, cloned, or looping background people
- ❌ Exaggerated motion (match measured 3.2 steps/s, not faster)
- ❌ Exaggerated expressions (genuine smile matching energy, not theatrical)
- ❌ Hard cuts between different background settings (all in same NYC street location)
- ❌ Warping, morphing, or unnatural hand/foot positions
- ❌ Plastic, waxy, or CGI-looking skin or surfaces
- ❌ Zoom or push unless present in reference (camera stays relatively locked)
- ❌ Change character appearance or outfit between frames (consistency)
- ❌ Gloved hands (bare hands holding umbrella)

---

### REALISM SPECIFICATIONS

**Real Camera Footage Look**:
- Handheld phone video, not AI-generated appearance
- Mild phone compression and grain
- Natural motion blur on fast moves
- Deep phone-like focus (not portrait blur with bokeh)
- Slight handheld sway throughout
- 4K sharp detail from foreground to far background

**Lighting & Color**:
- Soft flat rainy daylight (no harsh shadows)
- Muted natural color (not oversaturated, no teal-orange grade)
- Matching shadows on character and background
- Wet reflections on pavement (natural)
- Consistent lighting throughout video
- No HDR, no glow, no unnatural color shifts

**Texture & Detail**:
- Natural skin with pores and asymmetry (no waxy, plastic look)
- Real hair with flyaways
- Fabric texture visible on coat and scarf
- Wet pavement texture and wear
- Building textures realistic

**Performance Style**:
- Casual and natural (not posed)
- Genuine emotional responses (not exaggerated)
- Anatomically correct hands (five fingers, natural positions)
- Weight and momentum shown in motion (real physics)
- Reactions grow in small steps (not sudden or over-the-top)

---

## NOTES FOR RENDERING

### Model & Configuration
**Model**: Genjutsu (hf_mult_motion_control)
**Mode**: video_generation with motion control from cleaned reference
**Duration**: 8.1 seconds
**Resolution**: 480p test first, then 1080p for final

### Media References
- **video_references**: [CLEANED_REFERENCE_MEDIA_ID] (motion control only)
- **image_references**: [START_STILL, APPROACH_STILL, PRODUCT_STILL, CLOSING_STILL]

### Expected Cost
*(To be estimated once blockers cleared and all stills generated)*
- 480p Genjutsu 8s test: ~12 credits
- 1080p upscale (if passed): ~6 credits
- Estimated total: ~18 credits (pending actual quotes)

### Quality Checks (Post-Render)
1. Run `pose.py` on render to verify 3.2 steps/s maintained
2. Run `frames.py` at 20 fps on approach beat (2.3-3.8s) to verify smile timing and energy
3. Compare shoulder width approach values vs. reference
4. Verify product design consistency in every frame
5. Check background people movement (not frozen/cloned)
6. Verify no hard cuts between different backgrounds
7. Confirm no text, overlays, or watermarks visible
8. Verify no Barbie actress features visible

---

## STATUS: CANNOT FINALIZE - AWAITING RESPONSES

This prompt template cannot be finalized until:

1. ✅ **Reference analyzed and measured** ← DONE
2. ❌ **Reference cleaned (Barbie actress and text removed)** ← PENDING
3. ❌ **Product image created and approved** ← PENDING  
4. ❌ **Key beat stills created and approved** ← PENDING
5. ❌ **User confirms single-shot vs multi-shot structure** ← PENDING
6. ❌ **Cost estimate obtained from Higgsfield** ← PENDING

**NEXT STEPS**:
1. Address blockers 1-5 above
2. Finalize this prompt template
3. Run loophole checklist
4. Get final GO or NO-GO from render-gatekeeper
5. Only then render (after user approves cost and credits)

