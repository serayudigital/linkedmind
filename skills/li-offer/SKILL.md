---
name: li-offer
description: Write B2B offer and lead-generation content ethically: proof first, one low-friction next step, disclosure in the open, no promised pipeline. Use when the user wants posts that start sales conversations, a launch announcement, or an affiliate recommendation.
---

# li-offer

LinkedIn sells through trust accumulated in public. An offer post that spends that trust on hype gets one spike and a quieter room. This skill writes offers that lead with evidence, ask for a conversation-sized step, and label every interest.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The offer: who it is for, what it costs or ranges, what happens next
- Proof: results with dates, artifacts, or a worked example
- Disclosure: paid, affiliate, employer, or own product
- The smallest honest next step: reply, DM, teardown, call

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Lead with the problem and proof, not the product name. Opening options scored with tools/hookscore.py.
2. State who it is not for. Exclusion is credibility on this platform.
3. Put disclosure where readers see it, in the post, in plain words.
4. Ask for one conversation-sized step and make no costless. Lint with tools/caption_linter.py.
5. Score with tools/content_scorer.py --type post. A pitch with no proof caps conversion; a promised result is a FAIL.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The offer post, ready to paste
- Disclosure line, in place
- The next step and what happens after yes
- Claims checked against prohibited-claims.md, listed

## Example

'We rebuilt one clause for a 30-person firm; late payments fell over the next quarter. I do this as a fixed-fee review. Reply 'clause' and I will send the checklist first - no call required.' Proof, scope, easy yes, easy no.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Guaranteed leads, revenue, or rankings
- Scarcity theatre: 'only 2 spots' every week
- Disclosure buried under hashtags
- Asking cold readers to book a call as step one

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
tools/caption_linter.py                    the LinkedIn checks: opening, hashtags, bait
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
