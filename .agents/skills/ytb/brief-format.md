# Brief format (one per video)

Written once, same filename as its transcript, in `<channel>/briefs/`. Six parts, each with one
shape, so a reader knows what each one holds before reading it. The title and the Pitch tell the
whole talk. Claims are its argument, and the parts below go deeper. The insight pass reads Claims and
Takeaways. The feed uses the title as its one-liner.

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
insights: []                    # filled by the insight pass: ### headings this brief supports
---
# <what the talk found, as a statement: the feed's one-liner>
<speaker, org> · <n> min · [▶ watch](https://youtu.be/<id>)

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
| Pitch | 3-5 sentences | Problem → argument → how → result. No list, no jargon left undefined. |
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
