---
name: li-event
description: Plan a LinkedIn Event or Live session: title, invite post, run of show, and the follow-up post that outlives the room. Use when the user hosts a webinar, panel, AMA, or live teardown, or speaks at one.
---

# li-event

An event is three pieces of content wearing one date: the invite that fills the room, the session itself, and the follow-up that reaches everyone who missed it. Most hosts only write the middle one. This skill writes all three.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- Topic, format, date, and who it is for
- Guests or co-hosts, and what each brings
- The one thing attendees leave with
- Registration or attendance mechanics, as the user has them

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Title it for the attendee's outcome, not the host's topic. Score title options with tools/hookscore.py.
2. Write the invite post: opening promise, who should come, what they leave with, one ask. Lint with tools/caption_linter.py.
3. Build the run of show in beats with tools/beats.py: opening, segments, questions, close, each with a time box.
4. Draft the follow-up post before the event: the lessons shell, ready to fill within a day while it is fresh.
5. Score invite and follow-up with tools/content_scorer.py --type post.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Title options, scored, and the winner
- The invite post, ready to paste
- Run of show with time boxes
- The follow-up post shell, ready to fill

## Example

'Invoice Autopsy Live': three real clauses, what each cost, replacement wording attendees keep. Invite post opens with the most expensive clause, not the agenda.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- An invite that is only date, time, and 'join us'
- No follow-up post, so the room's value dies with the session
- Guests with no defined contribution
- Promising attendance numbers or leads the event cannot guarantee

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
tools/beats.py                             carousel and article pacing
tools/caption_linter.py                    the LinkedIn checks: opening, hashtags, bait
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
