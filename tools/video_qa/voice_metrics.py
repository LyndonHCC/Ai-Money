#!/usr/bin/env python3
"""Measure how human a video's spoken voice sounds, so our voice lines can be
compared with the reference's real people (voice study, Dec 17).

Usage:
  python3 tools/video_qa/voice_metrics.py VIDEO [VIDEO ...] --out results.json [--no-demucs]

For each file: demucs htdemucs vocals stem (removes songs and foley), faster-whisper
word times on the stem, then inside the spoken words:
  f0_med_hz          median pitch (pyin)              man ~100-150, woman ~170-260, teen boy ~150-260
  f0_range_st        pitch range p10-p90 in semitones (flat/robotic < ~3, lively talk 5-10)
  f0_move_st         mean |pitch step| per 50 ms in semitones (intonation movement)
  voiced_share       share of speech frames with a pitch (whisper/breathy < 0.3)
  hiss_ratio         energy >3 kHz / <3 kHz in speech (whisper ~0.3+, phone voice ~0.05-0.15)
  centroid_hz        brightness of the voice (studio TTS is often brighter than phone audio)
  word_db_std        loudness spread across words (monotone < ~2.5 dB)
  rate_syl_s         syllables per second while talking (casual talk 4-6.5)
  gap_med_s          median pause between words
  tail_drop_db       how fast the voice dies after a word end (dry booth = big drop, real room = small)
  floor_gap_db       speech level over the level between words in the FULL mix (studio silence = 40+ dB,
                     real phone video 10-20 dB)
  whisper_logprob    whisper confidence (garbled or slurred < -0.6)
Needs: pip install demucs librosa faster-whisper soundfile
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np


def load(path, sr):
    import librosa
    y, _ = librosa.load(path, sr=sr, mono=True)
    return y


def stem(video, tmp, use_demucs=True):
    wav = os.path.join(tmp, "mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "2", "-ar", "44100", wav], check=True)
    if not use_demucs:
        return wav, wav
    subprocess.run([sys.executable, "-m", "demucs", "-n", "htdemucs", "--two-stems", "vocals", "-o", tmp, wav],
                   check=True, capture_output=True)
    return wav, os.path.join(tmp, "htdemucs", "mix", "vocals.wav")


_model = None


def words_of(y16):
    global _model
    from faster_whisper import WhisperModel
    if _model is None:
        _model = WhisperModel(os.environ.get("VM_WHISPER", "small.en"), device="cpu", compute_type="int8")
    segs, _ = _model.transcribe(y16.astype(np.float32), word_timestamps=True, vad_filter=False)
    out, lps = [], []
    for s in segs:
        lps.append(s.avg_logprob)
        for w in s.words or []:
            out.append((w.start, w.end, w.word.strip()))
    return out, (float(np.mean(lps)) if lps else None)


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if w.isdigit():
        return 1
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1 and not w.endswith("le"):
        n -= 1
    return max(1, n)


def measure(video, use_demucs=True):
    import librosa
    with tempfile.TemporaryDirectory() as tmp:
        mixp, vocp = stem(video, tmp, use_demucs)
        sr = 22050
        voc = load(vocp, sr)
        mix = load(mixp, sr)
        y16 = load(vocp, 16000)
    words, lp = words_of(y16)
    words = [w for w in words if w[1] > w[0] and re.search(r"[A-Za-z0-9]", w[2])]
    res = {"file": os.path.basename(video), "text": " ".join(w[2] for w in words), "n_words": len(words),
           "whisper_logprob": lp}
    if not words:
        return res
    hop = 512
    t = librosa.frames_to_time(np.arange(1 + len(voc) // hop), sr=sr, hop_length=hop)
    sp = np.zeros(len(t), bool)
    for a, b, _ in words:
        sp |= (t >= a) & (t <= b)
    f0, vf, _ = librosa.pyin(voc, fmin=65, fmax=700, sr=sr, frame_length=2048, hop_length=hop)
    n = min(len(f0), len(sp))
    f0, vf, spn = f0[:n], vf[:n], sp[:n]
    rms_v = librosa.feature.rms(y=voc, frame_length=2048, hop_length=hop)[0][:n]
    loud = spn & (20 * np.log10(rms_v + 1e-9) > 20 * np.log10(np.max(rms_v) + 1e-9) - 35)
    fv = f0[loud & vf]
    res["voiced_share"] = float(np.mean(vf[loud])) if loud.any() else None
    if len(fv) > 5:
        st = 12 * np.log2(fv / 100.0)
        res["f0_med_hz"] = float(np.median(fv))
        res["f0_range_st"] = float(np.percentile(st, 90) - np.percentile(st, 10))
        step = 12 * np.log2(f0[1:] / f0[:-1])
        ok = (loud & vf)[1:] & (loud & vf)[:-1] & np.isfinite(step)
        res["f0_move_st"] = float(np.mean(np.abs(step[ok]))) if ok.any() else None
    S = np.abs(librosa.stft(voc, n_fft=2048, hop_length=hop))[:, :n]
    fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
    hi, lo = S[fr > 3000].sum(0), S[(fr > 80) & (fr <= 3000)].sum(0)
    if loud.any():
        res["hiss_ratio"] = float(np.median(hi[loud] / (lo[loud] + 1e-9)))
        cen = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
        res["centroid_hz"] = float(np.median(cen[loud]))
    wdb = []
    for a, b, _ in words:
        m = (t[:n] >= a) & (t[:n] <= b)
        if m.any():
            wdb.append(20 * np.log10(np.max(rms_v[m]) + 1e-9))
    res["word_db_std"] = float(np.std(wdb)) if len(wdb) > 1 else None
    # talking stretches: words joined when the gap is under 0.5 s
    runs, cur = [], [words[0][0], words[0][1], syllables(words[0][2])]
    gaps = []
    for a, b, w in words[1:]:
        g = a - cur[1]
        gaps.append(max(0.0, g))
        if g < 0.5:
            cur[1] = b; cur[2] += syllables(w)
        else:
            runs.append(cur); cur = [a, b, syllables(w)]
    runs.append(cur)
    dur = sum(r[1] - r[0] for r in runs)
    res["rate_syl_s"] = float(sum(r[2] for r in runs) / dur) if dur > 0.2 else None
    res["gap_med_s"] = float(np.median(gaps)) if gaps else None
    # room tail: dB drop 0 -> 150 ms after a word end that is followed by >= 250 ms gap
    drops = []
    db_v = 20 * np.log10(rms_v + 1e-9)
    for i, (a, b, _) in enumerate(words):
        nxt = words[i + 1][0] if i + 1 < len(words) else b + 1
        if nxt - b >= 0.25:
            i0 = np.searchsorted(t[:n], b - 0.05); i1 = np.searchsorted(t[:n], b + 0.15)
            if i1 < n and i1 > i0:
                drops.append(np.max(db_v[max(0, i0 - 3):i0 + 1]) - db_v[i1])
    res["tail_drop_db"] = float(np.median(drops)) if drops else None
    # speech over floor in the full mix, inside the speech span
    rms_m = 20 * np.log10(librosa.feature.rms(y=mix, frame_length=2048, hop_length=hop)[0][:n] + 1e-9)
    span = (t[:n] >= words[0][0]) & (t[:n] <= words[-1][1])
    gapm = span & ~spn
    if spn.any() and gapm.sum() > 3:
        res["floor_gap_db"] = float(np.percentile(rms_m[spn], 95) - np.percentile(rms_m[gapm], 10))
    # per phrase (words joined when the gap is under 0.4 s): who says what, how
    phr, cur = [], [words[0]]
    for w in words[1:]:
        if w[0] - cur[-1][1] < 0.4:
            cur.append(w)
        else:
            phr.append(cur); cur = [w]
    phr.append(cur)
    res["phrases"] = []
    for ph in phr:
        a, b = ph[0][0], ph[-1][1]
        m = loud & (t[:n] >= a) & (t[:n] <= b)
        d = {"t": [round(a, 2), round(b, 2)], "text": " ".join(w[2] for w in ph)}
        fvp = f0[m & vf]
        if m.sum() > 2:
            d["voiced"] = round(float(np.mean(vf[m])), 2)
            d["hiss"] = round(float(np.median(hi[m] / (lo[m] + 1e-9))), 3)
        if len(fvp) > 4:
            stp = 12 * np.log2(fvp / 100.0)
            d["f0"] = round(float(np.median(fvp)))
            d["range_st"] = round(float(np.percentile(stp, 90) - np.percentile(stp, 10)), 1)
        syl = sum(syllables(w[2]) for w in ph)
        d["syl_s"] = round(syl / max(b - a, 0.15), 1)
        d["db"] = round(float(np.percentile(db_v[(t[:n] >= a) & (t[:n] <= b)], 95)), 1) if m.any() else None
        res["phrases"].append(d)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("videos", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-demucs", action="store_true")
    a = ap.parse_args()
    out = json.load(open(a.out)) if os.path.exists(a.out) else {}
    for v in a.videos:
        k = os.path.basename(v)
        if k in out:
            continue
        try:
            out[k] = measure(v, not a.no_demucs)
        except Exception as e:  # keep going on one bad file
            out[k] = {"file": k, "error": str(e)}
        print(json.dumps(out[k])[:300], flush=True)
        json.dump(out, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
