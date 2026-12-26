#!/usr/bin/env python3
"""Seven-dimension score for a LinkedIn draft.

Dimensions: Hook, Content, Depth, Engagement, Credibility,
Brand, Conversion - weighted from
intelligence/scoring/dimensions.json. Every score names its
weakest component and a concrete fix. FAIL overrides (unfilled
placeholder, prohibited claim, bait, pitch-first message) exit
non-zero, so the scorer works as a gate.

Scores estimate quality against written criteria. They do not
predict impressions, comments, or leads.

Usage:
    python3 tools/content_scorer.py draft.txt --type post
    python3 tools/content_scorer.py draft.txt --type carousel --keywords "invoice terms"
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
DEFAULT_SPEC = os.path.join(REPO, "intelligence", "scoring",
                            "dimensions.json")
TYPES = ("post", "carousel", "article", "comment", "message",
         "profile", "company")
BAIT = ("agree?", "thoughts?", "like and share", "tag someone",
        "follow me for more", "comment yes", "repost if")
FOG = ("synergy", "leverage", "holistic", "robust", "seamless",
       "thought leader", "guru", "passionate", "results-driven",
       "excited to share", "game changer")
PITCH = ("book a call", "calendly", "buy now", "limited spots")
PROOF_WORDS = ("client", "customer", "team", "budget", "invoice",
               "contract", "salary", "deadline", "checklist",
               "template", "example", "result", "cost")
FIXES = {
 "promise": "Name the reader, tension, or cost in the first two lines.",
 "specificity": "Add one dated number or concrete noun only you could write.",
 "curiosity": "Open a gap the piece closes, without hiding the topic.",
 "brevity": "Cut the opening to two short lines that survive the preview.",
 "honesty": "Deliver the opening promise earlier, or shrink the promise.",
 "value": "Add the thing a reader cannot get from the next post: a step, a number, a scar.",
 "clarity": "One idea, plain words, white space. Cut the second idea to its own post.",
 "originality": "Add your position or experience; stock advice scores zero here.",
 "density": "Cut every line that repeats the previous one.",
 "completion": "Rebuild the beats: moment, tension, turn, lesson - or one idea per slide.",
 "save_worth": "Add a checklist, table, or worked example worth saving.",
 "dwell": "Give slow readers substance: evidence, not adjectives.",
 "payoff": "End by paying the opening and leaving one usable sentence.",
 "comment_quality": "Ask a question a peer can answer from experience.",
 "reply_room": "Leave room to disagree; a closed lecture earns applause, not comments.",
 "ask_clarity": "State one ask plainly, matched to the goal.",
 "no_bait": "Remove the bait phrase; earn the comment with the question.",
 "proof": "Add evidence you own: dated numbers, scope, an artifact.",
 "precision": "Size every claim exactly to its evidence.",
 "disclosure": "Label paid, affiliate, or employer interest in the post.",
 "consistency": "Align with the profile, pillars, and prohibited claims.",
 "voice": "Rewrite toward voice.md; cut the fog words first.",
 "pillar_fit": "Move the piece inside a pillar with proof, or do not post it.",
 "recognition": "Use the opening move and shape your readers recognise.",
 "next_step": "Name one next step a reader can actually take.",
 "fit": "Match the step to a cold reader: conversation before call.",
 "friction": "Make yes easy and no costless; drop pressure mechanics.",
}

def load_spec(path=DEFAULT_SPEC):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def clamp(v):
    return max(0, min(100, round(v)))

def score(text, kind="post", keywords=(), prohibited=(), spec=None):
    low = text.lower()
    lines = [l for l in text.strip().splitlines() if l.strip()]
    opening = " ".join(lines[:2])
    words = len(text.split())
    has_number = bool(re.search(r"\d", text))
    proof_hits = sum(1 for w in PROOF_WORDS if w in low)
    fog_hits = sum(1 for w in FOG if w in low)
    bait_hits = [b for b in BAIT if b in low]
    paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    wall = any(len(p.split()) > 90 for p in paras)
    question = "?" in text
    kw_hits = sum(1 for k in keywords if k.lower() in low)
    fails = []
    if "{{" in text:
        fails.append("unfilled placeholder in a publishable draft")
    for claim in prohibited:
        if claim and claim.lower() in low:
            fails.append("prohibited claim: %s" % claim)
    if bait_hits:
        fails.append("engagement bait: %s" % ", ".join(bait_hits))
    if kind == "message" and any(p in low for p in PITCH):
        fails.append("pitch in the first message")
    if re.search(r"\b(guaranteed|guarantee)\b.*\b(leads|revenue|job|results?)\b", low):
        fails.append("promised result")
    comp = {
     "hook": {
       "promise": clamp(45 + (25 if len(opening) <= 210 else 0)
                        + (20 if proof_hits else 0)
                        - (45 if low.startswith(("excited", "i am excited", "good morning", "hi everyone")) else 0)),
       "specificity": clamp(25 + (45 if has_number else 0) + min(30, proof_hits * 10)),
       "curiosity": clamp(45 + (30 if question else 0)
                          + (20 if any(c in opening.lower() for c in ("but", "instead", "stopped", "cost", "mistake")) else 0)),
       "brevity": clamp(95 if len(opening) <= 140 else 70 if len(opening) <= 210 else 40),
       "honesty": clamp(80 - (40 if "guaranteed" in low else 0))},
     "content": {
       "value": clamp(40 + min(35, proof_hits * 8) + (15 if words >= 60 else 0)),
       "clarity": clamp(85 - (35 if wall else 0) - min(25, fog_hits * 8)),
       "originality": clamp(35 + (30 if re.search(r"\bi\b", low) else 0) + (25 if has_number else 0)),
       "density": clamp(85 - (25 if words > 450 and kind == "post" else 0) - min(20, fog_hits * 6))},
     "depth": {
       "completion": clamp(45 + (25 if len(paras) >= 3 else 0) + (20 if words >= 100 else 0)),
       "save_worth": clamp(30 + (40 if any(w in low for w in ("checklist", "step", "template", "framework", "example")) else 0) + (20 if has_number else 0)),
       "dwell": clamp(40 + min(40, proof_hits * 8) + (10 if words >= 150 else 0)),
       "payoff": clamp(50 + (30 if lines and len(lines[-1]) <= 160 else 0))},
     "engagement": {
       "comment_quality": clamp(35 + (45 if question else 0) + (10 if "you" in low else 0)),
       "reply_room": clamp(60 + (25 if question else 0) - (30 if bait_hits else 0)),
       "ask_clarity": clamp(45 + (35 if any(a in low for a in ("reply", "comment", "save", "dm", "message me", "register", "apply", "connect")) else 0)),
       "no_bait": clamp(95 - 45 * len(bait_hits))},
     "credibility": {
       "proof": clamp(25 + (40 if has_number else 0) + min(30, proof_hits * 8)),
       "precision": clamp(80 - (35 if any(w in low for w in ("everyone", "always", "never fails", "best in")) else 0)),
       "disclosure": clamp(70 + (30 if any(w in low for w in ("disclosure", "paid partnership", "affiliate", "my employer", "sponsored")) else 0)
                           - (40 if any(w in low for w in ("affiliate link", "use my code")) and "disclosure" not in low else 0)),
       "consistency": clamp(65 + (20 if kw_hits else 0) - min(25, fog_hits * 6))},
     "brand": {
       "voice": clamp(85 - min(45, fog_hits * 12)),
       "pillar_fit": clamp(45 + (35 if kw_hits else 15)),
       "recognition": clamp(50 + (25 if re.search(r"\bi\b", low) else 0))},
     "conversion": {
       "next_step": clamp(35 + (45 if any(a in low for a in ("reply", "dm", "message", "register", "apply", "connect", "profile")) else 0)),
       "fit": clamp(70 - (35 if any(p in low for p in PITCH) else 0)),
       "friction": clamp(75 - (30 if any(w in low for w in ("limited spots", "act fast", "only today")) else 0))},
    }
    spec = spec or load_spec()
    dims = {}
    overall = 0.0
    weakest = None
    for key, cfg in spec["scores"].items():
        total = 0.0
        for cname, ccfg in cfg["components"].items():
            val = comp[key][cname]
            total += val * ccfg["weight"]
            if weakest is None or val < weakest[2]:
                weakest = (key, cname, val)
        dims[key] = {"label": cfg["label"], "score": round(total, 1),
                     "components": comp[key]}
        overall += total * cfg["weight"]
    overall = round(overall, 1)
    verdict = "FAIL" if fails else "STRONG" if overall >= 75 else \
        "SOLID" if overall >= 60 else "WEAK" if overall >= 45 else "REWRITE"
    return {"type": kind, "overall": overall, "verdict": verdict,
            "dimensions": dims,
            "weakest": {"dimension": weakest[0],
                        "component": weakest[1],
                        "score": weakest[2],
                        "fix": FIXES.get(weakest[1], "Fix this component first.")},
            "fail_overrides": fails,
            "characters": len(text.strip()), "words": words}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--type", default="post", choices=TYPES)
    ap.add_argument("--keywords", default="",
                    help="comma-separated pillar keywords")
    ap.add_argument("--prohibited", default="",
                    help="comma-separated prohibited claims")
    ap.add_argument("--spec", default=DEFAULT_SPEC)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = read_input(args.input)
    if not text.strip():
        print("No input.", file=sys.stderr)
        return 2
    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]
    prohibited = [k.strip() for k in args.prohibited.split(",") if k.strip()]
    r = score(text, args.type, keywords, prohibited, load_spec(args.spec))
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        print("%.1f  %s  (%s, %d characters)"
              % (r["overall"], r["verdict"], r["type"], r["characters"]))
        for key, d in r["dimensions"].items():
            print("  %-12s %5.1f" % (d["label"], d["score"]))
        w = r["weakest"]
        print("weakest: %s/%s (%d) - %s"
              % (w["dimension"].upper(), w["component"].upper(),
                 w["score"], w["fix"]))
        for f in r["fail_overrides"]:
            print("FAIL: " + f)
    return 1 if r["fail_overrides"] else 0

if __name__ == "__main__":
    sys.exit(main())
