# Brain format (per channel)

The brain is what the channel has said so far: **topic › idea › points**. It is written to be read
as plain markdown (Obsidian or any editor) and renders to the site. The delta, what each refresh
added, lives in `runs/`, one file per refresh, in the same terms.

```
video ──1:n── point ──n:1── idea ──n:1── topic        video ↔ idea is many-to-many, through points
```

## References

Every point and refresh line ends with one reference: the brief and the moment.

```
([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 4:11)
```

The brief's file name (Obsidian resolves it), the speaker's last name, and the `m:ss` from the brief's
claim. No URLs, no dates in the text: the site finds the video from the brief and links the moment.

## <channel>/topics/<topic-slug>.md

```md
---
type: topic
channel: ai-engineer
updated: 2026-12-09
---
# Agent harness design

The harness is everything around the model: its tools, prompts, loop and checks. As models improve,
speakers keep it small, delete parts the model no longer needs, and turn what must always happen
into scripts and rules rather than instructions.

## Less scaffolding for stronger models

Agent harnesses grew special tools, long prompts and step-by-step instructions to make up for what
early models couldn't do. Each model generation makes some of that unnecessary, and leftover
scaffolding costs tokens and can get in the model's way. The idea: regularly strip the harness back
to what the current model still needs.

- Rebuilding a coding agent's harness, a routine every six months at Google DeepMind, 10–20 dedicated tools were replaced with one bash tool; on ~350 tasks it scored the same at about half the cost per task, because stronger models chain several commands per call. ([[…schmid|Schmid]] 7:15)
- In a 1.5M-line codebase run solo with agents, AGENTS.md is capped at 21 lines by a CI check, and architecture lives in 100+ decision records the agent looks up when needed. ([[…dodds|Dodds]] 29:51)
- Against: in industrial quoting and video-editing deployments, the systems that work still use fixed small steps, explicit domain rules and specialized tools, because models miss rules nobody wrote down. ([[…mahdid|Mahdid]] 31:31)

See also: A harness is a small loop
```

| part | shape | rule |
|---|---|---|
| **topic** (`#`, one file) | an area you'd browse, 1–4 words, then a 2–3 sentence intro | it answers one question a reader would bring ("how do I know agent work is right?"); no count limits |
| **idea** (`##`) | a short post; its title is the **claim**, ≤ 8 words, striking enough to click | can a talk be **for or against** it? ("Memory" fails, "Offline dreaming memory" is a label; "Agents should learn while they sleep" passes) |
| idea paragraph | the post's lede, 2–4 sentences: the problem, the claim, how it works | a newcomer understands the idea from this alone; no examples, numbers or speakers (those are the points) |
| point (`- `) | how one talk contributes: **situation → what was done or argued → how it went**, in 1–2 plain sentences + reference | **one point per talk per idea**, merging everything that serves the same argument; a second point only for something unrelated. Lead with the situation (the company, product or setting), never the speaker's name (it's in the reference). The outcome stays implicit in the sentence: no "Result:" label, no "not measured" |
| `- Against:` | a point that pushes back on the idea, same shape | always its own point |
| `See also:` | other idea names, ` · `-separated | optional |

- **One home per idea.** Each of a brief's claims feeds at most one idea; a claim that fits no idea stays in its brief.
- **An idea can start from one talk**, with one or two points. It grows when another talk adds a view.
- **Same idea = same mechanism**, not the same subject. "Risk-scored lanes" and "isolated critic" are both review, different ideas.
- **Idea names are stable** between full refreshes. A full refresh reclusters from the points: ideas split, merge and get new titles freely (no 1:1 with the old ones), and every brief's `ideas:` is reset.
- Plain words, no undefined jargon. Write for someone who hasn't seen the talk.
- Not stored: status, counts, dates. The site derives them from the points.

## <channel>/index.md (generated)

`ytb.py render` writes it from the topic files every time: the channel stance (from `channel.md`),
then every topic with its intro and every idea with its full description and brief count. It is the
whole brain in one file, for reading in one go and for placing new claims. **Never edit it**; edit
the topic files. Topics are ordered by how many points they hold.

## <channel>/runs/<date>.md (the delta, generated)

`ytb.py delta <slug>` writes it by diffing the topic files against the last commit: the brain's
additions, in the brain's own shape. Never write it by hand; it can only say what the topic files
show. The site shows runs newest first as Latest.

```md
## 2026-12-09 · 3 new briefs

briefs: [[<brief>|Schmid]] · [[<brief>|Poehnelt]] · [[<brief>|Mathur]]

summary:
- <2-4 bullets by the agent: what this run changed in the brain>

### Agent harness design

#### Throwaway migration skill · new idea
<the idea's description, copied from its topic file>

- <the new point, exactly as in the topic file> ([[<brief>|Poehnelt]] 14:34)

#### Less scaffolding for stronger models · +1 brief, now 5
- <the new point> ([[<brief>|Schmid]] 7:15)
```

- **briefs:** the briefs added since the last commit, plus any brief cited for the first time.
- **summary:** the one hand-written part. The script leaves a `TODO` bullet; the agent replaces it
  with 2–4 plain bullets, one per change in understanding (a new idea, a first measured result,
  pushback), drawn only from the points below. `render` warns while it says TODO. The site's Latest
  view shows only the briefs and the summary; the points stay in the file.
- **Per idea**, a label: `new idea` (with its description), `pushback` (a new `Against:` point), or
  `+N briefs, now M`. Inside a topic: new ideas first, then pushback, then joins.
- A point counts as new when its reference (brief + moment) wasn't under that idea before, so
  rewording an existing point doesn't show up as news.
- The channel stance lives in `channel.md` as `stance:`; update it only when it no longer holds.
