# Loophole report (pre-render audit of the previous plan, then the fixes)
| Check | Result before | Fix / status |
|---|---|---|
| A Speed | FAIL earlier (walk, 2.1 steps/s vs 3.4). Running render was OK but 4.9 steps/s partly from the cut | Prompt now states about 4 steps in 1.0 s, about 4 m (reference: 5 steps in 1.47 s, 3.4 steps/s). PASS on paper; verify with pose.py after render |
| B Emotion | FAIL earlier (smile at 5.5 s vs 2.5 s). Prompt had no expression timeline | Emotion arc in prompt: neutral focused -> small smile 1.2 s -> big smile 2.0 s -> laugh 2.8 s (reference: smile 2.5 s, laugh 3.0 s). PASS on paper |
| C Background constant | FAIL: start still had a different camera angle and shelf layout than the other stills; the close-up had a different background; model re-composed at 0.88 s | All three stills regenerated from ONE base (0c5cbba7): same camera, shelf layout, signs, bay, shoppers. Checked side by side. PASS |
| D No hard cuts | FAIL (cuts at 0.88 s and 3.21 s) | Start at the pull moment (no reach beat), start still and refs share one layout, single 4 s clip. Verify with cuts.py |
| E Product | PASS: box job d869a2c0 attached, wordmark readable in the close-up still | check in render |
| F Store realism | PASS in stills: one small bay, mixed products, two signs, banner spelled correctly, gap visible in pull and run stills, 3 shoppers | check in render |
| G Character | FAIL earlier (bodybuilder legs). Stills regenerated with natural legs | PASS, slightly athletic but normal; check in render |
| H Camera | PASS: same cart rail position in all stills | |
| I Pose stills | PASS: pull, run and close-up stills made; WAITING FOR USER APPROVAL | |
| J Text/audio | PASS: silent, no text | |
| K Credits | 12 credits at 480p, balance about 1,300 | needs user approval |
| L Read-back | Beat sheet with speed, distance, emotion in 02 to 04 and 07 | shown to user |
Open risks: the model may still compress or slow the jog; the pull-start drops the reference's opening reach (it caused the cut). Fallback: clip A then forward extension.
VERDICT: CONDITIONAL GO. Render only after the user approves the three stills and the 12-credit estimate.
