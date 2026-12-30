#!/usr/bin/env python3
"""Lip-sync and speech-emotion check for any video with a talking character.
Usage: lipsync.py VIDEO [--ref REFERENCE_VIDEO] [--start S --end E] [--out prefix]

What it measures (the things that make speech look like AI slop):
  1. LAG: is the mouth ahead of or behind the voice? (cross-correlation of mouth opening vs the speech loudness)
  2. PER WORD: does the mouth start opening when each word starts, and does it move on every word?
  3. FROZEN MOUTH: speech heard while the mouth stays still.
  4. GHOST TALK: mouth moving like talking while there is no sound.
  5. HELD SHAPES: a pursed "oo" or an open mouth held through the pause between words.
  6. EMOTION per word (smile, jaw, pucker), side by side with the reference when --ref is given.
Prints a PASS/FAIL verdict with the reasons. Needs setup.sh once (face model) and ffmpeg.
"""
import sys, os, argparse, subprocess, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision as mv

here = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--ref", default=None)
ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float, default=None)
ap.add_argument("--out", default=None)
ap.add_argument("--max-lag", type=float, default=0.045, help="latest allowed overall lip motion behind the voice, in seconds")
ap.add_argument("--max-word-lag", type=float, default=0.08, help="latest allowed start of lip motion after a word starts, in seconds")
a = ap.parse_args()

face = mv.FaceLandmarker.create_from_options(mv.FaceLandmarkerOptions(
    base_options=mpp.BaseOptions(model_asset_path=os.path.join(here, "models/face_landmarker.task")), num_faces=1,
    output_face_blendshapes=True, min_face_detection_confidence=0.3, min_face_presence_confidence=0.3))


def analyse(path, start, end):
    v = cv2.VideoCapture(path); fps = v.get(cv2.CAP_PROP_FPS) or 24
    rows = []; i = 0
    while True:
        ok, f = v.read()
        if not ok: break
        t = i / fps; i += 1
        if t < start or (end is not None and t > end): continue
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
        r = dict(t=t, ap=np.nan, wd=np.nan, jaw=np.nan, smile=np.nan, pucker=np.nan, brow=np.nan)
        res = face.detect(img)
        if res.face_landmarks:
            L = res.face_landmarks[0]; H, W = f.shape[:2]
            p = lambda k: np.array([L[k].x * W, L[k].y * H])
            fh = np.linalg.norm(p(10) - p(152))  # forehead to chin
            r["ap"] = np.linalg.norm(p(13) - p(14)) / max(fh, 1)  # inner lip gap / face height
            r["wd"] = np.linalg.norm(p(61) - p(291)) / max(fh, 1)  # mouth corner to corner / face height (narrows on oo/w)
            b = {c.category_name: c.score for c in res.face_blendshapes[0]}
            r["jaw"] = b["jawOpen"]; r["smile"] = (b["mouthSmileLeft"] + b["mouthSmileRight"]) / 2
            r["pucker"] = max(b["mouthPucker"], b["mouthFunnel"]); r["brow"] = (b["browInnerUp"] + b["browOuterUpLeft"] + b["browOuterUpRight"]) / 3
        rows.append(r)
    T = np.array([r["t"] for r in rows]); col = {k: np.array([r[k] for r in rows]) for k in rows[0]}
    # speech-band loudness per video frame
    sr = 16000
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-af", "highpass=f=250,lowpass=f=3800", "-f", "s16le", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    au = np.frombuffer(raw, np.int16).astype(np.float32) / 32768 if raw else np.zeros(1)
    env = np.array([np.sqrt(np.mean(au[max(0, int((t - .5 / fps) * sr)):int((t + .5 / fps) * sr)] ** 2) + 1e-9) if int((t + .5 / fps) * sr) <= len(au) else 1e-9 for t in T])
    db = 20 * np.log10(env + 1e-9)
    return fps, T, col, db


def runs(mask):
    out = []; s = None
    for j, m in enumerate(mask):
        if m and s is None: s = j
        if not m and s is not None: out.append((s, j - 1)); s = None
    if s is not None: out.append((s, len(mask) - 1))
    return out


def words(fps, db):
    db = np.nan_to_num(db, nan=-90.0); peak = np.percentile(db, 98)
    sp = (db > peak - 18) & (db > -50)
    # close gaps shorter than 0.12 s, drop blips shorter than 0.08 s
    g = max(1, round(0.12 * fps)); mn = max(1, round(0.08 * fps))
    for s, e in runs(~sp):
        if 0 < s and e < len(sp) - 1 and e - s + 1 <= g: sp[s:e + 1] = True
    w = [(s, e) for s, e in runs(sp) if e - s + 1 >= mn]
    sp[:] = False
    for s, e in w: sp[s:e + 1] = True
    return w, sp


def fill(x):
    ok = ~np.isnan(x)
    return np.interp(np.arange(len(x)), np.where(ok)[0], x[ok]) if ok.sum() > 2 else np.zeros(len(x))


fps, T, C, db = analyse(a.video, a.start, a.end)
W, sp = words(fps, db)
fails = []; notes = []
facefound = (~np.isnan(C["ap"]))
print(f"{a.video}: {len(T)} frames at {fps:.2f} fps, face found in {100 * facefound.mean():.0f}% of frames, {len(W)} speech bursts (words/phrases)")
if not W:
    print("No speech found in this range. Nothing to check."); sys.exit(0)
if facefound[sp].mean() < 0.9: fails.append(f"face not found in {100 * (1 - facefound[sp].mean()):.0f}% of speech frames (turned away, covered or cropped)")
# Mouth SHAPE, not just opening: "two" and "one" round and narrow the lips while the gap can shrink,
# so a talking mouth is measured by how fast the lip shape changes (gap, width, rounding).
def norm(x, floor):
    # floor = smallest range that counts as real talking, so a still face is not stretched into fake motion
    x = fill(x); lo, hi = np.percentile(x, 5), np.percentile(x, 95)
    return (x - lo) / max(hi - lo, floor)
S = np.column_stack([norm(C["ap"], 0.04), norm(C["wd"], 0.04), norm(C["pucker"], 0.25)])
act = np.r_[0, np.linalg.norm(np.diff(S, axis=0), axis=1)]
act = np.convolve(act, np.ones(3) / 3, mode="same")
lin = 10 ** (db / 20); lin = lin / (lin.max() + 1e-9)
base = np.median(act[~sp]) if (~sp).sum() > 3 else np.percentile(act, 20)

# 1. overall offset: lip motion vs voice loudness (positive = mouth LATE)
z = lambda x: (x - x.mean()) / (x.std() + 1e-9)
K = round(0.4 * fps); best = (-2, 0)
for k in range(-K, K + 1):
    m = np.roll(z(act), -k); c = np.mean(m[K:-K] * z(lin)[K:-K]) if len(m) > 2 * K + 2 else np.mean(m * z(lin))
    if c > best[0]: best = (c, k)
lag = best[1] / fps
print(f"overall: lip motion is {abs(lag) * 1000:.0f} ms {'LATE' if lag > 0 else 'EARLY' if lag < 0 else 'in sync'} vs the voice (match strength {best[0]:.2f})")
if lag > a.max_lag: fails.append(f"lips move {lag * 1000:.0f} ms after the voice overall (limit {a.max_lag * 1000:.0f} ms)")
if lag < -0.25: fails.append(f"lips move {-lag * 1000:.0f} ms before the voice overall (voice is late)")

# 2. per word: when does the lip shape start changing, and does it change enough?
# Real people shape their lips up to ~0.25 s BEFORE a word (w, m, b, oo), so early is fine; late is the AI tell.
offs = []
print("word  voice s-e      lips start  offset ms  shape change  smile  pucker  open")
for n, (s, e) in enumerate(W, 1):
    ta = T[s]; lo = max(0, s - round(0.3 * fps)); hi = min(len(T) - 1, s + round(0.35 * fps))
    seg = act[lo:hi + 1]; pk_ = seg.max(); thr = base + 0.4 * (pk_ - base)
    mo = lo + int(np.argmax(seg > thr)) if (seg > thr).any() else s
    wl = T[mo] - ta
    w0 = max(0, s - round(0.15 * fps))
    rng = (S[w0:e + 1].max(axis=0) - S[w0:e + 1].min(axis=0)).max()
    sm = np.nanmean(C["smile"][s:e + 1]); pk = np.nanmean(C["pucker"][s:e + 1]); op = np.nanmean(S[s:e + 1, 0])
    flag = ""
    if rng < 0.25: flag += " FROZEN"; fails.append(f"word {n} at {ta:.2f}s: lips hardly change shape while the voice speaks")
    edge = ta - T[0] < 0.2  # word starts at the very first frames: no lead-in to see the lips start
    if edge: flag += " (clip start, onset not checked)"
    elif wl > a.max_word_lag: flag += " LATE"; fails.append(f"word {n} at {ta:.2f}s: lips start {wl * 1000:.0f} ms after the voice")
    if not edge and rng >= 0.25: offs.append(wl)
    if not edge and wl < -0.3: flag += " EARLY"; fails.append(f"word {n} at {ta:.2f}s: lips move {-wl * 1000:.0f} ms before the voice (voice is late)")
    print(f"{n:>3}  {ta:5.2f}-{T[e]:5.2f}    {T[mo]:5.2f}      {wl * 1000:+5.0f}       {rng:5.2f}       {sm:4.2f}   {pk:4.2f}   {op:4.2f}{flag}")

if len(offs) >= 2 and np.median(offs) < -0.18:
    fails.append(f"lips start a median {-np.median(offs) * 1000:.0f} ms before each word: the voice is LATE behind the mouth")

# 4. ghost talk: lips moving like speech with no sound (0.2 s away from any speech)
far = ~np.convolve(sp.astype(float), np.ones(2 * round(0.2 * fps) + 1), mode="same").astype(bool)
if far.sum() > fps * 0.3:
    talky = far & (act > np.percentile(act[sp], 50))
    for s, e in runs(talky):
        if T[e] - T[s] >= 0.3: fails.append(f"lips move like talking with no sound at {T[s]:.2f}-{T[e]:.2f}s")

# 5. held shapes in pauses between words (a held "oo" or a frozen wide-open mouth looks fake)
for (s1, e1), (s2, e2) in zip(W, W[1:]):
    if T[s2] - T[e1] >= 0.35:
        gap = slice(e1 + round(0.12 * fps), s2 - round(0.15 * fps))
        if gap.stop - gap.start < 3: continue
        if np.nanmean(C["pucker"][gap]) > 0.35: fails.append(f"pursed/round mouth held through the pause {T[e1]:.2f}-{T[s2]:.2f}s (should relax)")
        elif np.mean(S[gap, 0]) > 0.85 and np.nanmean(C["smile"][gap]) < 0.3: fails.append(f"mouth stays wide open (not smiling) through the pause {T[e1]:.2f}-{T[s2]:.2f}s")

# 6. emotion vs reference
if a.ref:
    rf, rT, rC, rdb = analyse(a.ref, a.start, a.end); rW, _ = words(rf, rdb)
    print(f"\nEMOTION vs reference ({len(rW)} reference words):")
    print("word  ref smile/open/pucker/brow   ours smile/open/pucker/brow  (open = lip gap / face height)")
    for n in range(min(len(W), len(rW))):
        (s, e), (rs, re_) = W[n], rW[n]
        o = [np.nanmean(C[k][s:e + 1]) for k in ("smile", "ap", "pucker", "brow")]
        r = [np.nanmean(rC[k][rs:re_ + 1]) for k in ("smile", "ap", "pucker", "brow")]
        print(f"{n + 1:>3}   {r[0]:.2f} {r[1]:.2f} {r[2]:.2f} {r[3]:.2f}           {o[0]:.2f} {o[1]:.2f} {o[2]:.2f} {o[3]:.2f}   ref word at {rT[rs]:.2f}s, ours {T[s]:.2f}s ({(T[s] - rT[rs]) * 1000:+.0f} ms)")
        if o[1] > r[1] * 1.6 + 0.01: notes.append(f"word {n + 1}: our mouth opens much wider than the reference (exaggerated)")
        if o[2] > r[2] + 0.25: notes.append(f"word {n + 1}: our mouth is much more pursed/round than the reference")
        if r[0] - o[0] > 0.3: notes.append(f"word {n + 1}: reference smiles, ours does not")
        if o[0] - r[0] > 0.4: notes.append(f"word {n + 1}: ours grins much more than the reference")
    if len(W) != len(rW): notes.append(f"word count differs: reference {len(rW)}, ours {len(W)} (missing, extra or merged words)")

if a.out:
    np.savetxt(a.out + "_lipsync.csv", np.column_stack([T, db, act, C["ap"], C["wd"], C["smile"], C["pucker"]]), delimiter=",",
               header="t,speech_db,lip_motion,lip_gap,mouth_width,smile,pucker", comments="", fmt="%.3f")
print("\nEMOTION NOTES:" if notes else "", *("- " + x for x in notes), sep="\n")
print("\nVERDICT:", "PASS" if not fails else "FAIL")
for x in fails: print("- " + x)
print("Numbers find problems; still LOOK at face crops at 20 fps around every word before showing the video.")
