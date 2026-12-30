---
name: recreate-reference-video
description: Turn a reference video into a finished vertical ad with our own characters, product and setting, matching the reference's timing, cuts, camera and movement. Use when the user sends a video or link and asks to remake it, copy its style, swap the product or character, or make a new version of an earlier video.
---

# Recreate a reference video

`CLAUDE.md` holds the rules; this is the order of work. Section numbers below refer to it.

## 1. Pick the mode
- **Remake:** same takes, timing, camera and movement; our characters, product and place.
- **Same style, new idea:** keep the hook structure, pacing and shot types; write a new beat sheet and show it first.
- **Variation of our own approved video:** reuse its stills, drivers, prompts and sound list. Edit only what changes and re-render only those takes.

Ask in one short message for anything missing: product variant, what changes, who speaks and the exact words, sound, credit limit.

Before planning, look in `concepts/README.md` and search `library/lessons/full-log.md` for the same format or product.

## 2. Study (section 4)
Make `jobs/<video>/README.md` with:
- take table (frames, camera, counts, product side, prop states)
- movement list (paths, distance, seconds) and emotion at real size
- line sheet (word times, speaker, tone)
- sound list
Run `render-gatekeeper` and `human-eye` on the reference. Use `prompt-director` for videos with several speakers or many props.

## 3. Stills (section 5)
Edit real cleaned frames, one start still per take plus end stills for state changes. Read the matching file in `library/environments/`. Run `realism-check`, fix, compare start and end pairs side by side.

## 4. One approval message
Stills, line sheet, voice samples if someone speaks, tier per take, estimate from `estimate_*_cost` plus 20 percent. Wait for the yes.

## 5. Render
| The take | Route |
|---|---|
| Movement is in the reference | Genjutsu, cleaned take as `video_references`, stills and product as `image_references`, "480p" |
| Someone speaks | Motion as above, then a WAN 2.7 piece for the line (section 8). Run `lipsync-check` first |
| Movement is not in the reference, or our product has a different shape | WAN 2.7 from our stills, movement written step by step |
| Light turns on, lid off, box opens | Start and end stills in the same framing |
| Something breaks or splashes | WAN from a start still, or two pieces joined at an edited impact frame |

Pilot the riskiest take, learn, then send the rest together. Check every request's inputs before sending.

## 6. Check and fix (section 9)
`human-eye` and `render-gatekeeper` on every render, `lipsync-check` on every talking take. List all faults, fix them in one grouped pass, check again.

## 7. Finish (sections 10 to 12)
Trim to the reference cuts, join, light grade, sound (`sound-check` or `sound-match`), Topaz 1080p, H.264. Then run the final checks on the finished file itself: seams, lips, loudness, last 3 seconds, corners.

## 8. Deliver and save
Send the file with: what was measured, what needs the user's ear or eye, known weak spots, credits used. Save job IDs and prompts in `jobs/<video>/`, add new hooks to `hooks/README.md`, add new rules to `CLAUDE.md`, commit and push.
