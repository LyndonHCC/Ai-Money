#!/usr/bin/env python3
"""lipcheck.py - lip-sync check for ONE chosen face, also small faces in wide multi-person shots.

Why: lipsync.py / mouthopen.py look at the whole frame and find nothing (or the wrong person) when the
speaker's face is 40-80 px wide in a wide shot. This tracks one face through a close crop, upscaled,
and scores its mouth against the voice that should drive it.

Usage:
  lipcheck.py VIDEO --face X,Y [--t0 S] --audio VOICE.wav [--audio-offset S] [--start S --end E]
              [--crop 0.22] [--out PREFIX] [--label NAME]
  --face X,Y   centre of the speaker's face as a fraction of frame width/height at time --t0 (default 0)
  --audio      the voice ONLY (vocals stem slice, music removed) on the video's clock; default = video's audio
  --audio-offset  seconds to add to the audio clock (audio time = video time - offset)

Outputs PREFIX_strip.jpg (mouth crop per frame with time, voice dB and openness printed) and PREFIX.json,
and prints the numbers plus a verdict:
  corr      correlation of mouth opening with the voice loudness at the best lag (aim >= 0.45)
  lag       best lag in s, + = lips AFTER the voice (aim -0.20 .. +0.06; lips may lead a little)
  open_sp / open_si   mean opening during speech vs silence (speech should be clearly larger)
  act_sp / act_si     mean frame-to-frame mouth movement during speech vs silence
                      (act_si/act_sp >= 0.6 = mouthing in silence = ghost talk)
  found     share of frames with the face found (below 0.7 = numbers not trustworthy, look at the strip)
Compare with the same command on the REFERENCE: our take should be close to the reference's profile.
"""
import argparse, json, os, subprocess, sys
import cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision as mv

here = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--face", required=True)
ap.add_argument("--t0", type=float, default=0.0)
ap.add_argument("--audio", default=None); ap.add_argument("--audio-offset", type=float, default=0.0)
ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--end", type=float, default=None)
ap.add_argument("--crop", type=float, default=0.22, help="crop side as a fraction of frame width")
ap.add_argument("--out", default="lipcheck"); ap.add_argument("--label", default="")
ap.add_argument("--every", type=int, default=1, help="strip: every Nth frame")
a = ap.parse_args()

det = mv.FaceLandmarker.create_from_options(mv.FaceLandmarkerOptions(
    base_options=mpp.BaseOptions(model_asset_path=os.path.join(here, "models/face_landmarker.task")),
    num_faces=4, min_face_detection_confidence=0.25, min_face_presence_confidence=0.25))

v = cv2.VideoCapture(a.video); fps = v.get(cv2.CAP_PROP_FPS) or 24
W = int(v.get(3)); H = int(v.get(4))
cx, cy = [float(s) for s in a.face.split(",")]; cx *= W; cy *= H
side = int(a.crop * W)
rows = []; tiles = []; i = 0; frames = []
while True:
    ok, f = v.read()
    if not ok: break
    frames.append(f)
v.release()
# track forward from t0, then backward from t0, so the start point can be any frame
n = len(frames); i0 = min(n - 1, int(round(a.t0 * fps)))
res = [None] * n


def look(k, cx, cy):
    f = frames[k]
    x0 = int(np.clip(cx - side / 2, 0, W - side)); y0 = int(np.clip(cy - side / 2, 0, H - side))
    crop = f[y0:y0 + side, x0:x0 + side]
    big = cv2.resize(crop, (512, 512), interpolation=cv2.INTER_CUBIC)
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(big, cv2.COLOR_BGR2RGB)))
    best = None
    for L in r.face_landmarks or []:
        P = np.array([[p.x, p.y] for p in L]) * 512
        c = P.mean(0); d = np.hypot(c[0] - 256, c[1] - 256)
        if best is None or d < best[0]: best = (d, P)
    if best is None or best[0] > 170: return None, cx, cy, big, None
    P = best[1]
    op = np.linalg.norm(P[13] - P[14]) / (np.linalg.norm(P[61] - P[291]) + 1e-6)
    fc = P[[1, 13, 14, 61, 291]].mean(0) * side / 512 + [x0, y0]
    mouth = (P[[13, 14, 61, 291, 0, 17]].mean(0)).astype(int)
    return op, 0.6 * cx + 0.4 * fc[0], 0.6 * cy + 0.4 * (fc[1] - 0.05 * side), big, mouth


for rng in (range(i0, n), range(i0 - 1, -1, -1)):
    x, y = cx, cy
    for k in rng:
        op, x, y, big, mouth = look(k, x, y)
        res[k] = (op, big, mouth)

# audio envelope (20 ms RMS dB) on the video clock
src = a.audio or a.video
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True).stdout
au = np.frombuffer(pcm, np.float32)
hop = 320
env = np.array([20 * np.log10(np.sqrt((au[j:j + hop] ** 2).mean()) + 1e-9) for j in range(0, len(au) - hop, hop)])
te = np.arange(len(env)) * 0.02 + a.audio_offset
t = np.arange(n) / fps
db = np.interp(t, te, env, left=-90, right=-90)

sel = (t >= a.start) & ((t <= a.end) if a.end else True)
op = np.array([np.nan if r[0] is None else r[0] for r in res])
found = np.isfinite(op[sel]).mean()
o = op.copy(); good = np.isfinite(o)
if good.sum() > 2: o[~good] = np.interp(np.flatnonzero(~good), np.flatnonzero(good), o[good])
o = o[sel]; d = db[sel]; ts = t[sel]
peak = np.percentile(d, 98); speech = d > peak - 18
# lag search
best = (-2, 0)
for L in range(-int(0.3 * fps), int(0.3 * fps) + 1):
    if L >= 0: x1, y1 = d[:len(d) - L] if L else d, o[L:]
    else: x1, y1 = d[-L:], o[:len(o) + L]
    if len(x1) > 5 and x1.std() > 0 and y1.std() > 0:
        c = np.corrcoef(x1, y1)[0, 1]
        if c > best[0]: best = (c, L)
act = np.r_[0, np.abs(np.diff(o))]
out = dict(label=a.label, video=a.video, frames=int(sel.sum()), found=round(float(found), 2),
           corr=round(float(best[0]), 2), lag=round(best[1] / fps, 3),
           open_sp=round(float(o[speech].mean()), 3) if speech.any() else None,
           open_si=round(float(o[~speech].mean()), 3) if (~speech).any() else None,
           act_sp=round(float(act[speech].mean()), 4) if speech.any() else None,
           act_si=round(float(act[~speech].mean()), 4) if (~speech).any() else None)
reasons = []
if found < 0.7: reasons.append("face found in only %d%% of frames: judge the strip by eye" % (found * 100))
if out["corr"] < 0.45: reasons.append("mouth does not follow the voice (corr %.2f)" % out["corr"])
if not (-0.2 <= out["lag"] <= 0.06): reasons.append("lag %.2f s outside -0.20..+0.06" % out["lag"])
if out["act_sp"] and out["act_si"] is not None and out["act_si"] > 0.6 * out["act_sp"]:
    reasons.append("mouth moves in the silence (ghost talk)")
if out["open_sp"] is not None and out["open_si"] is not None and out["open_sp"] < out["open_si"] * 1.3:
    reasons.append("mouth not more open during speech than in silence")
out["verdict"] = "PASS" if not reasons else "FAIL"; out["reasons"] = reasons
print(json.dumps(out))
json.dump(dict(out, t=ts.tolist(), open=o.tolist(), db=d.tolist()), open(a.out + ".json", "w"))

# strip: mouth crop per frame, 8 per row
idx = np.flatnonzero(sel)[::a.every]; tl = []
for k in idx:
    op_k, big, mouth = res[k]
    if mouth is None: mouth = np.array([256, 300])
    mx, my = np.clip(mouth, 80, 512 - 80)
    tile = cv2.resize(big[my - 80:my + 60, mx - 90:mx + 90], (180, 140))
    col = (0, 255, 255) if db[k] > peak - 18 else (200, 200, 200)
    cv2.putText(tile, "%.2fs %ddB" % (t[k], db[k]), (3, 14), 0, 0.42, col, 1)
    cv2.putText(tile, "open %s" % ("--" if op_k is None else "%.2f" % op_k), (3, 132), 0, 0.42, (255, 255, 255), 1)
    tl.append(tile)
cols = 10
while len(tl) % cols: tl.append(np.zeros_like(tl[0]))
cv2.imwrite(a.out + "_strip.jpg", np.vstack([np.hstack(tl[r:r + cols]) for r in range(0, len(tl), cols)]))
