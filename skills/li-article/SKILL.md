---
name: li-article
description: Write a LinkedIn article or newsletter issue: a headline a searcher would type, section headings that state conclusions, evidence the user owns, and the feed post that introduces it. Use when an idea needs depth, search life, or a subscriber audience.
---

# li-article

Articles and newsletters are LinkedIn's slow surface: searchable, subscribable, and judged by whether the reader finishes. Most fail because they are posts stretched long. This skill builds the argument first, then the piece, then the post that carries readers to it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The argument in one sentence, and who it changes a decision for
- Evidence: your numbers, cases, or artifacts, with dates
- Whether this is a standalone article or a newsletter issue, and the series promise if any
- The one next step for a reader who finishes

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Write three headlines: the search phrase, the contradiction, and the lesson. Score with tools/hookscore.py; the winner must be typeable by a stranger.
2. Outline sections whose headings state conclusions, so a skimmer still leaves with the argument. Check pacing with tools/beats.py.
3. Draft plainly: short paragraphs, proof early, one worked example. Run tools/detector.py and tools/humanizer.py on the draft.
4. Write the introducing feed post separately - opening promise, who should read, one ask. Lint with tools/caption_linter.py.
5. Score with tools/content_scorer.py --type article. Fix the weakest component; a headline the article does not pay caps the score.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Headline options, scored, and the winner
- The article or issue, section by section
- The introducing feed post, ready to paste
- The subscriber promise this issue keeps, in one line

## Example

Headline: 'Why your invoice terms cost you more than your price.' Sections state conclusions, one client story carries the evidence, and the introducing post opens with the clause that started it.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A post stretched to article length with no new evidence
- Headings that label topics instead of stating conclusions
- Publishing the article with no introducing post
- A newsletter with no promise, so subscribers cannot say why they stay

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
tools/hookscore.py                         first lines, ranked
tools/beats.py                             carousel and article pacing
tools/detector.py                          the fingerprint report
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
