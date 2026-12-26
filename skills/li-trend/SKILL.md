---
name: li-trend
description: Judge a LinkedIn trend or industry topic: type, decay, crowding, pillar fit, and the honest angle only this user can take. Use when everyone in the niche is posting about something and the user asks whether to join in.
---

# li-trend

Trend posts are where credibility goes to be spent: a generic take on a crowded topic teaches readers you repeat headlines. This skill judges the trend against the user's proof and pillars, and is willing to answer 'sit this out'.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The trend or topic, and where the user saw it
- What the user has actually done that touches it
- Collected examples: posts the user saved, with their angles
- The decision deadline - when the angle goes stale

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Classify it: news (decays in days), practice (decays in quarters), or noise. Rank collected examples with tools/trend_analyzer.py against freshness, momentum, crowding, and pillar fit.
2. Check proof: what has the user done, measured, or decided here? No proof means a comment, not a post.
3. Find the uncrowded angle: the reader the loud takes ignore, the cost nobody prices, the counterexample.
4. Draft only if the angle survives: opening options scored with tools/hookscore.py, lint, then tools/content_scorer.py --type post.
5. If the answer is sit out, say so and name what would change the answer.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The verdict: post, comment, or sit out - with reasons
- The angle, if posting, and its proof
- The draft, scored, if the verdict is post
- What would change the verdict

## Example

Everyone posts the new platform feature; the user posts what it broke in their client workflow, with dates. Same trend, owned angle.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A take assembled from other people's posts
- Joining a news trend three days late with no new evidence
- Borrowing a result to sound current
- Posting off-pillar because the topic is loud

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
tools/trend_analyzer.py                    collected topics, ranked
tools/hookscore.py                         first lines, ranked
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
