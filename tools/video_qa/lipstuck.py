#!/usr/bin/env python3
"""lipstuck.py - finds the lip-sync faults viewers notice in FAST speech, where lipcheck.py's correlation fails even on real people.
Usage: lipstuck.py VIDEO VOICE.wav X,Y CROP WORDS.json T0 [LABEL]
  X,Y   face centre as fractions, CROP share of width; WORDS.json = [[start,end,word],..] on the voice clock;
  T0    voice-clock time of the video's first frame; VOICE = the voice slice that belongs to this video
Prints: stuck = mouth shape frozen >= 0.3 s while he speaks; open = mouth open >= 0.2 s in a pause;
closures = share of words starting/ending with b/p/m where the lips really close (opening < .06) near that edge."""
import sys, json, subprocess, os, tempfile, numpy as np
vid, aud, xy, crop, words, t0 = sys.argv[1:7]; t0 = float(t0); label = sys.argv[7] if len(sys.argv) > 7 else vid
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(tempfile.mkdtemp(), "l")
subprocess.run([sys.executable, here + "/lipcheck.py", vid, "--face", xy, "--audio", aud, "--crop", crop, "--out", out],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
if len(sys.argv) > 8: os.replace(out + "_strip.jpg", sys.argv[8])
d = json.load(open(out + ".json")); t = np.array(d["t"]) + t0; op = np.array(d["open"]); db = np.array(d["db"])
W = [w for w in json.load(open(words)) if w[1] > t[0] and w[0] < t[-1]]
dt = t[1] - t[0]; n, m = int(round(.3 / dt)), int(round(.2 / dt)); top = np.percentile(db, 98)
def runs(kind, test, k):
    r = []
    for i in range(len(t) - k):
        if test(i, k):
            if r and t[i] <= r[-1][1]: r[-1][1] = t[i + k]
            else: r.append([t[i], t[i + k]])
    return [(round(float(a), 2), round(float(b), 2), " ".join(w[2] for w in W if w[1] > a and w[0] < b)) for a, b in r]
stuck = runs("stuck", lambda i, k: (db[i:i + k] > top - 20).mean() > .7 and np.ptp(op[i:i + k]) < .07, n)
opened = runs("open", lambda i, k: (db[i:i + k] < top - 26).all() and op[i:i + k].min() > .1, m)
ok = tot = 0; miss = []
for a, b, w in W:
    s = w.lower().strip(".,?!")
    for edge, ch in ((a, s[0]), (b, s[-1])):
        if ch in "bpm":
            z = op[(t > edge - .17) & (t < edge + .17)]
            if len(z): tot += 1; c = z.min() < .06; ok += c; miss += [] if c else [s]
print(json.dumps(dict(label=label, found=d["found"], corr=d["corr"], lag=d["lag"], stuck=stuck, open_in_pause=opened,
                      stuck_s=round(sum(b - a for a, b, _ in stuck), 2), open_s=round(sum(b - a for a, b, _ in opened), 2), closures=f"{ok}/{tot}", missed=miss)))
