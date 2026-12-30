#!/usr/bin/env python3
"""Find recent high-play reels of product sellers on Instagram via Apify (about $0.0007 per reel that passes; filtered reels are free).

Usage: python3 tools/ig_ai_sellers.py OUT.json DAYS MINPLAYS (--pages handle ... | --search "comment cup if you want one" ...)
Search terms that work: the sellers' own caption wording, "comment ___ if you want one usa".
Use at most 12 pages or 6 searches a run, at most 5 runs at once. No key in code (network secret for api.apify.com).
"""
import json, sys, urllib.request
out, days, plays, mode, terms = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5:]
q = dict(maxAgeDays=days, minPlays=plays, includeDetails=True, includeComments=False, maxResults=300)
q.update(dict(profiles=terms, maxReelsPerProfile=40) if mode == "--pages"
         else dict(keywords=terms, requireKeywordMatch=False, maxResultsPerKeyword=90))
u = "https://api.apify.com/v2/acts/deepmine~instagram-reels-search/run-sync-get-dataset-items?maxTotalChargeUsd=0.25"
r = urllib.request.Request(u, json.dumps(q).encode(), {"Content-Type": "application/json"})
d = json.load(urllib.request.urlopen(r, timeout=290))
json.dump(d, open(out, "w"))
for x in sorted(d, key=lambda x: -(x.get("plays") or 0)):
    print(x["authorUsername"], x["plays"], x["likes"], x["comments"], x["postedAt"][:10], x["reelUrl"])
