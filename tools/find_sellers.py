#!/usr/bin/env python3
"""Find sellers whose videos already went viral, on Instagram and Facebook, and rank them. Apify key: network secret, no key in code.

  python3 tools/find_sellers.py search OUT.json DAYS MINVIEWS "comment cowgirl if you want one" "don't show this to a cowgirl"
  python3 tools/find_sellers.py page   OUT.json DAYS MINVIEWS ranch.wallet https://www.facebook.com/profile.php?id=ID

Options: --cap USD (whole job, default 0.40)   --only ig|fb
Takes 1-6 minutes. Video links in OUT.json expire: download the same day.
An empty result says whether the search read nothing (failed) or read posts that did not pass the filter.
"""
import json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.apify.com/v2/"


def call(path, body=None):
    r = urllib.request.Request(API + path, None if body is None else json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=90))


def run(actor, body, cap):
    r = call(f"acts/{actor}/runs?maxTotalChargeUsd={cap:.2f}&timeout=900", body)["data"]
    while r["status"] in ("READY", "RUNNING"):
        time.sleep(3)
        r = call(f"actor-runs/{r['id']}?waitForFinish=50")["data"]
    return call(f"datasets/{r['defaultDatasetId']}/items?clean=1"), r["status"]


def row(site, who, views, likes, comments, date, secs, url, caption, video):
    return dict(site=site, who=who, views=views or 0, likes=likes or 0, comments=comments or 0, date=str(date or "")[:10],
                seconds=round(secs) if secs else None, url=url, caption=(caption or "").replace("\n", " "), video=video)


def instagram(x):
    return row("IG", x.get("username") or x.get("authorUsername"), x.get("playCount") or x.get("plays"), x.get("likeCount") or x.get("likes"),
               x.get("commentCount") or x.get("comments"), x.get("takenAt") or x.get("postedAt"), x.get("videoDuration") or x.get("durationSeconds"), x.get("url") or x.get("reelUrl"), x.get("caption"), x.get("videoUrl"))


def facebook(x):
    who = x.get("pageName") or (x.get("author") or {}).get("name")
    ms = x.get("video_duration_ms")
    return row("FB", who, x.get("viewCount") or x.get("video_view_count"), x.get("reactionCount") or x.get("reactions_count"),
               x.get("commentCount") or x.get("comments_count"), x.get("publishedAt") or x.get("published_at"),
               ms / 1000 if ms else x.get("durationSeconds"), x["url"], x.get("caption") or x.get("message"), x.get("videoUrlHd") or x.get("videoUrlSd"))


def main():
    a, cap, only = sys.argv[1:], 0.40, None
    for flag in ("--cap", "--only"):
        if flag in a:
            i = a.index(flag)
            cap, only = (float(a[i + 1]), only) if flag == "--cap" else (cap, a[i + 1])
            del a[i:i + 2]
    if len(a) < 5 or a[0] not in ("search", "page"):
        sys.exit(__doc__)
    mode, out, days, least, terms = a[0], a[1], int(a[2]), int(a[3]), a[4:]
    lim = call("users/me/limits")["data"]
    left = lim["limits"]["maxMonthlyUsageUsd"] - lim["current"]["monthlyUsageUsd"]
    if left < cap:
        sys.exit(f"Only ${left:.2f} of Apify credit is left this month, less than the ${cap:.2f} cap. Lower --cap or wait.")
    # Facebook search stops after one page when a filter drops its posts, unless checkEveryQuery is on. Views are filtered here.
    if mode == "search":
        jobs = {"ig": ("memo23~instagram-reels-search-scraper", dict(queries=terms, maxResultsPerQuery=40, postedWithinDays=days, minimumViews=least, sortBy="most_viewed", compact=True), instagram),
                "fb": ("topapi~facebook-search-posts-scraper", dict(searchQueries=terms, postType="video", startDate=f"{days} days", maxPostsPerQuery=25, checkEveryQuery=True), facebook)}
    else:
        fb = [t for t in terms if "facebook.com" in t]
        ig = [t for t in terms if t not in fb]
        jobs = {}
        if ig:
            jobs["ig"] = ("deepmine~instagram-reels-search", dict(profiles=ig, maxReelsPerProfile=100, maxAgeDays=days, minPlays=least, includeComments=False), instagram)
        if fb:
            jobs["fb"] = ("laptime~facebook-reels-scraper", dict(startUrls=fb, postedAfter=f"{days} days", maxReelsPerSource=60, telemetry=False), facebook)
    jobs = {k: v for k, v in jobs.items() if only in (None, k)}
    if not jobs:
        sys.exit("Nothing to do: --only does not match the pages given.")
    rows, failed = {}, []
    with ThreadPoolExecutor() as ex:
        todo = {k: ex.submit(run, v[0], v[1], cap / len(jobs)) for k, v in jobs.items()}
        for k, f in todo.items():
            try:
                data, status = f.result()
            except Exception as e:
                failed.append(k)
                print(f"{k}: FAILED ({e})")
                continue
            got = [jobs[k][2](x) for x in data if x.get("url") or x.get("reelUrl")]
            keep = [r for r in got if r["views"] >= least]
            rows.update({r["url"]: r for r in keep})
            print(f"{k}: run {status}, {len(got)} videos came back, {len(keep)} with {least}+ views")
            if not got:
                failed.append(k)
                print(f"   Nothing came back from {k}. This is NOT proof that nobody sells it. Try shorter words, more days or fewer views.")
    best = sorted(rows.values(), key=lambda r: -r["views"])
    json.dump(best, open(out, "w"), indent=1)
    print("\nsite | page | views | likes % | comments per 1,000 | date | seconds | link | caption")
    for r in best[:60]:
        v = max(r["views"], 1)
        print(r["site"], r["who"], r["views"], f"{100 * r['likes'] / v:.1f}", f"{1000 * r['comments'] / v:.1f}", r["date"], r["seconds"], r["url"], r["caption"][:70], sep=" | ")
    after = call("users/me/limits")["data"]
    print(f"\n{len(best)} videos -> {out}. Apify used this month: ${after['current']['monthlyUsageUsd']:.2f} (updates with a delay)")
    sys.exit(1 if len(failed) == len(jobs) else 0)


if __name__ == "__main__":
    main()
