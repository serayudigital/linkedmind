---
name: li-post
description: Write a LinkedIn feed post that earns the 'see more' tap: two opening lines with a promise, one idea, proof the user owns, and one ask a peer can answer. Use when the user wants a post, asks what to post today, or has a lesson that needs shaping before publishing.
---

# li-post

A LinkedIn post is read by people who may hire, buy from, or work beside the author. That changes the writing: the first two lines must survive the feed preview, the middle must carry proof, and the ending must invite experience rather than applause. This skill writes posts built for that room.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The topic and the one idea the post must land
- The job: authority, conversation, proof, hiring, or sales - pick one
- Any real detail only the user has: a dated number, a moment, a scar
- The one ask, or the deliberate decision to have none

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Write three openings before the post: a cost, a confession, and a scene. Score them with tools/hookscore.py and keep the winner. No greeting, no announcement.
2. Draft in short lines with white space a phone can breathe in. Put the proof in the middle, sized exactly to what the user can defend.
3. Run tools/caption_linter.py: opening length, wall-of-text paragraphs, hashtag count, bait phrases. Fix what it flags.
4. End with the one ask the job requires: a question a peer can answer from experience, a save-worthy summary, or a clean stop.
5. Score with tools/content_scorer.py --type post. Fix the weakest component, then re-run. If the idea needs slides or sections, hand it to li-carousel or li-article instead of cramming.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Three scored openings and the winner
- The post, ready to paste, with character count
- The one ask, named, or the decision to have none
- What the first two lines alone promise - and where the post pays it

## Example

Opening: 'I charged for the formatting, not the work. Four hours a week of it.' Then the clause that caused it, the template that ended it, and the close: 'What line on your invoice would embarrass you if a client read it closely?'

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Opening with 'I am excited to share' or a greeting
- Three ideas and two asks, so the reader answers neither
- A hashtag wall where plain topic words belong
- A result the user cannot document if asked in the comments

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
