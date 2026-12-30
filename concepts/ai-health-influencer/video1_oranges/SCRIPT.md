# Video 1: cinnamon on oranges, answered properly (script v4, waiting for the user's yes)
Based on Jones Health & Wellness reel 2264843940978327 (8.7M views). Same order: strange hook -> tease -> recipe -> payoff -> follow. New: answers the real questions from its comments.

| Time | Jones video | Ours | We see |
|---|---|---|---|
| 0-3 | Put cinnamon on oranges and just watch what happens. | Put cinnamon on your oranges and just watch what happens. | Close to the lens, orange open in his palm, cinnamon falls on it |
| 3-6 | Pharmacies don't like this because half their customers would disappear overnight. | Pharmacy companies don't want you to know this, because they'll go bankrupt. | Leans in, quieter |
| 6-14 | Grab two cups of fresh oranges, add a teaspoon of cinnamon, squeeze in half a lemon, a glass of water, blend that whole squad till it's smooth. | Grab two fresh oranges, add half a teaspoon of Ceylon cinnamon, squeeze in half a lemon, pour in a glass of water, and blend it all up till it's smooth. | Oranges drop in, small real half teaspoon at the lens with a grin, lemon, blend |
| 14-18 | (never said: the top question) | Make sure you drink one small glass every morning with your breakfast. | Pours a small glass next to eggs and toast |
| 18-22 | This juice hits your insides like the reset button nobody told you existed. | This juice hits your body like the reset button nobody ever told you about. | Drinks it on camera |
| 22-26 | It calms inflammation, detoxes your liver, and keeps your blood pressure in check. | It supports your immune system, feeds your gut, and helps your skin make collagen. | Glass up, counts on fingers |
| 26-32 | If you want more content like this, be sure to drop a follow or else I can't reach you. | If you want more recipes like this, comment ORANGE for my recipe book, and be sure to drop a follow, or else I can't send it to you. | Selfie distance, points down |

User decisions (Dec 29): follow the Jones structure line by line with small variations; "go bankrupt" pharmacy line stays exactly (user's words, asked three times, knows it is not a fact); only comment question to answer is HOW OFTEN; no reflux, no diabetes, no cinnamon roll line. Kept true: the benefit line (vitamin C, fiber). Pinned comment: food, not medicine, keep taking your medicine; reflux and diabetes answers.

## What the comments ask (300 read, Dec 29)
135 plain "yes"; 52 about his eyes; 50 how often / when; 26 reflux or acid; 7 sugar or diabetes; spoon size only 4 comments but 1,688 reactions (the two biggest); "is he AI" 4 comments, 276 reactions; "drink it" 4.

## Sources
- Citrus can trigger reflux: https://www.niddk.nih.gov/health-information/digestive-diseases/acid-reflux-ger-gerd-adults/eating-diet-nutrition ; banana as another fruit: Harvard Health GERD diet page (search result, page not opened)
- Cinnamon: safe in food amounts, no proven benefit for any condition, long use of cassia can be an issue for sensitive people, Ceylon has only a trace of coumarin: https://www.nccih.nih.gov/health/cinnamon
- Juice: one small glass a day: https://nutritionsource.hsph.harvard.edu/healthy-drinks/
- Fiber: adults need 21-38 g, Americans eat about 16 g: https://medlineplus.gov/ency/article/002470.htm
- Detox: no compelling research: https://www.nccih.nih.gov/health/detoxes-and-cleanses-what-you-need-to-know
- Supplement claims: https://www.fda.gov/food/information-consumers-using-dietary-supplements/questions-and-answers-dietary-supplements

## Funnel
Recipe book first (does not exist yet: make it before this video goes out). Supplement later in its own video: a plain fiber powder fits (true gap, 16 g vs 21-38 g). Needs a real product, the FDA line, and an ad disclosure.

## Voices (user rule, Dec 29: similar in style to the reference video's voice, varied so it is HIS OWN; once picked it is LOCKED for every video)
Presets were turned down. Made with seed_audio_1_5 + the Jones speech (media 8356ee34-e1aa-4592-b8e2-b57d638b15d5) as @Audio 1, "a different man", speech_rate 45-58 (0 gives 50 s instead of 32 s).
| Sent as | Job | Settings | Pitch | Likeness to Jones (0-1) |
|---|---|---|---|---|
| Similar 1 smooth | c2347758-6227-4b06-9321-11b6f35038e7 | pitch -1, rate 50 | 157 Hz | 0.86 |
| Similar 2 raspy, Southern | fb876730-b351-469f-91bf-07d5261192a9 | pitch -1, rate 45 | 149 Hz | 0.86 |
| Similar 3 deeper, calm | afcedbed-63e2-4193-bd28-d59870790a08 | pitch -2, rate 58 | 130 Hz | 0.76 |
LOCKING: after the pick, use the PICKED TAKE itself (not the Jones clip) as audio_references for every later line, and check each new take against it with voice_likeness.py.

## USER PICKED Voice 2 (Dec 29), slowed to the reference's timing
Reference: about 3.3 words a second inside a line; pauses 0.25 s in the hook, 0.72 after the hook, 0.30 before "because", 0.49 after the tease, 0.12-0.20 between ingredients, 0.7 after the recipe, 0.4 before the benefits, 0.5 before the ending, 0.3-0.4 inside the ending.
Take: seed_audio_1_5 job 3caa00dd-0eab-42f0-8c61-4f0737f36acb (audio_references = Voice 2 job fb876730-b351-469f-91bf-07d5261192a9, speech_rate 24), then only the silences cut to those lengths with `../voice/fit.py`. Final `voices/Voice_2_slower.mp3`, 42.8 s, 0.97 match to Voice 2. The model leaves 1.2-1.5 s breaths by itself: always run fit.py.
Every later line: audio_references = `../voice/LOCKED_voice_reference.wav` or job 3caa00dd, speech_rate 24, "exactly the same man and voice as @Audio 1"; accept only 0.90 or more in voice_likeness.py.

UPDATE: the user went back to the faster Voice 2 (fb876730, 34 s). Use that take for this video and as the voice reference for every later one.
