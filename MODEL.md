# MODEL · ytb

The shape of the system, in one page. Workflow: `.agents/skills/ytb/SKILL.md`. Formats:
`brief-format.md`, `brain-format.md`.

## Purpose

A blog over a YouTube channel for people to catch up fast: what the channel knows, as short
claim-titled posts grouped by topic, each backed by points from the talks.

## Constructs

```
channel ──1:n── video ──1:1── brief ──1:n── point ──n:1── idea ──n:1── topic
```

| construct | what it is | lives in |
|---|---|---|
| **channel** | one YouTube channel, fully isolated (never cites another) | `<channel>/channel.md` (name, url, about, stance) |
| **brief** | one video, read once: title (the finding), Context, Questions, Pitch, Claims, Concepts, How it works, Evidence, Takeaways | `<channel>/briefs/<date>-<title>.md` |
| **topic** | an area you'd browse, answering one reader question, with a short intro | `<channel>/topics/<topic>.md` |
| **idea** | a short post: a claim as its title, a 2–4 sentence lede, then its points as evidence | `## ` in a topic file |
| **point** | how one video contributes to an idea: situation → what was done or argued → how it went; `Against:` for pushback | `- ` under an idea |
| **index** | every topic and idea with its full description, in one file | `<channel>/index.md` |

## Rules that hold the shape

- **One point per video per idea.** Merge what serves one argument; a second point only for something unrelated.
- **One home per idea, one idea per claim.** A claim that fits no idea stays in its brief.
- **Same idea = same mechanism**, not the same subject. An idea can start from one video.
- **No speaker names in text.** A point leads with the situation; provenance is the reference `([[brief|Name]] m:ss)`.
- **Outcomes stay implicit** in the point's sentence: no result labels, no tags.
- **Topic files are the only source.** `index.md` is generated, never edited.

## Pipeline

```
video ─▶ transcript ─▶ brief ─▶ topic files ─┬─▶ index.md   (render: whole brain in one file)
        (ytb.py)      (agent)   (agent)      └─▶ docs/      (render: static site on GitHub Pages)
```

| step | who | does |
|---|---|---|
| fetch | `ytb.py new · fetch · skip` | list unseen videos, pull transcripts (kept local, never committed) |
| brief | agent | write one brief per transcript |
| place | agent | read `index.md`; match each claim to an idea: join, push back, new idea, or stay in the brief |
| render | `ytb.py render` | regenerate `index.md` and `docs/` |
| deploy | `/ytb deploy` | commit and push |

Rare `full` refresh: recluster points into new posts and topics, no count limits. Daily refresh never renames or moves ideas.

## Site (`docs/<channel>.html`)

| view | shows |
|---|---|
| Topic (landing: the first topic) | intro, the most-argued post as a lead, then the other posts as cards |
| All videos | every briefed talk, newest first |
| Idea | explanation, points (each with → to its brief), then its videos |
| Brief | side column: Context, Questions, Pitch, Claims with ▶ timestamps |
