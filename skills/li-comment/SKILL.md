---
name: li-comment
description: Write LinkedIn comments that build reputation: evidence, a counterexample, or a better question in someone else's thread, plus replies to comments on your own posts. Use when the user wants to comment well, grow through other rooms, or answer a tricky comment.
---

# li-comment

Comments are where LinkedIn reputations compound, because a good comment is read by the post author's audience - often larger than your own. This skill writes comments that add something the thread did not have, and replies that keep your own threads worth reading.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The post being commented on, pasted or summarised faithfully
- What the user knows that the thread does not: experience, evidence, a fair objection
- The goal: reputation, relationship, correction, or conversation
- For replies: the comment received, and what must not be conceded

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Read the thread first: what has already been said, so the comment adds instead of repeats.
2. Pick the move: add evidence, offer a counterexample, ask the better question, or summarise fairly and extend.
3. Draft short. First sentence carries the addition; no throat-clearing, no 'great post' opener.
4. Check the traps: no pitch, no link drop, no dunk, no borrowed claim. Lint with tools/caption_linter.py --type comment.
5. Score with tools/content_scorer.py --type comment when the stakes justify it. For replies, end by inviting the next experience, not by winning.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Two or three comment options, different moves
- The recommended one, and why
- For replies: the answer plus the follow-up question
- What this comment must not do, named

## Example

Under a post praising daily posting: 'Daily worked for us until quality slipped in week three. Two posts with proof beat seven without - at least for pipeline. What did your comments look like by then?'

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- 'Great post!' and nothing after it
- Pitching or link-dropping in someone else's room
- Repeating the post back as agreement
- Winning an argument and losing the room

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
