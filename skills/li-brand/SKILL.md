---
name: li-brand
description: Sharpen personal brand and positioning: the position, the pillars, the voice rules, and the claims allowed, written back into brand memory. Use when the user's content sounds like three people, or they ask what they should be known for.
---

# li-brand

Personal branding on LinkedIn is not a logo; it is being recognisable for one useful thing, with proof. This skill does the deciding work - position, pillars, voice, allowed claims - and writes it into the files every other skill reads.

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
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- Career facts: roles, scope, results the user can defend
- Who they want to be known by, and for what
- Posts that felt like them, and posts that did not
- What they refuse to claim or copy

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Find the intersection: proof the user has, problem the reader pays for, angle peers leave open.
2. Write the position in one sentence and test it against the last five posts: would a reader connect them?
3. Set three pillars with proof behind each; cut the pillar that is only opinion.
4. Write voice rules from real sentences the user has published, not adjectives about themselves.
5. Update brand memory files and list what changed, so every skill inherits the decision.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The position, in one sentence
- Pillars with proof, and what was cut
- Voice rules with examples
- Brand memory files updated, listed

## Example

'The accountant who fixes invoice terms for small firms' beats 'passionate finance leader' - one is a position with a reader attached, the other is fog.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Branding as adjectives with no proof underneath
- Five pillars, none with evidence
- Copying a louder peer's position
- Deciding in chat and never writing it into brand memory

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
tools/detector.py                          the fingerprint report
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
