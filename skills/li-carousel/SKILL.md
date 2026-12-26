---
name: li-carousel
description: Build a LinkedIn document carousel: a cover slide that promises, one idea per slide, a reason to swipe on every slide, and a last slide that pays the cover. Use when the user has a checklist, framework, teardown, or step-by-step that readers should save.
---

# li-carousel

The carousel is LinkedIn's save format: a PDF read one thumb-swipe at a time. It fails in two places - a cover that only names the topic, and slides that repeat each other until the reader leaves. This skill builds the slide logic before any design happens.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The checklist, framework, or teardown, in raw form
- Who should save this, and at what moment in their work
- Proof or a worked example for at least one slide
- The caption's one ask

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Write the cover promise first: the outcome plus the reason to swipe. Score cover lines with tools/hookscore.py.
2. Lay out slides one idea each, in beats: problem, steps or mistakes, worked example, summary. Run tools/beats.py on the slide text to check pacing and per-slide length.
3. Write the caption as a post in its own right: opening promise, who it is for, one ask. Lint it with tools/caption_linter.py.
4. Check every slide at phone size in your head: type large, one idea, the swipe reason visible at the bottom of the slide.
5. Score the caption and slide text with tools/content_scorer.py --type carousel. Fix the weakest component before design.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Cover promise and slide-by-slide text, ready to design
- The caption post that introduces the document
- Alt-text summary of the document's content
- The save reason, stated in one sentence

## Example

Cover: 'The 6-point check I run before signing a client contract.' Slides: one check each with the failure it prevents, slide 7 the worked example, slide 8 the summary worth saving. Caption opens with the contract that taught the lesson.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A cover that is only a title, with no promise
- Slides that are paragraphs wearing a slide costume
- A summary slide that adds new claims instead of collecting the old ones
- Design first, slide logic second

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
tools/beats.py                             carousel and article pacing
tools/caption_linter.py                    the LinkedIn checks: opening, hashtags, bait
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
