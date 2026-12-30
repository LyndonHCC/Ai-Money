"""Measure a reference (or our) video for the reference benchmark (library/reference-study/README.md).
Compare picture numbers with the *_center fields: app UI and captions in screen-recorded references
inflate whole-frame sharpness and lower whole-frame saturation/shake.
Needs: pip install librosa faster-whisper soundfile.

Original note: measure a reference video: picture, cuts, motion, audio, speech. Writes JSON + contact sheet.
usage: python3 analyze.py VIDEO OUTDIR
"""
import sys, os, json, subprocess, re
import numpy as np, cv2

vid, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
name = os.path.splitext(os.path.basename(vid))[0]
R = {"name": name}

cap = cv2.VideoCapture(vid)
fps = cap.get(cv2.CAP_PROP_FPS) or 30
W, H = int(cap.get(3)), int(cap.get(4))
R.update(width=W, height=H, fps=round(fps, 2))
sat_c = []; sharp_c = []
prev = None; diffs = []; bright = []; sat = []; sharp = []; noise = []; flow = []; frames_small = []
i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    s = cv2.resize(f, (270, int(270 * H / W)))
    hh, ww = s.shape[:2]; cen = s[int(hh*.25):int(hh*.75), int(ww*.15):int(ww*.85)]
    sat_c.append(cv2.cvtColor(cen, cv2.COLOR_BGR2HSV)[..., 1].mean())
    g = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(s, cv2.COLOR_BGR2HSV)
    bright.append(g.mean()); sat.append(hsv[..., 1].mean())
    gf = cv2.cvtColor(cv2.resize(f, (540, int(540 * H / W))), cv2.COLOR_BGR2GRAY)
    sharp.append(cv2.Laplacian(gf, cv2.CV_64F).var())
    gh, gw = gf.shape; sharp_c.append(cv2.Laplacian(gf[int(gh*.3):int(gh*.7), int(gw*.2):int(gw*.8)], cv2.CV_64F).var())
    noise.append(np.median(np.abs(gf.astype(float) - cv2.medianBlur(gf, 3).astype(float))))
    if prev is not None:
        h1 = cv2.calcHist([hsv], [0, 1], None, [30, 32], [0, 180, 0, 256]); cv2.normalize(h1, h1)
        h0 = cv2.calcHist([prev[1]], [0, 1], None, [30, 32], [0, 180, 0, 256]); cv2.normalize(h0, h0)
        d = 1 - cv2.compareHist(h0, h1, cv2.HISTCMP_CORREL)
        pix = np.abs(g.astype(float) - prev[0].astype(float)).mean()
        diffs.append((d, pix))
        if i % 2 == 0:
            fl = cv2.calcOpticalFlowFarneback(cv2.resize(prev[0], (135, int(135*H/W))), cv2.resize(g, (135, int(135*H/W))), None, .5, 2, 9, 2, 5, 1.1, 0)
            mag = np.linalg.norm(fl, axis=2)
            flow.append((mag.mean(), np.median(fl[..., 0]), np.median(fl[..., 1])))
    prev = (g, hsv)
    frames_small.append(s)
    i += 1
n = i
dur = n / fps
R.update(frames=n, duration=round(dur, 2))
# cuts: hist correlation jump AND pixel jump, local outlier
d = np.array([x[0] for x in diffs]) if diffs else np.zeros(1)
p = np.array([x[1] for x in diffs]) if diffs else np.zeros(1)
cuts = []
for k in range(len(d)):
    lo, hi = max(0, k - 6), min(len(d), k + 7)
    loc = np.median(np.r_[d[lo:k], d[k+1:hi]]) if hi - lo > 1 else 0
    locp = np.median(np.r_[p[lo:k], p[k+1:hi]]) if hi - lo > 1 else 0
    if (d[k] > 0.35 and d[k] > 4 * loc + 0.08) or (p[k] > 25 and p[k] > 3.5 * locp + 8):
        t = (k + 1) / fps
        if not cuts or t - cuts[-1] > 0.25: cuts.append(round(t, 2))
R["cuts"] = cuts
shots = np.diff([0] + cuts + [dur])
R["n_shots"] = len(shots); R["shot_len_mean"] = round(float(shots.mean()), 2); R["shot_len_min"] = round(float(shots.min()), 2)
R["first_cut"] = cuts[0] if cuts else None
R["brightness_mean"] = round(float(np.mean(bright)), 1)
R["saturation_mean"] = round(float(np.mean(sat)), 1)
R["sharpness_lapvar_540"] = round(float(np.median(sharp)), 1)
R["saturation_center"] = round(float(np.mean(sat_c)), 1)
R["sharpness_center_540"] = round(float(np.median(sharp_c)), 1)
R["noise_med"] = round(float(np.median(noise)), 2)
fm = np.array(flow) if flow else np.zeros((1, 3))
R["motion_mean_px"] = round(float(fm[:, 0].mean()), 2)
R["motion_first_1s"] = round(float(fm[: max(1, int(fps / 2)), 0].mean()), 2)
R["camera_shake"] = round(float(np.std(np.diff(fm[:, 1])) + np.std(np.diff(fm[:, 2]))), 2) if len(fm) > 2 else 0
# motion timeline per 0.5 s
step = max(1, int(fps / 4))
R["motion_timeline_0.5s"] = [round(float(fm[j:j+step, 0].mean()), 2) for j in range(0, len(fm), step)]

# contact sheet: 1 frame per 0.5 s (max 40), label time
idx = list(range(0, n, max(1, int(fps / 2))))[:40]
tiles = []
for j in idx:
    t = frames_small[j].copy()
    cv2.putText(t, f"{j/fps:.1f}s", (5, 22), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 0), 4)
    cv2.putText(t, f"{j/fps:.1f}s", (5, 22), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 255), 2)
    tiles.append(t)
cols = 8
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[r:r+cols]) for r in range(0, len(tiles), cols)]
sheet = np.vstack(rows)
cv2.imwrite(os.path.join(out, name + "_sheet.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 70])

# audio
wav = os.path.join(out, name + ".wav")
has_a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", vid], capture_output=True, text=True).stdout.strip()
R["has_audio"] = bool(has_a)
if has_a:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-ac", "1", "-ar", "16000", wav])
    e = subprocess.run(["ffmpeg", "-nostats", "-i", vid, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = (re.findall(r"I:\s+(-?[\d.]+) LUFS", e) or [None])[-1:]; m = None if not m or m[0] is None else type("M",(),{"group":lambda self,i,v=m[0]:v})(); R["lufs"] = float(m.group(1)) if m else None
    m = (re.findall(r"LRA:\s+([\d.]+) LU", e) or [None])[-1:]; m = None if not m or m[0] is None else type("M",(),{"group":lambda self,i,v=m[0]:v})(); R["lra"] = float(m.group(1)) if m else None
    m = re.search(r"Peak:\s+(-?[\d.]+) dBFS", e); R["true_peak"] = float(m.group(1)) if m else None
    import librosa
    y, sr = librosa.load(wav, sr=16000)
    if len(y) > 1600 and np.abs(y).max() > 1e-4:
        rms = librosa.feature.rms(y=y, frame_length=1600, hop_length=1600)[0]
        db = 20 * np.log10(rms + 1e-9)
        R["db_p95"] = round(float(np.percentile(db, 95)), 1); R["db_p10"] = round(float(np.percentile(db, 10)), 1)
        R["speech_floor_gap_db"] = round(R["db_p95"] - R["db_p10"], 1)
        R["quiet_share_below_-45"] = round(float((db < -45).mean()), 2)
        R["spectral_centroid_hz"] = round(float(librosa.feature.spectral_centroid(y=y, sr=sr).mean()), 0)
        # onset density
        on = librosa.onset.onset_detect(y=y, sr=sr, units="time")
        R["onsets_per_s"] = round(len(on) / max(dur, 0.1), 2)
        # tonal steadiness = music hint: fraction of frames with a strong stable chroma peak
        ch = librosa.feature.chroma_stft(y=y, sr=sr)
        R["chroma_peakiness"] = round(float((ch.max(0) / (ch.mean(0) + 1e-6)).mean()), 2)
        R["audio_timeline_0.5s_db"] = [round(float(x), 0) for x in 20 * np.log10(librosa.feature.rms(y=y, frame_length=8000, hop_length=8000)[0] + 1e-9)]
        try:
            from faster_whisper import WhisperModel
            global_model = WhisperModel("base.en", device="cpu", compute_type="int8")
            segs, _ = global_model.transcribe(y.astype(np.float32), vad_filter=True, word_timestamps=False)
            R["speech"] = [{"t0": round(s.start, 2), "t1": round(s.end, 2), "text": s.text.strip(), "nsp": round(s.no_speech_prob, 2)} for s in segs]
        except Exception as ex:
            R["speech_err"] = str(ex)[:200]
    else:
        R["audio_silent"] = True
json.dump(R, open(os.path.join(out, name + ".json"), "w"), indent=1)
print(json.dumps({k: v for k, v in R.items() if "timeline" not in k}))
