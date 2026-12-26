#!/usr/bin/env python3
"""Rank collected LinkedIn posts by substance, not applause.

Input is a TSV or CSV the user filled in by hand: author,
format, topic, impressions, reactions, comments, reposts.
Ranking weights comments and reposts per thousand impressions
above reactions. No scraping; rows are what a human collected.

Usage:
    python3 tools/swipe.py captured.tsv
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

def rank(rows):
    out = []
    for row in rows:
        imp = num(row, "impressions")
        comments = num(row, "comments")
        reposts = num(row, "reposts")
        reactions = num(row, "reactions")
        per_k = (lambda v: round(v / imp * 1000, 2) if imp else 0.0)
        worth = round(per_k(comments) * 3 + per_k(reposts) * 2
                      + per_k(reactions) * 0.5, 2)
        out.append({"author": row.get("author", ""),
                    "format": row.get("format", ""),
                    "topic": row.get("topic", ""),
                    "impressions": int(imp),
                    "comments_per_1k": per_k(comments),
                    "reposts_per_1k": per_k(reposts),
                    "reactions_per_1k": per_k(reactions),
                    "worth": worth})
    return sorted(out, key=lambda r: -r["worth"])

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
    ranked = rank(rows)
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print("%7.2f  %-18s %-10s comments/1k %-6s %s"
                  % (r["worth"], r["author"][:18], r["format"][:10],
                     r["comments_per_1k"], r["topic"][:50]))
        if len(ranked) < 8:
            print("note: %d rows is a small sample; treat ranking as a hint"
                  % len(ranked), file=sys.stderr)
    return 0

if __name__ == "__main__":
    sys.exit(main())
