#!/usr/bin/env python3
"""Measure how the subject MOVES and what the face DOES, frame by frame, using pose + face landmarks.
Usage: pose.py VIDEO [--out prefix] [--fps 20]
Prints: distance proxy (shoulder width growth = coming toward camera), step count and cadence (running vs walking),
body lean, arm heights, and an expression timeline (smile, jaw open/laugh, eyes) every 0.25 s.
Writes prefix_pose.csv. Run it on the REFERENCE and on every RENDER and compare the two tables.
Needs setup.sh once (downloads the landmark models)."""
import sys, os, argparse, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision as mv
here = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--out", default=None); ap.add_argument("--fps", type=float, default=20)
a = ap.parse_args()
pose = mv.PoseLandmarker.create_from_options(mv.PoseLandmarkerOptions(
    base_options=mpp.BaseOptions(model_asset_path=os.path.join(here, "models/pose_landmarker.task")), num_poses=1,
    min_pose_detection_confidence=0.3, min_pose_presence_confidence=0.3))
face = mv.FaceLandmarker.create_from_options(mv.FaceLandmarkerOptions(
    base_options=mpp.BaseOptions(model_asset_path=os.path.join(here, "models/face_landmarker.task")), num_faces=1,
    output_face_blendshapes=True, min_face_detection_confidence=0.3, min_face_presence_confidence=0.3))
v = cv2.VideoCapture(a.video); src = v.get(cv2.CAP_PROP_FPS) or 24; step = max(1, round(src / a.fps)); eff = src / step
rows = []; i = 0
while True:
    ok, f = v.read()
    if not ok: break
    if i % step == 0:
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)); H, W = f.shape[:2]
        r = dict(t=i / src, sw=np.nan, hipy=np.nan, lank=np.nan, rank=np.nan, lean=np.nan, lwr=np.nan, rwr=np.nan, smile=np.nan, jaw=np.nan, eyes=np.nan)
        pr = pose.detect(img)
        if pr.pose_landmarks:
            L = pr.pose_landmarks[0]; g = lambda k: np.array([L[k].x * W, L[k].y * H])
            ls, rs, lh, rh, la, ra, lw, rw = g(11), g(12), g(23), g(24), g(27), g(28), g(15), g(16)
            sw = np.linalg.norm(ls - rs); r["sw"] = 100 * sw / W
            r["hipy"] = 100 * ((lh + rh) / 2)[1] / H; r["lank"] = 100 * la[1] / H; r["rank"] = 100 * ra[1] / H
            sh = (ls + rs) / 2; hp = (lh + rh) / 2; r["lean"] = np.degrees(np.arctan2(sh[0] - hp[0], hp[1] - sh[1]))
            r["lwr"] = 100 * (sh[1] - lw[1]) / max(sw, 1); r["rwr"] = 100 * (sh[1] - rw[1]) / max(sw, 1)  # wrist height above shoulder, in shoulder widths
        fr_ = face.detect(img)
        if fr_.face_blendshapes:
            b = {c.category_name: c.score for c in fr_.face_blendshapes[0]}
            r["smile"] = (b["mouthSmileLeft"] + b["mouthSmileRight"]) / 2; r["jaw"] = b["jawOpen"]
            r["eyes"] = 1 - (b["eyeBlinkLeft"] + b["eyeBlinkRight"]) / 2
        rows.append(r)
    i += 1
keys = list(rows[0].keys()); M = np.array([[r[k] for k in keys] for r in rows])
if a.out: np.savetxt(a.out + "_pose.csv", M, delimiter=",", header=",".join(keys), comments="", fmt="%.2f")
col = {k: M[:, j] for j, k in enumerate(keys)}
t = col["t"]; ok = ~np.isnan(col["sw"])
print(f"{len(rows)} samples at {eff:.0f} fps; body found in {ok.sum()} ({100 * ok.mean():.0f}%), face found in {(~np.isnan(col['smile'])).sum()}")
if ok.sum() > 4:
    sw = np.interp(t, t[ok], col["sw"][ok]); k = max(1, int(0.5 * eff))
    gr = [(sw[j + k] - sw[j], t[j]) for j in range(len(sw) - k)]
    best = max(gr)
    print(f"approach (shoulder width as % of frame, bigger = closer): start {sw[0]:.0f} -> end {sw[-1]:.0f}; fastest 0.5 s window starts {best[1]:.2f}s, +{best[0]:.0f} points")
    # steps: sign changes of the left-right ankle height difference
    d = np.interp(t, t[ok & ~np.isnan(col["lank"]) & ~np.isnan(col["rank"])], (col["lank"] - col["rank"])[ok & ~np.isnan(col["lank"]) & ~np.isnan(col["rank"])]) if (ok & ~np.isnan(col["lank"])).sum() > 4 else None
    if d is not None:
        d = np.convolve(d, np.ones(3) / 3, mode="same"); sc = np.where(np.diff(np.sign(d)) != 0)[0]
        if len(sc) > 1:
            span = t[sc[-1]] - t[sc[0]]; print(f"steps detected: {len(sc)} over {span:.2f}s = {len(sc) / max(span, .01):.1f} steps/s (walking is about 1.8 to 2.2, jogging 2.6 to 3.4, running 3.4+)")
print("t    sw%  lean  armsL armsR | smile jaw eyes")
for tt in np.arange(0, t[-1] + 0.01, 0.25):
    j = int(np.argmin(np.abs(t - tt))); f = lambda x, p=0: "  -- " if np.isnan(x) else f"{x:5.{p}f}"
    print(f"{tt:4.2f} {f(col['sw'][j])} {f(col['lean'][j])} {f(col['lwr'][j])} {f(col['rwr'][j])} | {f(col['smile'][j],2)} {f(col['jaw'][j],2)} {f(col['eyes'][j],2)}")
