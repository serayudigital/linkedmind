---
name: li-advocacy
description: Build an employee advocacy approach: what team members post in their own voice, what the Page amplifies, and the guardrails that keep it honest. Use when a company wants staff visible on LinkedIn without turning them into a distribution channel.
---

# li-advocacy

Advocacy works when employees sound like themselves and fails the moment every account posts the same paragraph. This skill designs the programme around real voices: topics people can own, drafts they can edit, and rules that protect them and the company.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- Who might post, and what each person can credibly talk about
- What the company may and may not claim, from prohibited-claims.md
- How much time people actually have
- What the Page will amplify, and how credit is given

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Map people to pillars by real work, not by seniority. Nobody posts outside their proof.
2. Write starter briefs, not finished posts: the moment, the lesson, the question. Each person writes their own opening.
3. Set guardrails: disclosure of employment, client permission, no identical copy, no engagement pods, opt-out without penalty.
4. Plan the Page's role: reshare with added context, comment as the company, feature people over product.
5. Score sample drafts with tools/content_scorer.py --type post and check they do not sound like one author.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- People-to-pillar map with proof per person
- Starter briefs each person can make their own
- Guardrails, written plainly
- The Page amplification rhythm

## Example

The support lead posts the ticket pattern nobody prices; the Page reshares with the fix the team shipped. Two voices, one story, no copy-paste.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Identical posts from five accounts on one morning
- Advocacy as a quota with a leaderboard
- Employees claiming results only the company can defend
- No opt-out, so the programme reads as pressure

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
tools/content_scorer.py                    the seven-dimension score
tools/detector.py                          the fingerprint report
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
