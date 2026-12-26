---
name: li-repurpose
description: Rebuild one piece natively for LinkedIn: a talk, article, video, or post from another platform turned into a post, carousel, or article that belongs in this feed. Use when the user says 'turn this into a LinkedIn post' or wants more from work already done.
---

# li-repurpose

Repurposing fails when it is copying with the logo changed. LinkedIn readers judge by proof and professional stakes, so the rebuild starts from the source's evidence and re-earns the opening, the structure, and the ask for this room.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The source piece, pasted or summarised faithfully
- The target format: post, carousel, article, or comment series
- What proof survives the move, and what was platform-specific
- The one ask for this audience

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Extract the source's one idea and its evidence. Discard the source's opening, jokes, and format habits.
2. Choose the LinkedIn shape by depth: lesson to post, checklist to carousel, argument to article. Route the writing to that skill's workflow.
3. Rewrite the opening for the 'see more' cut and score options with tools/hookscore.py.
4. Check every number still has its date and owner after the move. Lint with tools/caption_linter.py.
5. Score with tools/content_scorer.py. If the rebuild reads like the source with new line breaks, start again.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The rebuilt piece in its LinkedIn shape
- What was kept, what was dropped, and why
- The opening options, scored
- Any claim that lost its evidence in transit, flagged

## Example

A conference talk becomes a carousel: cover promises the checklist, slides carry the talk's worked example, caption tells the story the slides cannot.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Copy-paste with hashtags swapped
- Keeping another platform's bait ending
- Numbers that arrive without their date or owner
- Repurposing a piece whose proof was the format itself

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
tools/hookscore.py                         first lines, ranked
tools/caption_linter.py                    the LinkedIn checks: opening, hashtags, bait
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
