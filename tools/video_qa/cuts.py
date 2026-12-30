#!/usr/bin/env python3
"""Find hard cuts / scene re-compositions and background changes in a clip.
Usage: cuts.py VIDEO
Flags (1) frame-to-frame jumps (a cut or the model re-composing the scene), and (2) slow background drift vs the first frames
(shelves, signs or lighting that change while the camera should be locked)."""
import sys, cv2, numpy as np
v = cv2.VideoCapture(sys.argv[1]); fps = v.get(cv2.CAP_PROP_FPS) or 24
fr = []
while True:
    ok, f = v.read()
    if not ok: break
    fr.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (72, 128)).astype(np.float32))
d = np.array([np.abs(fr[i] - fr[i - 1]).mean() for i in range(1, len(fr))])
med = np.median(d) + 1e-6
print(f"{len(fr)} frames @ {fps:.1f} fps, median frame diff {med:.2f}")
cuts = [i + 1 for i, x in enumerate(d) if x > max(8.0, 5 * med)]
if cuts:
    for c in cuts: print(f"HARD CUT / RE-COMPOSITION at {c / fps:.2f}s (diff {d[c - 1]:.1f} vs median {med:.1f})")
else: print("no hard cuts")
# background stability: ceiling strip (top 20%) and right/left side bands vs frame 0, ignoring the middle where people move
def strip(g): return np.concatenate([g[:26].ravel(), g[:, :10].ravel(), g[:, -10:].ravel()])
base = strip(fr[0]); bad = []
for i, g in enumerate(fr):
    if np.abs(strip(g) - base).mean() > 30: bad.append(i)
if bad and bad[0] > 0: print(f"BACKGROUND CHANGED vs the opening frame from {bad[0] / fps:.2f}s (camera should be locked)")
else: print("background stable vs opening frame")
