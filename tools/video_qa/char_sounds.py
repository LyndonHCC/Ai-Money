#!/usr/bin/env python3
"""One-to-one character sounds without music (used by the sound-match agent).

  sheet   STEM.wav [STEM2.wav ...] --out DIR         50 ms envelope bursts + spectrogram PNG per stem
  extract STEM.wav --win s0:s1 [--win ...] --out OUT.wav [--thr -52] [--k 1.2]
          music-free slice: STFT excess over a 0.8 s per-bin time median, only inside the windows,
          blob mask applied to the original STFT (method that worked on the Grinch ladder v5)
  place   --len SECONDS --out MIX.wav SLICE.wav@src_start:src_end@dst_time[@gain_db] ...
          put slices (each one piece) on our render's clock; static gain + soft limit
  check   MIX.wav --ref REFSLICES.wav                LUFS-ish RMS, peak, 50 ms envelope correlation
"""
import sys, argparse, subprocess, numpy as np
from scipy import signal, ndimage
import soundfile as sf

SR = 48000

def load(p):
    # any audio or video file -> mono float at 48 kHz (ffmpeg decodes mp3/flac/mov/mp4)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)

def env_db(x, hop=0.05):
    n = int(SR * hop)
    m = len(x) // n
    r = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12)
    return 20 * np.log10(r)

def spec_png(x, path, title):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, t, S = signal.stft(x, SR, nperseg=2048, noverlap=2048 - 256)
    D = 20 * np.log10(np.abs(S) + 1e-9)
    plt.figure(figsize=(14, 5))
    plt.pcolormesh(t, f, D, vmin=D.max() - 80, vmax=D.max(), shading="auto", cmap="magma")
    plt.ylim(0, 8000); plt.title(title); plt.xlabel("s"); plt.colorbar()
    plt.xticks(np.arange(0, t[-1] + 0.5, 0.5))
    plt.grid(alpha=0.2); plt.tight_layout(); plt.savefig(path, dpi=80); plt.close()

def cmd_sheet(a):
    import os
    os.makedirs(a.out, exist_ok=True)
    for p in a.stems:
        x = load(p); e = env_db(x)
        name = os.path.basename(p).rsplit(".", 1)[0]
        spec_png(x, f"{a.out}/{name}_spec.png", name)
        floor = np.percentile(e, 20)
        on = e > max(floor + 10, -50)
        lab, n = ndimage.label(on)
        print(f"== {name}  floor {floor:.1f} dB")
        for i in range(1, n + 1):
            idx = np.where(lab == i)[0]
            pk = idx[e[idx].argmax()]
            print(f"  {idx[0]*0.05:6.2f}-{(idx[-1]+1)*0.05:6.2f} s  peak {pk*0.05:6.2f} s  {e[pk]:6.1f} dB")

def cmd_extract(a):
    x = load(a.stem)
    f, t, S = signal.stft(x, SR, nperseg=2048, noverlap=2048 - 256)
    M = np.abs(S)
    hop_s = 256 / SR
    if a.noise:
        # breath/sigh under singing: drop the harmonic peaks (median ACROSS frequency, about 560 Hz wide),
        # keep only the smooth noise bed, then look for the bed rising over its own time median
        fbed = ndimage.median_filter(M, size=(25, 1))
        S = S * np.minimum(1.0, fbed / (M + 1e-12))
        M = np.abs(S)
        if a.fmin: S[f < a.fmin] = 0; M = np.abs(S)
    med = ndimage.median_filter(M, size=(1, max(3, int(a.tmed / hop_s) | 1)))
    ex = M - a.k * med
    exdb = 20 * np.log10(np.maximum(ex, 1e-9))
    mask = exdb > a.thr
    win = np.zeros_like(t, bool)
    for w in a.win:
        s0, s1 = map(float, w.split(":"))
        win |= (t >= s0 - 0.06) & (t <= s1 + 0.12)
    mask &= win[None, :]
    mask = ndimage.binary_closing(mask, np.ones((5, 9)))
    mask = ndimage.binary_opening(mask, np.ones((2, 3)))
    mask = ndimage.binary_dilation(mask, np.ones((3, 5)))
    soft = ndimage.gaussian_filter(mask.astype(float), (1.0, 2.0))
    _, y = signal.istft(S * soft, SR, nperseg=2048, noverlap=2048 - 256)
    y = y[:len(x)]
    g = np.zeros(len(y))
    for w in a.win:
        s0, s1 = map(float, w.split(":"))
        i0, i1 = int(max(0, s0 - 0.06) * SR), int((s1 + 0.12) * SR)
        g[i0:i1] = 1
    g = ndimage.uniform_filter1d(g, int(0.02 * SR))
    y *= g
    sf.write(a.out, y, SR)
    spec_png(y, a.out.replace(".wav", "_spec.png"), "extracted " + a.out)
    print("wrote", a.out, "peak dB", 20 * np.log10(np.abs(y).max() + 1e-9))

def cmd_place(a):
    out = np.zeros(int(a.len * SR))
    for item in a.items:
        parts = item.split("@")
        path, (s0, s1), dst = parts[0], map(float, parts[1].split(":")), float(parts[2])
        gdb = float(parts[3]) if len(parts) > 3 else 0.0
        x = load(path)[int(s0 * SR):int(s1 * SR)]
        fl = int(0.02 * SR)
        x[:fl] *= np.linspace(0, 1, fl); x[-fl:] *= np.linspace(1, 0, fl)
        i = int(dst * SR); j = min(len(out), i + len(x))
        out[i:j] += x[:j - i] * 10 ** (gdb / 20)
    b, aa = signal.butter(2, 60 / (SR / 2), "high")
    out = signal.lfilter(b, aa, out)
    pk = np.abs(out).max() + 1e-9
    out *= 10 ** (a.gain / 20) if a.gain else 0.84 / pk
    out = np.tanh(out / 0.89) * 0.89
    sf.write(a.out, out, SR)
    print("wrote", a.out)

def cmd_check(a):
    m = load(a.mix)
    e = env_db(m)
    print(f"rms {20*np.log10(np.sqrt((m**2).mean())+1e-9):.1f} dBFS  peak {20*np.log10(np.abs(m).max()+1e-9):.1f} dBFS  quiet(<-45) {(e<-45).mean()*100:.0f}%")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.mix, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    for line in r.splitlines()[-12:]:
        if "I:" in line or "Peak:" in line: print(" ", line.strip())
    if a.ref:
        rr = env_db(load(a.ref)); n = min(len(rr), len(e))
        print(f"envelope corr vs ref slices: {np.corrcoef(rr[:n], e[:n])[0,1]:.2f}")

def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    q = s.add_parser("sheet"); q.add_argument("stems", nargs="+"); q.add_argument("--out", default="sheet")
    q = s.add_parser("extract"); q.add_argument("stem"); q.add_argument("--win", action="append", required=True)
    q.add_argument("--out", required=True); q.add_argument("--thr", type=float, default=-52); q.add_argument("--k", type=float, default=1.2)
    q.add_argument("--noise", action="store_true", help="keep only the noisy part (breath, sigh) and drop sung harmonics")
    q.add_argument("--fmin", type=float, default=0, help="with --noise: drop everything under this frequency (Hz)")
    q.add_argument("--tmed", type=float, default=0.8, help="time-median length for the background (s)")
    q = s.add_parser("place"); q.add_argument("--len", type=float, required=True); q.add_argument("--out", required=True)
    q.add_argument("--gain", type=float, default=0); q.add_argument("items", nargs="+")
    q = s.add_parser("check"); q.add_argument("mix"); q.add_argument("--ref")
    a = p.parse_args()
    {"sheet": cmd_sheet, "extract": cmd_extract, "place": cmd_place, "check": cmd_check}[a.c](a)

if __name__ == "__main__":
    main()
