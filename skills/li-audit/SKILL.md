---
name: li-audit
description: Audit LinkedIn presence and performance together: profile, recent posts, comments, and numbers, ending in ranked repairs. Use when the user asks why nothing is working, or wants a honest review before a push.
---

# li-audit

An audit that lists forty observations changes nothing. This skill reads the profile, the recent content, and the user's own numbers as one system, then ranks repairs by leverage: the fix that makes every future post work harder goes first.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- Profile text: headline, About, Featured
- Recent posts and comments, pasted, with dates
- Numbers the user has: impressions, comments, profile views, search appearances
- The goal the audit is judged against

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Score the profile against shared/knowledge/profile_rubric.json.
2. Run tools/analytics.py on pasted post metrics: format worth per thousand impressions, the lever not being pulled, sample-size honesty.
3. Read comments given and received: reputation evidence or filler?
4. Rank repairs: profile conversion first, then opening quality, then cadence, then format mix. Each repair names its evidence.
5. End with the single next action and what to re-measure, and when.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Profile rubric score, weakest item first
- Format and lever findings from the numbers
- Ranked repairs with evidence
- The single next action and re-measure date

## Example

Posts earn comments, profile views stay flat, headline says only a job title. Repair one is the headline, not more posting - the system was leaking at conversion.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Auditing posts and ignoring the profile they send readers to
- Benchmarks invented for the niche
- Forty findings, no ranking
- Recommending more volume for a conversion problem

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
tools/analytics.py                         your own post metrics into the next post
tools/swipe.py                             the ranked research file
tools/detector.py                          the fingerprint report
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
