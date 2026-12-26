---
name: li-connect
description: Write connection notes and opening messages that earn replies without spam: one specific reason, plain intent, costless no. Use when the user wants to connect with peers, prospects, or hiring managers, or follow up after an event or comment thread.
---

# li-connect

Outreach is where LinkedIn trust is spent fastest. A note that references something real and states its reason plainly gets read; a pitch in the first breath gets reported. This skill writes the short messages that start professional relationships.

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

- Who the person is and the specific reason for connecting
- The shared context: a post, event, mutual peer, or comment thread
- The honest intent: peer, learn, collaborate, sell later, job conversation
- What the user will not ask for in message one

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Anchor on the specific: their post, talk, role change, or the thread you both commented in. No anchor, no note - go comment first.
2. Draft inside the note limit: reason, reference, plain intent. Run tools/caption_linter.py --type message.
3. Remove every pitch, link, and calendar ask from message one. The ask is only the connection.
4. Plan message two for after acceptance: thanks, one useful thing, still no pitch unless they open the door.
5. Score with tools/content_scorer.py --type message. A pitch in the first breath is a FAIL, not a style choice.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The connection note, inside the limit
- The follow-up message for after acceptance
- The reason, stated in one sentence
- What happens if they say nothing: the polite stop

## Example

'Your post on invoice terms named a cost I see weekly in client contracts. I write about the same corner from the bookkeeping side - would value connecting.' No link, no ask beyond the connection.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- 'I help companies like yours...' as an opener
- Fake familiarity: 'loved your content' with no specifics
- A calendar link in message one
- A nudge sequence when silence was the answer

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
