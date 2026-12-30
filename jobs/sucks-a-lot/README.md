# Sucks-A-Lot (vacuum octopus dog toy): three stop-motion videos

Product look approved by the user on Dec 30, 2026 (`concepts/2026-12-30-product-ideas/vac.jpg`).
Finals: `deliverables/sucks-a-lot/`. 1080x1920, 30 fps file, animated at 15 fps, no on-screen text, original synthesized sound. No Higgsfield credits used.

| Video | Hook | Suggested caption |
|---|---|---|
| 1-revenge | Real vacuum chases the dog; he gets one he can beat | He's waited his whole life for this |
| 2-shaking-box | A box shakes by itself, something peeks out | Wait for it... what's in the box? |
| 3-rescue | He is terrified of the vacuum but goes back for his toy | He's scared of the vacuum. He went back for his friend anyway |

Rebuild: `npm i three@0.170 esbuild`, `npx esbuild v.js --bundle --outfile=b.js`, `node r.js revenge 15 f_revenge` (also box, rescue), `python3 snd.py`, then level and join (`mux.sh`; paths are from the original session). Timings live in `F` in `v.js`; sounds in `snd.py` use the same times. The Rescue final drops frames 108-116 to shorten the empty shot.

Open: realistic versions with a real-looking dog need the full Higgsfield connector.
