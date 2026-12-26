---
name: li-human
description: Run the AI-fingerprint pass on LinkedIn drafts: corporate fog, stock phrases, uniform rhythm, and borrowed structure, rewritten in the user's voice. Use when a draft sounds like everyone else, or before publishing anything that matters.
---

# li-human

LinkedIn has a house style nobody chose: excited announcements, holistic leverage, lessons in identical threes. Readers feel it before they can name it. This skill finds the fingerprints and rewrites toward the person in voice.md.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- The draft, exactly as it would publish
- Voice notes and a best-content example to aim at
- What must survive the rewrite: facts, numbers, the ask

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Run tools/detector.py for the fingerprint report: stock phrases, slop words, rhythm uniformity, hedging.
2. Run tools/humanizer.py for the mechanical pass, then rewrite by hand where it flattened meaning.
3. Restore the specifics the fog replaced: the moment, the number, the nameable cost.
4. Read it aloud in your head as the user. If a sentence could sit in a competitor's post, it goes.
5. Re-score with tools/content_scorer.py in the draft's type; voice gains must not cost proof.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The fingerprint report, before and after
- The rewritten draft
- What was cut and what replaced it
- Any sentence still sounding borrowed, flagged

## Example

'Excited to share our holistic approach to leveraging synergies' becomes 'We changed one clause. Late payments dropped. Here is the clause.' Same news, a person attached.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Humanizing by adding typos or slang the user never uses
- Swapping fog words for other fog words
- Cutting the proof along with the padding
- A rewrite that changes claims while fixing style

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
tools/humanizer.py                         the AI-fingerprint pass
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
