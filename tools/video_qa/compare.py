#!/usr/bin/env python3
"""Side-by-side contact sheet of REFERENCE vs RENDER at matching times (both resampled to the same timeline).
Usage: compare.py REF RENDER OUT.png [--n 16] [--ref-start S --ref-end E --ren-start S --ren-end E]
Row 1 = reference, row 2 = render, with time stamps, so mismatches in pose, emotion, framing, background and product are obvious."""
import argparse, subprocess, os, tempfile, glob
from PIL import Image, ImageDraw
p = argparse.ArgumentParser(); p.add_argument("ref"); p.add_argument("ren"); p.add_argument("out")
p.add_argument("--n", type=int, default=16)
p.add_argument("--ref-start", type=float, default=0); p.add_argument("--ref-end", type=float, default=None)
p.add_argument("--ren-start", type=float, default=0); p.add_argument("--ren-end", type=float, default=None)
a = p.parse_args()
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
def grab(f, s, e, n):
    e = e or dur(f); out = []
    for i in range(n):
        t = s + (e - s) * (i + 0.5) / n
        fn = tempfile.mktemp(suffix=".png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", f, "-frames:v", "1", fn], check=True)
        im = Image.open(fn).convert("RGB"); w = 200; im = im.resize((w, int(im.height * w / im.width)))
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 52, 14], fill=(0, 0, 0)); d.text((2, 1), f"{t:.2f}s", fill=(255, 255, 0)); out.append(im)
    return out
A = grab(a.ref, a.ref_start, a.ref_end, a.n); B = grab(a.ren, a.ren_start, a.ren_end, a.n)
per = 8; h = A[0].height
sheets = []
for s in range(0, a.n, per):
    sheet = Image.new("RGB", (per * 200, 2 * h + 4), (255, 0, 0))
    for k in range(min(per, a.n - s)):
        sheet.paste(A[s + k], (k * 200, 0)); sheet.paste(B[s + k], (k * 200, h + 4))
    sheets.append(sheet)
W = sheets[0].width; H = sum(s.height + 6 for s in sheets)
full = Image.new("RGB", (W, H), (30, 30, 30)); y = 0
for s in sheets: full.paste(s, (0, y)); y += s.height + 6
full.save(a.out); print(a.out, "rows: top = reference, bottom = render")
