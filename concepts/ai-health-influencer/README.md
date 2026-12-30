# AI health influencer (started Dec 29, its own session, branch `claude/ai-health-influencer`)
User's goal: OUR OWN AI creator who explains food and health, in the format of the viral Facebook AI creators, with many hook variations. No video until the user picks a character and says yes.

## Reference
`ref/jayden_daily_health_chocolate.mp4`: "Stop buying chocolate" -> label proof -> swap -> "Comment YES". Captions: white sans word by word on the chest, key word in white serif italic.

## Research (Dec 29): `research/top20.json` (numbers, links, hook, shots), `research/transcripts/`, `research/strips/`, page source `page/`
- 20 reels, 52.4M views together, max 3 per page. Pages: Jones Health & Wellness (880K followers), Koare Wilder Health, Marcus Bennett, Jaelon Briggs Health, Chef Lucien, Jayden Daily Health, Health With Renee, Jayden wellness, Wade.health; smaller: Jack Beauty, Freya Sage, Kim Health, Healthy with jordan. Herbs With Emily left out (hands and food, looks like a real person).
- What they share: food moves under the face in second 1, a first line that sounds wrong or forbidden, about 33 s, 3.3 words a second, about 10 shots, common ingredients, "comment yes and follow me", e-book link.
- Same script reused with one ingredient changed works (lemon cake 7.9M, orange cake 1.6M three days later).
- NOT to copy: detox, "pharmacies don't like this", baking soda on teeth or skin, "belly fat disappears", body sign = diagnosis.
- AI label can not be read logged out; only Jayden's is confirmed (user's recording).

## Tools and cost (Apify, $0.48 in total)
`laptime/facebook-reels-scraper` = best: $0.0009 a reel with views, reactions, comments, shares, length, SD/HD mp4; `minViews` filters for free; pages as https://www.facebook.com/profile.php?id=ID; set telemetry false. Find pages with `topapi/facebook-search-posts-scraper` (postType video, minReactions, startDate "4 months", queries like "comment YES more recipes like this #usa #health").
faster-whisper: decode with ffmpeg to float32 first (its own loader crashes).

## Characters offered (gpt_image_2_6 high 2k), waiting for the user's pick
- Miss Loretta, 64: aisle f23088b6-4382-4aac-88ec-f362337e33bd, kitchen 19c3afb9-8543-47aa-9a8f-35d61a4e2a3c (recommended)
- Mateo, 38: aisle 5cb686ff-54bf-4536-809a-d5d2e636a9f0, kitchen b3f709ea-d72b-40a4-84a7-fed5770ae3b0
- Nia, 29: aisle 890910b4-bc0f-4ccc-a251-22f4fee6c1b4, kitchen 37d53668-22d7-4e25-af30-22255bd383c5

## USER'S CHARACTER, LOCKED (Dec 29; replaces the three above). Name still open.
- Light-skinned man about 28, freckles, light blue eyes, short chin beard, dark dreadlocks with exactly TWO red ones (picture right), plain WHITE ribbed TANK TOP, white-gold DIAMOND tennis chain with a DIAMOND letter pendant HEALTH / IS / WEALTH, no hat, no tattoos.
- Anchor 3c19ecd4-fab0-4c31-9071-7aae98f1e4ef (`characters/freckles_ANCHOR_diamond.jpg`). Attach it to every still. Older pictures (rust tee, leather cord, gold chain) are retired.
- Voice: Voice 2, the faster 34 s take: seed job fb876730-b351-469f-91bf-07d5261192a9 (`video1_oranges/voices/Similar_voice_2.mp3`). The slowed 43 s version was turned down.
- Stills come out over-sharp: give the video model 720p versions, no unsharp after.

## Video 1 scenes (start stills)
1 hook 487803b4-9e23-4e06-91ea-dcc916b49bd1; 2 cinnamon 0f990837-75be-4084-a293-e90df3cc3a25; 3 lemon 8a9b00f6-5778-4fc7-9c39-80e9e012eb05; 4 blend a336fc47-caf7-406d-a0d4-56fee5e8a2ce; 5 how often e436f0fd-d9da-47c1-934c-db770b6e08db; 6 benefits 9a165bd9-cb00-4b94-a16a-f3a4d05e046c; 7 ending 07be5586-7e32-428e-8ff0-7d29f7de1da2. Water is poured in between 3 and 4. Funnel: recipe book first, a supplement later in its own video.

## Hooks and fact sources: in `page/index.html` (10 lines, each with its source)
Voice: its own new voice (not a clone of a creator); auditions before any video. All posts need the platform's AI label.

## Status (Dec 29)
Video 1 (cinnamon on oranges) finished: `video1_oranges/final/`. Next recipe ideas with proof, evidence and hooks: `research/next_recipes.md` (kiwi + chia recommended, waiting for the user's pick).
