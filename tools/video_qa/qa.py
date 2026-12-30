#!/usr/bin/env python3
"""One-command post-render check: reference vs render.
Usage: qa.py REFERENCE.mp4 RENDER.mp4 OUTDIR
Runs: cut/background check on the render, pose + face measurement on both, and a side-by-side sheet. Prints a verdict with numbers.
Then READ the sheet (OUTDIR/compare.png) yourself: numbers cannot judge emotion, product accuracy, text or the look of the background."""
import sys, os, re, subprocess
ref, ren, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); here = os.path.dirname(os.path.abspath(__file__))
def run(*a): return subprocess.run(["python3", *a], capture_output=True, text=True).stdout
def clean(s): return "\n".join(l for l in s.splitlines() if not re.match(r"^(INFO|W0000|WARNING|I0000)", l))
cuts = run(f"{here}/cuts.py", ren); pr = clean(run(f"{here}/pose.py", ref)); pn = clean(run(f"{here}/pose.py", ren))
run(f"{here}/compare.py", ref, ren, f"{out}/compare.png", "--n", "16")
open(f"{out}/pose_reference.txt", "w").write(pr); open(f"{out}/pose_render.txt", "w").write(pn)
def steps(s):
    m = re.search(r"= ([\d.]+) steps/s", s); return float(m.group(1)) if m else None
def fast(s):
    m = re.search(r"fastest 0\.5 s window starts ([\d.]+)s, \+(\d+)", s); return (float(m.group(1)), int(m.group(2))) if m else None
def smile_on(s):
    for l in s.splitlines():
        m = re.match(r"\s*([\d.]+)\s+.*\|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", l)
        if m and float(m.group(2)) > 0.5: return float(m.group(1))
    return None
rs, ns = steps(pr), steps(pn); rf, nf = fast(pr), fast(pn); rsm, nsm = smile_on(pr), smile_on(pn)
print("=== CUTS / BACKGROUND (render)\n" + cuts.strip())
print("\n=== MOTION")
print(f"reference: {rs} steps/s, fastest approach {rf}\nrender:    {ns} steps/s, fastest approach {nf}")
flags = []
if rs and ns:
    r = ns / rs
    if r < 0.75: flags.append(f"RENDER LOCOMOTION TOO SLOW: {ns} vs {rs} steps/s (ratio {r:.2f}). Reference is faster; rewrite the move with explicit speed.")
    if r > 1.4: flags.append(f"render locomotion much faster than the reference ({ns} vs {rs} steps/s)")
if rf and nf:
    if abs(rf[0] - nf[0]) > 0.6: flags.append(f"APPROACH TIMING OFF: reference closes in at {rf[0]:.2f}s, render at {nf[0]:.2f}s")
    if nf[1] < 0.6 * rf[1]: flags.append(f"render approaches the camera much more slowly than the reference ({nf[1]} vs {rf[1]} points per 0.5 s)")
print("\n=== EXPRESSION (smile score above 0.5 first seen)")
print(f"reference: {rsm}s   render: {nsm}s")
if rsm and nsm and abs(rsm - nsm) > 0.7: flags.append(f"SMILE TIMING OFF: reference smiles from {rsm}s, render from {nsm}s")
if rsm and not nsm: flags.append("render never smiles (or face not found): check the sheet")
if "HARD CUT" in cuts: flags.append("HARD CUT in the render: unwanted re-composition or jump")
if "BACKGROUND CHANGED" in cuts: flags.append("background changes vs the opening frame: check shelves, signs and product placement on the sheet")
print("\n=== FLAGS\n" + ("\n".join("- " + f for f in flags) if flags else "none from the numbers"))
print(f"\nNow read {out}/compare.png (top row = reference, bottom row = render) and the two pose tables in {out}/.")
