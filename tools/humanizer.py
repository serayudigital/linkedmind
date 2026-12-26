#!/usr/bin/env python3
"""Mechanical first pass against LinkedIn corporate fog.

Replaces fog words with plain ones, drops stock openers, and
breaks uniform sentence rhythm where it safely can. It does
not invent specifics: the moment, the number, and the cost
must come from the author. Review every change.

Usage:
    python3 tools/humanizer.py draft.txt
    python3 tools/humanizer.py draft.txt --json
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
DEFAULT_LEXICON = os.path.join(REPO, "shared", "knowledge", "slop.json")
OPENERS = ("i am excited to share that ", "excited to share that ",
           "thrilled to announce that ", "i am pleased to announce that ",
           "in today's fast-paced world, ",
           "in the ever-evolving landscape, ")

def load_lexicon(path=DEFAULT_LEXICON):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def humanize(text, lexicon):
    changes = []
    out = text.strip()
    low = out.lower()
    for opener in OPENERS:
        if low.startswith(opener):
            out = out[len(opener):]
            out = out[:1].upper() + out[1:]
            changes.append("dropped stock opener: %s" % opener.strip())
            break
    for phrase in lexicon.get("stock_phrases", []):
        if phrase in out.lower() and phrase not in OPENERS:
            changes.append("flagged stock phrase (rewrite by hand): %s" % phrase)
    for word, plain in lexicon.get("replacements", {}).items():
        pattern = re.compile(r"\b" + re.escape(word) + r"\b", re.I)
        if pattern.search(out) and "instead" not in plain:
            out = pattern.sub(plain, out)
            changes.append("%s -> %s" % (word, plain))
        elif pattern.search(out):
            changes.append("flagged fog word: %s (%s)" % (word, plain))
    out = re.sub(r"[ \t]+", " ", out)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return {"text": out, "changes": changes}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=DEFAULT_LEXICON)
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    r = humanize(text, load_lexicon(args.lexicon))
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        print(r["text"])
        if r["changes"]:
            print("\n--- changes ---", file=sys.stderr)
            for c in r["changes"]:
                print("- " + c, file=sys.stderr)
    return 0

if __name__ == "__main__":
    sys.exit(main())
