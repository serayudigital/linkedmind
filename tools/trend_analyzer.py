#!/usr/bin/env python3
"""Rank collected LinkedIn topics against joining them.

Input TSV/CSV the user collected: topic, freshness (1-5),
momentum (1-5), crowding (1-5), pillar (name). Ranked by
freshness, momentum, low crowding, and pillar fit. The tool
names the one worth joining - or says none, when proof or fit
is missing. No scraping, no predicted reach.

Usage:
    python3 tools/trend_analyzer.py topics.tsv --pillars "invoicing,contracts"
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

def num(row, key, default=3.0):
    try:
        return float(str(row.get(key, "")).strip() or default)
    except ValueError:
        return default

def rank(rows, pillars=()):
    pillar_set = {p.strip().lower() for p in pillars if p.strip()}
    out = []
    for row in rows:
        fresh = num(row, "freshness")
        momentum = num(row, "momentum")
        crowding = num(row, "crowding")
        pillar = str(row.get("pillar", "")).strip()
        fit = 5.0 if pillar.lower() in pillar_set else 2.0
        score = round(fresh * 6 + momentum * 6 + (6 - crowding) * 5
                      + fit * 5, 1)
        out.append({"topic": row.get("topic", ""), "pillar": pillar,
                    "freshness": fresh, "momentum": momentum,
                    "crowding": crowding, "pillar_fit": fit,
                    "score": score})
    return sorted(out, key=lambda r: -r["score"])

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--pillars", default="")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    delim = "\t" if "\t" in text.splitlines()[0] else ","
    rows = list(csv.DictReader(text.splitlines(), delimiter=delim))
    ranked = rank(rows, args.pillars.split(","))
    if args.json:
        print(json.dumps(ranked, indent=2))
    else:
        for r in ranked:
            print("%5.1f  %-40s pillar=%s crowding=%s"
                  % (r["score"], r["topic"][:40], r["pillar"],
                     r["crowding"]))
        if ranked:
            top = ranked[0]
            if top["pillar_fit"] < 5:
                print("verdict: top topic is off-pillar; comment, do not post, until proof exists")
            else:
                print("verdict: worth joining: %s - with your proof, not the generic take" % top["topic"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
