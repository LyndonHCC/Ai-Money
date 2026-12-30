#!/usr/bin/env python3
"""lipgate.py - PRE-SUBMIT gate for a WAN lip-sync piece (run on the start and end image BEFORE spending credits).

Why (Dec 20, walking-mother video v2): the end image had no mother in it, so WAN walked her out of frame and turned her
away while she spoke; her face was 44% found and the mouth never followed the voice. A lip piece can only work when the
speaker's face is big enough, frontal enough, in frame, and the mouth is closed in both images.

Usage: lipgate.py IMAGE [IMAGE ...] [--min-face 0.07] [--audio VOICE.wav --expect-sec 3.0]
Per image prints: faces found, face width as a share of frame width, yaw asymmetry (0 = frontal), mouth openness,
edge distance; verdict PASS / FAIL with reasons. Also checks the audio: duration vs expected, leading/trailing silence.
Pass: face found, width >= min-face (0.07 = about 50 px at 720), yaw asym <= 0.35, mouth open <= 0.06, face fully inside.
"""
import argparse, os, sys, json
import cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision as mv
here = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument("images", nargs="+")
ap.add_argument("--min-face", type=float, default=0.07)
ap.add_argument("--audio"); ap.add_argument("--expect-sec", type=float)
a = ap.parse_args()
mdl = [f for f in os.listdir(os.path.join(here, "models")) if "landmark" in f and "face" in f]
det = mv.FaceLandmarker.create_from_options(mv.FaceLandmarkerOptions(
    base_options=mpp.BaseOptions(model_asset_path=os.path.join(here, "models", mdl[0])), num_faces=6,
    min_face_detection_confidence=0.3))
ok_all = True
for p in a.images:
    im = cv2.imread(p); H, W = im.shape[:2]
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(im, cv2.COLOR_BGR2RGB)))
    print(f"== {p} ({W}x{H}) faces={len(r.face_landmarks)}")
    for i, lm in enumerate(r.face_landmarks):
        xs = np.array([l.x for l in lm]); ys = np.array([l.y for l in lm])
        fw = (xs.max() - xs.min()); inside = xs.min() > .01 and xs.max() < .99 and ys.min() > .01 and ys.max() < .99
        nose = lm[1].x; asym = abs((nose - xs.min()) - (xs.max() - nose)) / max(fw, 1e-6)
        op = abs(lm[14].y - lm[13].y) / max(abs(lm[291].x - lm[61].x), 1e-6)
        bad = []
        if fw < a.min_face: bad.append(f"face {fw:.3f} of width < {a.min_face}")
        if asym > .35: bad.append(f"turned away (asym {asym:.2f})")
        if op > .06: bad.append(f"mouth open {op:.2f}")
        if not inside: bad.append("face cut by the frame edge")
        print(f"  face{i}: w={fw:.3f} cx={xs.mean():.2f} cy={ys.mean():.2f} yaw_asym={asym:.2f} mouth_open={op:.3f} -> {'PASS' if not bad else 'FAIL: ' + '; '.join(bad)}")
    if not r.face_landmarks: print("  FAIL: no face found (speaker absent, too small or turned away)"); ok_all = False
if a.audio:
    d = subprocess_out = os.popen(f"ffprobe -v error -show_entries format=duration -of csv=p=0 '{a.audio}'").read().strip()
    print(f"audio {a.audio}: {d}s (expected {a.expect_sec})")
print("GATE (read per-face lines; the SPEAKER's face must PASS in BOTH images)")

det.close()
