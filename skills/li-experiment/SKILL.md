---
name: li-experiment
description: Design one-variable LinkedIn experiments judged on the user's own baseline: hypothesis, change, measure, duration, and the decision rule written before results arrive. Use when the user wants to test formats, openings, cadence, or asks.
---

# li-experiment

Experiments fail on LinkedIn when everything changes at once and the winner is declared by vibes. This skill changes one variable, measures against the account's own baseline, and writes the decision rule before the first post ships.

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

- The question: format, opening shape, cadence, ask, or topic
- Baseline numbers from recent comparable posts
- How many posts the user can honestly run
- The metric that decides: comments, saves, profile views, DMs

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. State the hypothesis in one sentence with a direction: 'Carousel checklists earn more profile views per thousand impressions than text lessons.'
2. Fix everything except the variable: pillar, cadence, ask, posting window.
3. Set duration by posts, not days, and the minimum sample before judging.
4. Write the decision rule now: adopt, drop, or retest - with thresholds from the baseline, not from hope.
5. Log results in shared/state/ and read them with tools/analytics.py when the run ends.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Hypothesis and the one variable
- Baseline and decision rule, written first
- Run plan: posts, duration, logging
- What result would change the plan

## Example

Six posts, alternating text lesson and carousel checklist on the same pillar. Adopt carousels weekly only if profile views per thousand impressions beat the text baseline across the run.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Changing format, topic, and cadence in one test
- Declaring a winner after two posts
- Judging by impressions when the goal was conversation
- No decision rule, so any result can be spun as success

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
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
