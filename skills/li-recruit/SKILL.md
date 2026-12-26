---
name: li-recruit
description: Plan hiring and employer-branding content: role posts that describe real work, team proof, and application paths that respect candidates. Use when the user is hiring, building an employer brand, or writing a job announcement post.
---

# li-recruit

Candidates read LinkedIn the way buyers do: looking for proof the place is real. A role post that lists perks and hides the work attracts applications and repels the right people. This skill writes hiring content around the actual job and the actual team.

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

- The role: real work, scope, team, location and terms as they are
- Proof of the workplace: projects, people, how decisions happen
- Who should not apply, honestly
- The application path and what happens after applying

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Write the role post from the work outward: the problem this hire owns, the team, the terms. Opening options with tools/hookscore.py.
2. Add team proof: a person, a project, a decision the candidate can verify. Permission before naming anyone.
3. State exclusions plainly: location, seniority, must-haves. Respect is a filter that works both ways.
4. Close with the path: where to apply, what to send, when they will hear back. Lint with tools/caption_linter.py.
5. Score with tools/content_scorer.py --type post. Culture claims with no evidence cap credibility.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The role post, ready to paste
- Employer proof pieces to publish around it
- Exclusions and terms, stated plainly
- The candidate path, step by step

## Example

'You will own month-end close for 12 small firms, with two juniors and a template library we maintain. Remote within two time zones. Salary band in the posting; we reply to every applicant within two weeks.'

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Perks list where the work should be
- 'Fast-paced environment' meaning understaffed
- Culture claims no employee would recognise
- Ghosting applicants after preaching respect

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
tools/caption_linter.py                    the LinkedIn checks: opening, hashtags, bait
tools/content_scorer.py                    the seven-dimension score
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
