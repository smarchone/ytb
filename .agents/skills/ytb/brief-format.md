# Brief format (one per video)

Written once, same filename as its transcript, in `<channel>/briefs/`. Six parts, each with one
shape, so a reader knows what each one holds before reading it. The title says what the talk found;
Context and Questions say what it is about, so a reader decides in seconds whether it matters to them;
the Pitch tells the whole talk in a paragraph.
Claims are its answers, and the parts below go deeper. The brain pass places Claims (with their
Evidence) under ideas; Takeaways stay in the brief.

```md
---
type: brief
video: <id>
url: https://youtu.be/<id>
title: "<video title>"
speaker: "<name, org>"          # from the title or description; several: comma-separated
published: <YYYY-MM-DD>
minutes: <n>
cite: "[[ytb/<channel>/transcripts/<file>]]"   # Obsidian link: this repo sits at ytb/ in the vault
ideas: []                       # filled by the brain pass: the ideas its claims landed under
---
# <what the talk found, as a statement>
<speaker, org> · <n> min · [▶ watch](https://youtu.be/<id>)

**Context:** <1-2 sentences: the situation or problem the talk starts from, and who the speaker is to it>

**Questions**
- <2-4 questions the talk answers, in the reader's words>

**Pitch:** <the elevator pitch, 3-5 sentences: the problem, the speaker's argument, how it works,
and the result. Someone who reads only this can retell the talk.>

## Claims
1. **<the claim, as a standalone statement>.** <one line of support> [▶ m:ss](https://youtu.be/<id>?t=<sec>)
   > "<the speaker's exact words, only when memorable>"

## Concepts
- **<term>**: <what it means as this speaker uses it> (#<claim>)

## How it works                     ← only when the talk has a mechanism
```
<≤ 3-line flow: components and data flow, with ─▶>
```
Trade-off: <one line>. Failure mode: <one line>.

## Evidence                         ← only what the talk actually shows
- **#<claim> · <study | own data | demo | benchmark>:** <the fact or number> [▶ m:ss](...)

## Takeaways
- <a reframe: "X, which means Y">
- <Verb> <an action the talk suggests>
```

## Rules per part

| part | shape | rule |
|---|---|---|
| title | one statement | The finding, not the topic. Without the speaker's name (the byline carries it). |
| byline | speaker · length · ▶ watch | Straight from frontmatter. |
| Context | 1-2 sentences | The problem or situation, and the speaker's vantage point. No answers: those are Claims. |
| Questions | 2-4 bullets | What the talk answers, phrased as a reader would ask it. Each is answered by at least one claim. |
| Pitch | 3-5 sentences | Problem → argument → how → result. No list, no jargon left undefined. Sits above Claims. |
| Claims | numbered, 3-8 | `**Bold claim.**` naming its subject, one line of support, a ▶ chip. Talk order. Add a verbatim `>` quote under a claim only when the line is worth keeping; that's where the highlights live. |
| Concepts | term: meaning (#n) | Only terms the claims use; each points to the claim it serves. |
| How it works | ≤ 3-line flow + 2 lines | Skip it when the talk has no mechanism. |
| Evidence | **#n · kind:** fact ▶ | Each line backs a numbered claim. Kinds: study, own data, demo, benchmark. A claim with no line here was only asserted. |
| Takeaways | one line each | Either a reframe ("which means") or an action starting with a verb. Plain text, no bold. No facts: those belong in Claims or Evidence. |

- **No caps, no padding.** A thin talk gets a thin brief. Drop How it works or Evidence when empty.
- **Each claim and takeaway stands alone.** Insights quote them one at a time, so name the subject
  ("Review bots should score merge risk", not "they should score it").
- **Everything is the speaker's.** No ownership marks.
- **Skip the pitch-deck parts.** Sponsor reads, product demos without a claim, and hiring slides
  are not claims.
- **Auto-captions mangle names** ("Five Tran" = Fivetran). Fix them from the title and description.
- **Timestamps:** `t=<seconds>`, from the nearest `[m:ss]` transcript marker at or before the line;
  the chip shows `▶ m:ss`.
