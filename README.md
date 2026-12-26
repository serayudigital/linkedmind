<p align="center">
  <img src="assets/linkedmind.png" alt="LinkedMind - LinkedIn intelligence &amp; agent skills" width="100%">
</p>

# LinkedMind

**LinkedIn intelligence & agent skills.**

A LinkedIn content toolkit that scores what it produces. Not a
generator that hands you a post - a set of skills that hand you
a draft, the scores that say where it is weak, and the one
thing to fix next. Built for the professional room: openings
that survive the feed preview, carousels people save, comments
that build a reputation, and a profile that converts the
readers your posts earn.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than
another prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold who you are, who you
talk to, what you sell, what you may not claim, and what your
good posts looked like.

Every skill reads them. The result is that no skill ever asks
"who is this account for?" twice, and that a post, a comment,
and a connection note sound like the same person. Identity
also records Premium and creator features, so a newsletter or
InMail plan is only drafted for an account that has them.

### The Intelligence Layer

Content is scored on **7 independent dimensions** - Hook,
Content, Depth, Engagement, Credibility, Brand, Conversion -
each broken into weighted components. Depth is this platform's
retention: finishing the piece, saving the checklist, and
returning for the next instalment. Credibility is the LinkedIn
currency, and it has its own dimension because an undocumented
result costs more here than a weak opening.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for
a decision a skill has to make: what kind of opening survives
the feed preview, what earns the next swipe, where the
searchable words go in a headline, how a topic decays, and
what a comment actually means compared to a reaction.

### It reads your own numbers back

2 tools take the tables you fill in by hand and give them back
as a decision. `analytics.py` reads your post metrics -
impressions, reactions, comments, reposts, profile views - and
answers which format earns the most worth per thousand
impressions, which lever your content is not pulling, and
whether a higher hook score actually paid off **for you**.
`trend_analyzer.py` ranks the topics you collected against
freshness, momentum, crowding and pillar fit, and names the
one worth joining.

Neither has a benchmark in it, because there is no published
benchmark for a good comment rate in your niche. Both compare
your rows to each other and tell you when the sample is too
small to conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a
draft - including a connection note that pitches in the first
breath.

---

## Install

```bash
/plugin marketplace add serayudigital/linkedmind
/plugin install linkedmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/linkedmind
```

Then set up your brand memory - ten minutes, and it is the
difference between content you publish and content you
rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An
unfilled file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `li-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `li-post` | Feed post whose first two lines survive the preview, scored |
| `li-carousel` | Document carousel: cover promise, one idea per slide, save-worthy summary |
| `li-article` | Article or newsletter issue, plus its introducing post |
| `li-visual` | Photo, screenshot, chart and video direction, alt text included |
| `li-repurpose` | One piece rebuilt natively for this feed, never copied raw |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `li-plan` | Content plan sized to real hours, comment windows included |
| `li-series` | Named series: promise, shape, cadence, retirement rule |
| `li-trend` | Topic judgment: type, decay, crowding, honest angle |
| `li-research` | Research from posts you collect, ranked by substance |

### Engagement

| Skill | What it does |
| --- | --- |
| `li-comment` | Comments that build reputation in other rooms |
| `li-connect` | Connection notes and opening messages without spam |
| `li-event` | Events and Live: title, invite, run of show, follow-up |
| `li-advocacy` | Employee advocacy in real voices, with guardrails |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `li-human` | The AI-fingerprint pass - corporate fog, rhythm, stock phrases |
| `li-profile` | Profile audit against a weighted rubric, ranked repairs |
| `li-company` | Company Page mix: proof, people, teaching, fewer announcements |
| `li-brand` | Positioning, pillars and voice, written into brand memory |
| `li-offer` | B2B offer posts with disclosure, without promised pipeline |
| `li-recruit` | Hiring and employer-branding content around real work |
| `li-audit` | Profile, content and numbers diagnosed as one system |
| `li-analytics` | Your numbers in, one recommendation out |
| `li-experiment` | One-variable experiments judged on your own baseline |
| `li-safety` | Account safety, impersonation and scam playbook |

---

## The tools

All local, all Python, no network, no API key. They run on
your machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type post --keywords "invoice terms,late payment"

# first lines, ranked
python3 tools/hookscore.py hooks.txt

# the LinkedIn checks: opening, hashtags, bait, walls of text
python3 tools/caption_linter.py post.txt
python3 tools/caption_linter.py note.txt --type message

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# carousel and article pacing
python3 tools/beats.py slides.txt

# the ranked research file
python3 tools/swipe.py captured.tsv

# your own post metrics, read back
python3 tools/analytics.py posts.tsv

# the topics you collected, ranked
python3 tools/trend_analyzer.py topics.tsv --pillars "invoicing,contracts"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim,
engagement bait, a promised result, or a pitch in the first
message. That makes it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

62 tests over the 9 tools and the pack itself: every tool
runs, every skill's frontmatter parses, every `tools/` path a
skill names exists, every `intelligence/` layer has a spec,
and the FAIL overrides actually fail. No dependencies beyond
the standard library.

---

## What this will not do

Being straight about the edges matters more than the feature
list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists
  with weights: they are good at killing weak openings and
  drafts, and they cannot tell you which of two good posts
  wins. Nothing that reads text can, because that is decided
  by your timing, your audience, and who LinkedIn shows it to.
- **It does not fabricate.** No invented metrics, clients,
  revenue, titles, or credentials under your name. Not even as
  a placeholder that looks plausible. If a number is needed
  and you did not supply it, the draft ships with
  `{{your number}}` in it and a flag.
- **It does not scrape LinkedIn.** No scraping, no automation,
  no bulk messaging, no access to a private account. The
  research skills work from posts you collect yourself.
- **It does not post or send.** It produces drafts and scores.
  You publish, you connect, you send.
- **It does not promise a result.** It measures, and it tells
  you what it measured.

---

## Repository layout

```
serayudigital/linkedmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + li-core as the orchestrator
│   ├── li-core/                 the orchestrator
│   ├── li-post/  li-carousel/  li-article/  li-visual/
│   ├── li-comment/ li-connect/ li-profile/ li-company/
│   ├── li-advocacy/ li-recruit/ li-offer/ li-audit/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               opening shapes, profile rubric, fog lexicon
│   ├── templates/               brief, hook bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       62 tests, standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
