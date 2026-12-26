#!/usr/bin/env python3
"""Lint a LinkedIn draft against the surface it will live on.

Checks the opening that survives the feed preview, wall-of-text
paragraphs, hashtag and mention load, engagement bait, links,
and per-type length limits (post, carousel caption, article,
comment, message, profile, company). A flag is a prompt to fix,
not a prediction of reach.

Usage:
    python3 tools/caption_linter.py post.txt
    python3 tools/caption_linter.py note.txt --type message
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

LIMITS = {"post": 3000, "carousel": 3000, "article": 100000,
          "comment": 1250, "message": 300, "profile": 2600,
          "company": 2000}
BAIT = ("agree?", "thoughts?", "like and share", "tag someone",
        "follow me for more", "comment yes", "repost if",
        "let that sink in", "double tap")
OPENERS = ("i am excited", "excited to share", "thrilled to",
           "humbled and honored", "good morning", "hi everyone",
           "hello everyone", "just sharing", "announcement:")
PITCH = ("book a call", "calendar link", "calendly", "buy now",
         "limited spots", "act fast", "dm me to buy")

def lint(text, kind="post"):
    issues = []
    stripped = text.strip()
    lines = [l for l in stripped.splitlines() if l.strip()]
    first = lines[0] if lines else ""
    opening = " ".join(lines[:2])
    low = stripped.lower()
    limit = LIMITS.get(kind, 3000)
    if len(stripped) > limit:
        issues.append(("FAIL", "over the %s working limit: %d of %d characters"
                       % (kind, len(stripped), limit)))
    if kind in ("post", "carousel", "company"):
        if len(opening) > 210:
            issues.append(("WARN", "opening runs %d characters before 'see more'; tighten the first two lines" % len(opening)))
        if low.startswith(OPENERS):
            issues.append(("WARN", "announcement opener; start where the value starts"))
    if kind == "message":
        if any(p in low for p in PITCH):
            issues.append(("FAIL", "pitch in the first message; the ask is only the connection"))
        if "http" in low:
            issues.append(("WARN", "link in a connection note reads as spam"))
    if kind == "comment" and low.startswith(("great post", "great share", "thanks for sharing")):
        issues.append(("WARN", "nod opener; lead with the addition, not applause"))
    for para in re.split(r"\n\s*\n", stripped):
        words = len(para.split())
        if words > 90 and kind in ("post", "carousel", "company"):
            issues.append(("WARN", "wall of text: a %d-word paragraph; break it for phone readers" % words))
            break
    tags = re.findall(r"#\w+", stripped)
    if len(tags) > 5:
        issues.append(("WARN", "%d hashtags; a few followed tags beat a wall" % len(tags)))
    mentions = re.findall(r"@\w+", stripped)
    if len(mentions) > 5:
        issues.append(("WARN", "%d mentions; tag people in the story, not for reach" % len(mentions)))
    for b in BAIT:
        if b in low:
            issues.append(("WARN", "engagement bait phrase: '%s'" % b))
    if "{{" in stripped:
        issues.append(("FAIL", "unfilled placeholder in a publishable draft"))
    caps = re.findall(r"\b[A-Z]{4,}\b", stripped)
    if len(caps) > 3:
        issues.append(("WARN", "shouting: %d all-caps words" % len(caps)))
    emoji = len(re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", stripped))
    if emoji > 6:
        issues.append(("WARN", "%d emoji; check voice.md before shipping" % emoji))
    verdict = "FAIL" if any(s == "FAIL" for s, _ in issues) else \
        "FIX" if issues else "READY"
    return {"type": kind, "characters": len(stripped),
            "limit": limit, "first_line": first,
            "hashtags": len(tags), "mentions": len(mentions),
            "issues": [{"severity": s, "message": m} for s, m in issues],
            "verdict": verdict}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--type", default="post",
                    choices=sorted(LIMITS))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    r = lint(text, args.type)
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        print("%s  %d/%d characters  %d hashtags  %d mentions"
              % (r["verdict"], r["characters"], r["limit"],
                 r["hashtags"], r["mentions"]))
        for i in r["issues"]:
            print("  %s: %s" % (i["severity"], i["message"]))
    return 1 if r["verdict"] == "FAIL" else 0

if __name__ == "__main__":
    sys.exit(main())
