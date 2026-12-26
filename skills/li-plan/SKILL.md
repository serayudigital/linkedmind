---
name: li-plan
description: Build a LinkedIn content plan sized to real hours: pillars, formats, posting cadence, comment windows, and profile upkeep, with a review rhythm. Use when the user asks what to post, wants a calendar, or keeps posting in bursts and disappearing.
---

# li-plan

Most LinkedIn plans die of ambition: daily posts promised by someone with four spare hours a month. This skill sizes the plan to the calendar the user actually has, counts commenting as content, and leaves room for the profile work that converts readers.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- Real hours per week for LinkedIn, honestly
- Pillars and the proof behind each
- Goal for the quarter: authority, pipeline, hiring, or community
- Formats the user can sustain: writing, carousels, video, comments only

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Audit the last month first: what shipped, what the user's own numbers said. Use tools/analytics.py on pasted metrics if available.
2. Set cadence from hours, not hope: posts per week, comment windows per day, one profile or Page task per month.
3. Map pillars to formats: lessons to posts, checklists to carousels, arguments to articles, presence to comments.
4. Draft the next two weeks as briefs (shared/templates/content-brief.md), not finished posts.
5. Set the review: which numbers, how often, and what decision each number can change.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The cadence, with hours attached
- Two weeks of briefs, ready to write from
- Comment and profile tasks, scheduled like posts
- The review rhythm and its decision rules

## Example

Three hours a week becomes two posts, three comment windows, one carousel a month, and a monthly profile pass - a plan that survives a busy week.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A daily-posting plan for a four-hour month
- Pillars with no proof behind them
- Planning posts and forgetting comments and profile
- Reviewing impressions and changing nothing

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
