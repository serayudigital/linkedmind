---
name: li-series
description: Design a named LinkedIn series: promise, recurring shape, cadence, and a retirement rule, across posts, carousels, or a newsletter. Use when the user wants a weekly format readers recognise and return for.
---

# li-series

A series turns posting into a habit readers can follow: the same promise, a recognisable shape, and a reason to come back. It also needs an exit - a series without a retirement rule becomes a chore the audience can smell.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The recurring promise in one sentence
- Proof the user can feed it for eight instalments
- Format and cadence the calendar can hold
- Where it lives: feed, newsletter, or both

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Name the series for the reader's benefit, not the author's cleverness. Test the name as a headline with tools/hookscore.py.
2. Fix the shape: opening move, evidence slot, closing ask. Every instalment recognisable, none identical.
3. Draft instalment one fully and outline the next three from real material.
4. Write the retirement rule now: the numbers or the boredom signal that ends or renews it.
5. Score instalment one with tools/content_scorer.py in its format type.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Series name, promise, and shape
- Instalment one, drafted; three more outlined
- Cadence and where it lives
- The retirement rule, written before it is needed

## Example

'Invoice Autopsy', every second Tuesday: one real clause, what it cost, the replacement wording. Retires when comments stop bringing their own clauses.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A series name only the author understands
- Eight instalments promised from two ideas
- Shape so rigid every instalment reads the same
- No retirement rule, so it fades instead of ending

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
tools/hookscore.py                         first lines, ranked
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
