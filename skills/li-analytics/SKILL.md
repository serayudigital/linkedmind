---
name: li-analytics
description: Read the user's own LinkedIn numbers back as a decision: format worth per thousand impressions, comment quality, profile-view bridge, and whether hook scores paid off for this account. Use when the user pastes metrics and asks what they mean.
---

# li-analytics

There is no published benchmark for a good comment rate in your niche, so this skill compares your rows to each other and says when the sample is too small. Numbers in, one recommendation out - that is the whole job.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- Post metrics table: date, format, impressions, reactions, comments, reposts, profile views, and hook score if recorded
- The decision the numbers must inform
- The period covered, and anything unusual in it

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Run tools/analytics.py on the table. Check the sample-size warning before believing any ranking.
2. Read format worth per thousand impressions and comment substance together; reactions alone decide nothing.
3. Check the bridge: which posts turned impressions into profile views, and what their openings promised.
4. If hook scores were recorded, test whether higher scores actually earned more comments for this account.
5. Return one recommendation, the evidence under it, and what to record next month.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The findings, ranked by evidence strength
- One recommendation
- What the sample cannot prove
- What to record next, so the next read is sharper

## Example

Carousels earn fewer impressions and three times the profile views per thousand. Recommendation: one carousel a week, judged on profile views, not reach.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Optimising for reactions because they are the biggest number
- Conclusions from four posts
- Comparing your numbers to a stranger's screenshot
- A dashboard with no decision attached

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
tools/trend_analyzer.py                    collected topics, ranked
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
