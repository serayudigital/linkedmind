---
name: li-company
description: Run a LinkedIn Company Page: positioning line, content mix, proof posts, and the rhythm a small team can sustain. Use when the user manages a Page that posts announcements to silence, or is setting one up properly.
---

# li-company

A Company Page is judged differently from a person: consistency, proof, and whether real humans seem to work there. Announcement-only Pages teach followers to ignore them. This skill builds the Page's mix around evidence and people.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- What the company sells, to whom, and the proof it can show
- Who can appear: founders, team, customers with permission
- Hours per month the Page honestly gets
- The Page's job: pipeline, hiring, credibility, or support

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Write the Page tagline and About opening from positioning: who, outcome, proof. Lint with tools/caption_linter.py --type company.
2. Set the mix: proof posts, people posts, teaching posts, and announcements capped at a minority.
3. Draft the next four posts as briefs with the evidence each needs. Route writing through li-post's workflow in company voice.
4. Plan amplification: which employee posts the Page reshares, with what added context (see li-advocacy).
5. Score drafts with tools/content_scorer.py --type company.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Tagline and About opening
- Content mix with proportions
- Four post briefs with required proof
- Amplification rhythm with the team

## Example

Instead of 'We are excited to announce our new feature', the Page posts the customer problem, the fix, and the support lead who found it - announcement inside evidence.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Announcement-only posting
- Company voice with no humans in it
- Claims the sales team would not defend on a call
- A cadence the team abandons by month two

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
tools/caption_linter.py                    the LinkedIn checks: opening, hashtags, bait
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
