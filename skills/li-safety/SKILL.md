---
name: li-safety
description: Protect the LinkedIn account and reputation: login and verification hygiene, impersonation and scam patterns, privacy settings, and what to do when something goes wrong. Use when the user asks about security, a suspicious message, a fake profile, or account settings.
---

# li-safety

A LinkedIn account is a career asset with a password. This skill covers the hygiene that keeps it yours - verification, sessions, privacy choices - and the playbook for impersonators and too-good messages, without inventing platform rules.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `li-core` instead of writing around
the gap.

## Inputs

- What prompted the question: message, profile, login alert, or general hygiene
- Account type: personal, Page admin, Premium, recruiter tools
- What the user has already clicked, shared, or changed - honestly

If a required input is missing, ask for it in one batched
question. Do not invent a number, a client, a result or a
credential to fill the hole; ship `{{your number}}` and flag
it instead.

## Workflow

1. Triage first: if credentials were shared or a session looks wrong, secure the account before discussing content. Change password, review active sessions, enable two-step verification.
2. For impersonation: collect the profile URL and screenshots, report through the platform's own flow, warn connections with a short factual post if needed.
3. For suspicious offers: verify the company and person outside the message thread; real hiring does not ask for payment, gift cards, or banking details.
4. Review privacy choices with intent: profile visibility, connection list, activity broadcasts, data sharing settings - as they appear in the app today.
5. Write the recovery notes down: where verification codes live, who else admins the Page, what to check monthly.

## Output

Return the LinkedMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The immediate steps, in order
- What to report, where, with what evidence
- Settings to review, as found in the app
- The monthly hygiene checklist

## Example

A 'recruiter' offers a role and asks for a training fee by gift card. Verdict: scam pattern. Report, block, warn connections in one factual post, no engagement with the sender.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Following a login link from a message instead of the app
- Paying anything to start a job
- One admin on a Company Page with no backup
- Quoting platform rules from memory instead of the app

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
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
