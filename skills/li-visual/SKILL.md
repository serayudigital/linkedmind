---
name: li-visual
description: Direct LinkedIn visuals: photo, screenshot, chart, and native video that prove the post instead of decorating it, with alt text and captions. Use when the user asks what image or video a post needs, or has a screenshot that needs framing.
---

# li-visual

On LinkedIn a visual is evidence or it is wallpaper. A screenshot of the real dashboard, a chart with honest axes, a face talking through one lesson - these carry proof a paragraph cannot. This skill decides what to show, what to blur, and what the caption must still say for readers who never look.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The post or claim the visual must prove
- What the user actually has: screenshot, data, photo, footage
- What must never be visible: client names, numbers, faces
- Whether the account posts video already, and in what style

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Name the visual's job: prove, show the process, or put a face to the name. If none, recommend text only.
2. Frame it: crop to the evidence, blur identifiers, keep axes and dates honest on charts. Check against visual-guidelines.md.
3. Write the caption so the post survives without the image: opening promise, the point, one ask. Lint with tools/caption_linter.py.
4. Write alt text that describes content, not decoration, and a caption/subtitle plan for video.
5. Score the package with tools/content_scorer.py --type post. A visual that overclaims caps credibility.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The visual brief: what to show, crop, blur, and label
- The caption post, ready to paste
- Alt text, and subtitle plan for video
- What a reader who never opens the image still learns

## Example

Post about invoice terms ships with the real clause screenshot, client name blurred, the costly line highlighted, and a caption that teaches the lesson even if the image never loads.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Stock photos of handshakes proving nothing
- Charts with cropped axes or undated numbers
- Client screenshots with names left visible
- Video with no captions, muted in every feed it enters

## What this skill does not do

- It does not post, send, schedule or automate anything. It
  produces drafts and scores; the user publishes and sends.
- It does not scrape LinkedIn or read a private account.
  Research works from what the user collects by hand.
- It does not predict impressions, comments, leads or job
  offers, and it does not promise a result. Scores estimate
  quality against written criteria.

## Files

```
tools/content_scorer.py                    the seven-dimension score
tools/caption_linter.py                    the LinkedIn checks: opening, hashtags, bait
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
