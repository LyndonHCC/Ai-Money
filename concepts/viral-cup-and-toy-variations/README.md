# Viral cup and toy variations (Dec 30)
References: @coach.cups "Don't show this to a coach girly" (17.1 s upload, use 0-13.0 s, cut 4.93 s) and @octopus_toy.store "I think I've found the best toy for my doggy" (14 s upload, use 0-9.44 s, one take).
STATUS: stills made, WAITING for the user's yes before any video render.

## Audience numbers (Apify, Instagram, last 60 days, reels over 20k plays, median like rate)
Christian 11.2% (13 reels), cowgirl/horse 4.4% (19), nurse 3.5% (5, too few), @kindredlamps 7.2%, @coach.cups 1.7% (3), @army.crocs BTS 1.9% (26). Sports mom, teacher, Disney, dog mom, book: searches failed or gave too few.

## Concepts and still job ids (gpt_image_2_6)
1. Bible cup, box "BLESSED": shelf b5fba20a-63ba-4013-94b7-a1d9c1efd204, box ac79f5e6-4212-4baf-bb49-f7e4665fe6d2, counter 5aa7f957-6723-44a4-9ad2-583991d45a4a, cup master 25b1ff12-3373-48a7-afc8-498aafa77a35
2. Cowhide cup, box "RODEO": shelf media 346eb413-5fea-4f8c-9f96-929e43bee1f4, box bf4a4f78-f3b0-44bd-ac59-3add509e59cf, counter 459c7c0a-ceba-4ff3-884f-48e7bd0eb907, cup master e2432727-5f77-4e3e-be86-820ee3202d1e
3. Crab toy, beagle (2 claws + 5 legs): start 28aaeabc-d941-4237-b46d-65f89fb4bc08, hug 3e8e79cc-da91-4ff0-8b37-1de31bf098de, end 5106c197-3c6b-491e-8c5b-000fc39f4102
4. Valentine octopus, orange cat (6 tentacles): start 29437b79-3d90-4b71-82f2-b60c7e59b697, hug b66fdcaa-9177-4508-be7f-028394fcf1ba, end b94c016f-c52c-4f80-b203-aa99f8ec6635
Spare: pink Valentine heart cup 149a720e-4e49-4bd1-8d43-7df692351ff2, box f898f69e-eb1f-4452-ac1d-1c6c62a1081d

## Render plan
Drivers (24 fps, silent, captions NOT cleaned yet): toy e80193ac-4949-49d3-af74-8c6dcabc14a6, cup part A (0-4.9 s) cb67725e-04bd-4b63-a776-82068bdefe14, part B (4.95-13 s) e37bde4e-4c8a-4f48-b266-c31986e86208. FLUX-clean first (15 s limit), compare with the raw frame by frame.
Genjutsu flash 480p count 2 quotes: toy 18, cup A 10, cup B 16. Then Topaz.
Rules: no Stanley, Coach or any brand name; toy hugs loosely, nose stays free; name leg counts in the prompt.
