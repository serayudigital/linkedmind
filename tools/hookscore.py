#!/usr/bin/env python3
"""Rank LinkedIn first lines on five properties.

Properties: promise, specificity, curiosity, brevity, honesty of
shape. The opening must survive the feed preview before "see
more". Scores estimate quality against written criteria; they
do not predict impressions or comments.

Usage:
    python3 tools/hookscore.py hooks.txt
    python3 tools/hookscore.py --hook "I charged for the formatting."
"""
import argparse
import json
import os
import sys

import re
URL_RE = re.compile(r"https?://\S+|www\.\S+")
def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_HOOKS = os.path.join(REPO, "shared", "knowledge", "hooks.json")
GREETINGS = ("hi ", "hello", "hey ", "good morning", "excited to",
             "thrilled to", "humbled", "just sharing", "announcement",
             "unpopular opinion", "hot take", "i am pleased")
CURIOSITY = ("but", "instead", "stopped", "failed", "mistake",
             "never", "wrong", "cost", "nobody", "until")
CONCRETE = ("template", "clause", "invoice", "contract", "price",
            "client", "example", "step", "checklist", "screenshot",
            "hour", "week", "cost", "salary", "budget", "deadline")

def classify(line):
    low = line.lower()
    if re.search(r"\b(paid|charged|cost|lost|wasted)\b", low):
        return "cost"
    if re.search(r"\b(failed|does not work|doesn't work|wrong)\b", low):
        return "contradiction"
    if low.startswith(("i stopped", "i quit", "i no longer")):
        return "confession"
    if "that is when" in low or "that's when" in low:
        return "scene"
    if re.search(r"\b(check|checklist|points|steps|rules)\b", low) and re.search(r"\d", line):
        return "checklist"
    if re.search(r"\d", line):
        return "number"
    if line.strip().endswith("?"):
        return "question"
    return "claim"

def score_hook(line):
    low = line.lower()
    length = len(line)
    promise = 45 + (25 if length <= 120 else 0) + \
        (20 if any(c in low for c in CONCRETE) else 0) - \
        (50 if low.startswith(GREETINGS) else 0)
    specificity = 25 + (45 if re.search(r"\d", line) else 0) + \
        min(30, sum(10 for c in CONCRETE if c in low))
    curiosity = 40 + (30 if "?" in line else 0) + \
        (25 if any(c in low for c in CURIOSITY) else 0)
    brevity = 95 if length <= 90 else 75 if length <= 140 else \
        50 if length <= 220 else 15
    honesty = 80 - (40 if any(b in low for b in
                              ("guaranteed", "secret nobody",
                               "you won't believe", "10x your",
                               "overnight")) else 0)
    parts = {"promise": promise, "specificity": specificity,
             "curiosity": curiosity, "brevity": brevity,
             "honesty": honesty}
    parts = {k: max(0, min(100, round(v))) for k, v in parts.items()}
    total = round(parts["promise"] * 0.30 +
                  parts["specificity"] * 0.25 +
                  parts["curiosity"] * 0.20 +
                  parts["brevity"] * 0.15 +
                  parts["honesty"] * 0.10, 1)
    weakest = min(parts, key=parts.get)
    return {"hook": line, "score": total, "type": classify(line),
            "length": length, "parts": parts, "weakest": weakest}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-",
                    help="file with one hook per line, or - for stdin")
    ap.add_argument("--hook", help="score a single hook")
    ap.add_argument("--hooks", default=DEFAULT_HOOKS)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.hook:
        lines = [args.hook]
    else:
        lines = [l.strip() for l in read_input(args.input).splitlines()
                 if l.strip()]
    if not lines:
        print("No hooks.", file=sys.stderr)
        return 2
    ranked = sorted((score_hook(l) for l in lines),
                    key=lambda r: -r["score"])
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print("%5.1f  %-13s weakest=%-11s %s"
                  % (r["score"], r["type"], r["weakest"], r["hook"]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
