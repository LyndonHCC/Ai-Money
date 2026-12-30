#!/usr/bin/env python3
"""Public Instagram reels of one or more accounts, via Apify (about $0.0026 per reel on the free plan).

Usage: python3 tools/ig_reels.py OUT.json LIMIT handle [handle ...]
The Apify token is a network secret for api.apify.com on the environment; no key in code.
videoUrl links in the output expire, so download videos right after the pull.
"""
import json, sys, urllib.request

out, limit, handles = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
cap = round(limit * len(handles) * 0.003 + 0.05, 2)  # hard spending cap for this run, USD
url = ("https://api.apify.com/v2/acts/apify~instagram-reel-scraper/run-sync-get-dataset-items"
       f"?maxTotalChargeUsd={cap}")
req = urllib.request.Request(url, json.dumps({"username": handles, "resultsLimit": limit}).encode(),
                             {"Content-Type": "application/json"})
data = json.load(urllib.request.urlopen(req, timeout=300))
json.dump(data, open(out, "w"))
print(f"{len(data)} reels -> {out} (cap ${cap})")
