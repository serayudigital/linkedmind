---
name: li-profile
description: Audit and rewrite a LinkedIn profile: headline as searchable promise, About that opens with the reader's problem, Featured that proves it, Experience with outcomes. Use when the user wants a better profile, is job hunting, or posts well but converts nobody.
---

# li-profile

Posts rent attention; the profile converts it. A stranger who taps your name decides in seconds whether to connect, follow, message, or leave. This skill scores that page against a weighted rubric and rewrites it in ranked order.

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

- The current headline, About, Featured, and Experience text, pasted
- Who must act after viewing: buyer, hiring manager, peer, recruit
- Proof the user can defend: results, scope, artifacts
- The one next step a visitor should take

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Score the profile against shared/knowledge/profile_rubric.json. Name the weakest item first.
2. Rewrite the headline: role words a searcher types, who you help, proof. Three options, scored with tools/hookscore.py, inside the character limit.
3. Rewrite the About opening: reader's problem, outcome, evidence, next step - first person, plain words.
4. Choose Featured to prove the headline: one artifact a stranger can open. Cut duty lists from Experience; keep scope and outcomes.
5. Lint the pieces with tools/caption_linter.py --type profile and score with tools/content_scorer.py --type profile.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Rubric score with weakest item named
- Headline options and the winner
- About rewrite and Featured choice
- Ranked repair list for what remains

## Example

Headline moves from 'Senior Accountant at Firm' to 'Accountant for 10-50 person firms | I fix the invoice terms that delay your cash'. Searchable, specific, provable.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Keyword stuffing the headline until no human reads it
- About written in third person like a press release
- Featured that contradicts the headline's promise
- Outcomes in Experience the user cannot defend in an interview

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
