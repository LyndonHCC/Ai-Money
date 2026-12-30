#!/usr/bin/env python3
"""Extract frames with burned-in timestamps and build contact sheets.
Usage: frames.py VIDEO OUTDIR [--fps 10] [--start S] [--end E] [--cols 7] [--width 270] [--crop x,y,w,h]
Use --fps 10 for the whole clip, then --fps 20 with --start/--end around every fast move (runs, falls, turns, reveals)."""
import argparse, os, subprocess, glob
from PIL import Image, ImageDraw

p = argparse.ArgumentParser()
p.add_argument("video"); p.add_argument("outdir")
p.add_argument("--fps", type=float, default=10)
p.add_argument("--start", type=float, default=0); p.add_argument("--end", type=float, default=None)
p.add_argument("--cols", type=int, default=7); p.add_argument("--width", type=int, default=270)
p.add_argument("--crop", default=None, help="x,y,w,h in pixels of the source frame (zoom on a person)")
a = p.parse_args()
os.makedirs(a.outdir, exist_ok=True)
for f in glob.glob(os.path.join(a.outdir, "f_*.png")): os.remove(f)
vf = [f"fps={a.fps}"]
if a.crop: vf.insert(0, "crop=" + a.crop)
cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(a.start)]
if a.end is not None: cmd += ["-t", str(a.end - a.start)]
cmd += ["-i", a.video, "-vf", ",".join(vf), os.path.join(a.outdir, "f_%04d.png")]
subprocess.run(cmd, check=True)
files = sorted(glob.glob(os.path.join(a.outdir, "f_*.png")))
tiles = []
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    h = int(im.height * a.width / im.width)
    im = im.resize((a.width, h))
    t = a.start + i / a.fps
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 70, 16], fill=(0, 0, 0)); d.text((3, 2), f"{t:.2f}s", fill=(255, 255, 0))
    tiles.append(im)
per = a.cols * 6
for s in range(0, len(tiles), per):
    chunk = tiles[s:s + per]; rows = (len(chunk) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * a.width, rows * tiles[0].height))
    for k, im in enumerate(chunk): sheet.paste(im, ((k % a.cols) * a.width, (k // a.cols) * tiles[0].height))
    out = os.path.join(a.outdir, f"sheet_{s // per + 1}.png"); sheet.save(out); print(out)
print(len(files), "frames")
