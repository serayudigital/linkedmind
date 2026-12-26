#!/usr/bin/env python3
"""Read your own LinkedIn post metrics back as a decision.

Input TSV/CSV: date, format, impressions, reactions, comments,
reposts, profile_views, and optionally hook_score. Answers
which format earns the most worth per thousand impressions,
which lever is not being pulled, and whether higher hook
scores paid off for this account. No benchmarks; your rows are
compared to each other, with sample-size honesty.

Usage:
    python3 tools/analytics.py posts.tsv
"""
import argparse
import csv
import json
import sys

import re
URL_RE = re.compile(r"https?://\S+|www\.\S+")
def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()

def num(row, key):
    try:
        return float(str(row.get(key, "")).replace(",", "") or 0)
    except ValueError:
        return 0.0

def analyze(rows):
    posts = []
    for row in rows:
        imp = num(row, "impressions")
        if imp <= 0:
            continue
        per_k = lambda v: v / imp * 1000
        posts.append({
            "date": row.get("date", ""), "format": row.get("format", "post"),
            "impressions": imp,
            "comments_per_1k": per_k(num(row, "comments")),
            "reposts_per_1k": per_k(num(row, "reposts")),
            "reactions_per_1k": per_k(num(row, "reactions")),
            "profile_views_per_1k": per_k(num(row, "profile_views")),
            "hook_score": num(row, "hook_score") or None})
    if not posts:
        return {"posts": 0, "note": "no rows with impressions"}
    formats = {}
    for p in posts:
        f = formats.setdefault(p["format"], [])
        f.append(p)
    fmt_rows = []
    for name, group in formats.items():
        avg = lambda k: round(sum(g[k] for g in group) / len(group), 2)
        worth = round(avg("comments_per_1k") * 3
                      + avg("profile_views_per_1k") * 2
                      + avg("reposts_per_1k") * 2
                      + avg("reactions_per_1k") * 0.5, 2)
        fmt_rows.append({"format": name, "posts": len(group),
                         "comments_per_1k": avg("comments_per_1k"),
                         "profile_views_per_1k": avg("profile_views_per_1k"),
                         "reactions_per_1k": avg("reactions_per_1k"),
                         "worth": worth})
    fmt_rows.sort(key=lambda r: -r["worth"])
    levers = {"comments": sum(p["comments_per_1k"] for p in posts),
              "profile_views": sum(p["profile_views_per_1k"] for p in posts),
              "reposts": sum(p["reposts_per_1k"] for p in posts)}
    weakest_lever = min(levers, key=levers.get)
    scored = [p for p in posts if p["hook_score"]]
    hook_note = "hook scores not recorded"
    if len(scored) >= 6:
        hi = [p for p in scored if p["hook_score"] >= 70]
        lo = [p for p in scored if p["hook_score"] < 70]
        if hi and lo:
            hi_c = sum(p["comments_per_1k"] for p in hi) / len(hi)
            lo_c = sum(p["comments_per_1k"] for p in lo) / len(lo)
            hook_note = ("higher hook scores earned %.2f comments/1k vs %.2f for lower ones, for this account"
                         % (hi_c, lo_c))
    best = fmt_rows[0]
    return {"posts": len(posts), "formats": fmt_rows,
            "weakest_lever": weakest_lever,
            "hook_finding": hook_note,
            "recommendation": "lean into %s (worth %.2f per 1k impressions) and work the %s lever next"
                              % (best["format"], best["worth"], weakest_lever),
            "sample_note": ("small sample: %d posts; treat as a hint, not a verdict" % len(posts))
                           if len(posts) < 10 else "sample is usable for format decisions"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    delim = "\t" if "\t" in text.splitlines()[0] else ","
    rows = list(csv.DictReader(text.splitlines(), delimiter=delim))
    r = analyze(rows)
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        if not r["posts"]:
            print(r["note"]); return 0
        for f in r["formats"]:
            print("%-12s %2d posts  worth %7.2f  comments/1k %-6s profile/1k %s"
                  % (f["format"], f["posts"], f["worth"],
                     f["comments_per_1k"], f["profile_views_per_1k"]))
        print("weakest lever: " + r["weakest_lever"])
        print(r["hook_finding"])
        print("recommendation: " + r["recommendation"])
        print(r["sample_note"], file=sys.stderr)
    return 0

if __name__ == "__main__":
    sys.exit(main())
