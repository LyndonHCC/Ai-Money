#!/usr/bin/env python3
"""Mouth COVERAGE gate: does the speaker's mouth visibly move through EVERY stretch of speech?

Catches the "she says the first word, then the lips stop / the mouth is hidden" failure
(walking-mother video, Dec 20) that a single correlation number misses.

  python3 mouthcover.py VIDEO AUDIO [--face top|largest] [--audio-offset S] [--win 0.30]

VIDEO  : the take (any fps). AUDIO: the exact voice that is meant to be spoken in it,
         starting at video time 0 (shift with --audio-offset).
--face : which face is the speaker: top = highest face in the upper 45% (a person standing
         behind someone), largest = biggest face.
Reports, per 0.30 s window of speech (audio envelope > 0.25 of peak):
  visible  = fraction of frames where the speaker's face + mouth were found
  range    = max-min mouth openness (lip gap / face height) inside the window
A window is DEAD if visible < 0.6 (mouth hidden/occluded/tiny) or range < 0.03 (frozen mouth).
PASS only if no dead window and overall visible >= 0.85.  Exit code 0 = PASS, 1 = FAIL.
"""
import sys, os, argparse, numpy as np, cv2, librosa
import mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("audio")
ap.add_argument("--face", default="top"); ap.add_argument("--audio-offset", type=float, default=0.0)
ap.add_argument("--win", type=float, default=0.30); ap.add_argument("--quiet", action="store_true")
ap.add_argument("--allow-hidden", nargs="*", default=[], help="video-time ranges A-B (s) where the REFERENCE also hides the mouth (e.g. she walks behind someone); only allow what you verified in the reference")
a = ap.parse_args()
here = os.path.dirname(os.path.abspath(__file__))
mdl = os.path.join(here, "models", "face_landmarker.task")
det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=mpp.BaseOptions(model_asset_path=mdl), num_faces=4, min_face_detection_confidence=0.3))
cap = cv2.VideoCapture(a.video); fps = cap.get(cv2.CAP_PROP_FPS) or 24
gap = []
while True:
    ok, f = cap.read()
    if not ok: break
    h, w = f.shape[:2]
    top = int(h * 0.45) if a.face == "top" else h
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f[:top], cv2.COLOR_BGR2RGB)))
    best = None
    for lm in r.face_landmarks:
        ys = [p.y for p in lm]; xs = [p.x for p in lm]
        size = (max(ys) - min(ys))
        key = np.mean(ys) if a.face == "top" else -size
        if best is None or key < best[0]: best = (key, lm)
    gap.append(np.nan if best is None else abs(best[1][14].y - best[1][13].y) / (abs(best[1][152].y - best[1][10].y) + 1e-6))
gap = np.array(gap); n = len(gap)
y, sr = librosa.load(a.audio, sr=16000)
hop = int(sr / fps); env = librosa.feature.rms(y=y, frame_length=hop * 2, hop_length=hop)[0]
env = env / (env.max() + 1e-9); off = int(round(a.audio_offset * fps))
sp = np.zeros(n, bool)
for i in range(n):
    j = i - off
    if 0 <= j < len(env) and env[j] > 0.25: sp[i] = True
W = max(2, int(round(a.win * fps))); dead = []; rows = []
for s in range(0, n - W + 1, W // 2):
    seg = slice(s, s + W)
    if sp[seg].mean() < 0.6: continue
    g = gap[seg]; vis = float(np.mean(~np.isnan(g)))
    rng = float(np.nanmax(g) - np.nanmin(g)) if vis > 0.3 else 0.0
    bad = vis < 0.6 or rng < 0.03
    t0 = s / fps
    if bad and any(float(r.split('-')[0]) <= t0 + a.win / 2 <= float(r.split('-')[1]) for r in a.allow_hidden): bad = False
    rows.append((s / fps, vis, rng, bad))
    if bad: dead.append(s / fps)
vis_all = float(np.mean(~np.isnan(gap[sp]))) if sp.any() else 0.0
if not a.quiet:
    for t, v, r_, b in rows: print(f"  t={t:4.2f}s visible={v:.2f} range={r_:.3f} {'DEAD' if b else 'ok'}")
ok_all = (not dead) and vis_all >= 0.85
print(f"{os.path.basename(a.video)}: speech frames {int(sp.sum())}/{n}, visible {vis_all:.2f}, dead windows {len(dead)} {['%.2f'%d for d in dead]} -> {'PASS' if ok_all else 'FAIL'}")
det.close()
sys.exit(0 if ok_all else 1)
