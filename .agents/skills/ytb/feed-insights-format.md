# Feed and insights format

Both files render to the site, so links go to YouTube timestamps, not to briefs (briefs stay local;
a `[[wikilink]]` renders as plain text).

## <channel>/feed.md

Newest refresh block on top. One entry per new video (heading + 3–4 short bullet points), then one line on what changed in the insights.

```md
# Feed

## 2026-12-08 · +4 videos · 2 skipped
### [Should This Merge? — Itamar Friedman, Qodo](https://youtu.be/u97zh6Rx8to) · 12 min
- AI coding agents produce piles of PRs, and AI review bots only list findings—so humans still have to read every one.
- **Missing signal is merge risk:** score how bad it is if a PR goes wrong across blast radius, behavioral complexity, and potential damage.
- Route PRs into lanes after re-scoring each fix: low risk auto-approves, medium gets a reviewer, high also reviews the spec and plan.

### [Fighting Slop — Ankit Jain, Aviator](https://youtu.be/Hs6nyeN5-bw) · 24 min
- ...

**Insights:** new › Stop reading every PR; flag the risky ones for a person (2 talks) ·
joined › People stop reading code and start making the calls (+1, 3 talks) · tension › <heading>
```

- Under each video heading: 3–4 short bullet points distilled from the brief's **Pitch** (problem → argument → how → result). Keep each bullet crisp and scannable; bold a short lead-in when it helps scanning. Nothing else.
- Full-refresh blocks carry only the Insights line, with `merged`, `split`, `renamed`, `dropped`, `new`.
- Skipped videos get no entry; their count is in the heading.

## <channel>/insights.md

```md
---
type: insights
channel: <slug>
updated: <YYYY-MM-DD>
---
# <Channel name>
stance: <where this channel stands now, one line: what its talks keep converging on>

## AI code review
### Stop reading every PR; flag the risky ones for a person
new: 2026-12-08 · joined: 2026-12-08 · talks: 2
AI writes more pull requests than people can read. One speaker scores each PR's risk and auto-approves
the safe ones; the other has people check the reasoning and test results instead of the code.
so what: Auto-approve low-risk PRs and spend reviewer time on the risky ones.
- 12-04 · risk = blast radius × complexity × damage, not findings [Itamar Friedman @2:45](https://youtu.be/u97zh6Rx8to?t=165)
- 12-04 · the diff never showed why; review intent, decisions and captured evidence instead [Ankit Jain @5:09](https://youtu.be/Hs6nyeN5-bw?t=309)
tension: <date> · <what a talk says against it, one line> [Speaker @m:ss](...)

## Unthreaded
- 12-05 · judgement as the last human job [Ishaan Dey](https://youtu.be/JNcLmpm7Gds) — might join a "people make the calls" insight
```

- **Write for a reader skimming in 5 seconds.** Plain everyday words, short sentences, concrete
  nouns (PRs, tools, people), active voice. No insider terms (harness, gates, diff, scaffolding-style
  metaphors) unless the plain word doesn't exist; then say what it is in the same sentence.
- **Heading = the insight, ≤ 10 words.** A claim a newcomer gets on first read: "An AI can't fairly
  review its own code", not "The author can't grade its own work; review needs a second agent with
  different goals". No colon chains, no stacked clauses.
- **Why lines: 2 short sentences.** First what the talks show happening, then what they do about it.
  Name what speakers did, not abstractions ("One speaker scores each PR's risk", not "routing via
  orthogonal risk axes").
- **`so what:` ≤ 15 words, starts with a verb.** One action the reader could take tomorrow. It
  renders as the highlighted callout, so it's the line most readers act on.
- **`stance:` one plain sentence** on where the channel is heading.
- **One line per talk:** date, what this talk adds (≤ 12 words, its own angle, not a repeat of
  the heading), linked speaker + timestamp.
- `talks:` counts the lines; the site shows it. `new:`/`joined:` mark when it changed.
- **Theme names (`##`) use the field's own vocabulary**, the terms practitioners search and say
  ("AI code review", "Agent harness design", "Human-in-the-loop"), 1-4 words. Insight headings below
  them stay plain: the theme is the label, the insight is the sentence.
- Themes are this channel's own, grown from its talks; incremental adds a theme only when a
  new insight fits none.
