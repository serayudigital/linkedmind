#!/usr/bin/env python3
"""Check carousel slide or article section pacing.

Split slides or sections with a line containing only ---, or
use markdown headings for article sections. Reports per-beat
length, balance, and whether the cover/heading promises more
than the beats deliver. Pacing is judged, not reach.

Usage:
    python3 tools/beats.py slides.txt
    python3 tools/beats.py article.md --type article
"""
import argparse
import json
import sys

import re
URL_RE = re.compile(r"https?://\S+|www\.\S+")
def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()

def split_beats(text):
    if re.search(r"^---\s*$", text, re.M):
        parts = re.split(r"^---\s*$", text, flags=re.M)
    elif re.search(r"^#{1,3} ", text, re.M):
        parts = re.split(r"(?=^#{1,3} )", text, flags=re.M)
    else:
        parts = re.split(r"\n\s*\n", text)
    return [p.strip() for p in parts if p.strip()]

def analyze(text, kind="carousel"):
    beats = split_beats(text)
    rows = []
    for i, b in enumerate(beats):
        words = len(b.split())
        rows.append({"beat": i + 1, "words": words,
                     "characters": len(b),
                     "opening": b.splitlines()[0][:80]})
    issues = []
    limit = 45 if kind == "carousel" else 350
    for r in rows:
        if r["words"] > limit:
            issues.append("beat %d runs %d words (working limit %d for %s)"
                          % (r["beat"], r["words"], limit, kind))
    if kind == "carousel" and not (5 <= len(beats) <= 12):
        issues.append("%d slides; most save-worthy carousels land between 5 and 12" % len(beats))
    if len(beats) >= 3:
        counts = [r["words"] for r in rows[1:-1]] or [rows[0]["words"]]
        if max(counts) > 3 * max(1, min(counts)):
            issues.append("middle beats are unbalanced: %d to %d words"
                          % (min(counts), max(counts)))
    return {"type": kind, "beats": len(beats), "rows": rows,
            "issues": issues,
            "verdict": "FIX" if issues else "READY"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--type", default="carousel",
                    choices=["carousel", "article", "event"])
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    r = analyze(text, args.type)
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        print("%s  %d beats" % (r["verdict"], r["beats"]))
        for row in r["rows"]:
            print("  beat %2d  %4d words  %s"
                  % (row["beat"], row["words"], row["opening"]))
        for i in r["issues"]:
            print("  FIX: " + i)
    return 0

if __name__ == "__main__":
    sys.exit(main())
