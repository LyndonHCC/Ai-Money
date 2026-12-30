# Reference analysis: screen recording of an Instagram Reel (1180x2556, 60 fps, 4.24 s), account "Grinchbrella"
- 0-2.4 s: tight handheld close shot in a retail toy aisle (grey carpet, white shelving with boxed toys, yellow price tags). A woman (brown hair slicked back in a low ponytail, pearl earrings, grey sweater, black leggings) crouches low, three-quarter profile facing right: eyes wide, one hand over her mouth; from ~1.0 s the other hand points at the shelf on the right. Slight camera bob.
- 2.4-2.7 s: whip pan right along the shelf (motion blur).
- 2.7-4.24 s: camera steadies on a white shelf with a pegboard wall; two tall retail boxes (Grinch umbrella) side by side, the centre one large; the camera drifts/pushes in until the centre box fills the frame.
- Overlays (not copied): app UI, caption "Christmas Moms RUN to Target", account name, music title.
Adaptation: woman in a scarlet San Francisco 49ers jersey (gold lettering) over a long-sleeve shirt; generic American store (no logos); the boxes are the Ballbrella San Francisco 49ers Edition box (box.jpg). No on-screen text, no music, synthesized store sound.

## Beginning motion, measured at 10 fps (user flagged v1 as wrong, 2026-11-23)
- 0.0-1.3 s: one hand over the mouth AND the other index finger already pointing out to the right (both at once), eyes wide, slight head tilt toward the shelf.
- 1.3-2.0 s: the pointing hand withdraws; BOTH hands cup over the mouth (gasp), shoulders up.
- 2.0-2.6 s: the pointing hand extends again toward the shelf; then the whip pan starts at ~2.4 s.
v1 render (89e3ef81) started with both hands over the mouth, then pointed once and held, so the point -> cup -> point beat order was wrong; Genjutsu also compressed the opening to ~1.3 s.
Fix plan: render the opening alone (ref 0-2.6 s, motionA.mp4) so the whole output covers the three beats, speed it up evenly to 2.4 s, then keep the whip + reveal from v1.
