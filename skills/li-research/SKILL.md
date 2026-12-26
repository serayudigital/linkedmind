---
name: li-research
description: Research the niche from what the user collects by hand: competitor and peer posts ranked by substance, comment themes, and the gaps nobody serves. Use when the user asks what is working, who to learn from, or where the open lane is.
---

# li-research

LinkedMind does not scrape LinkedIn. Research works from posts, profiles, and comments the user collects themselves - which is slower and more honest, because every row is something a human actually read. This skill turns that collection into decisions.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- Collected posts: author, format, topic, impressions/reactions/comments if visible, and the opening line
- The question the research must answer
- Competitor notes from brand memory, updated if stale

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Rank the collection with tools/swipe.py: comments per thousand impressions and substance markers, not raw reactions.
2. Read the top comments, not just the top posts: what readers ask for is the gap list.
3. Map angles against pillars: where peers are crowded, where proof is thin, where your reader is ignored.
4. Turn findings into three briefs, each with the proof the user would need.
5. Name what the sample cannot prove: small collections, visible-metrics bias, survivorship.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The ranked collection, with outliers explained
- Comment themes and the gap list
- Three briefs with required proof
- The limits of the sample, stated plainly

## Example

Twelve collected posts show checklists earning saves and comments, while opinion posts earn reactions and silence. The gap: checklists for the reader everyone else writes opinions at.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Ranking by reactions and calling it research
- Copying a peer's angle because it performed
- Treating five posts as a market
- Research with no decision attached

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
tools/swipe.py                             the ranked research file
tools/analytics.py                         your own post metrics into the next post
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
