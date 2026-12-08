# ytb

YouTube channel feeds and insights. Each followed channel becomes a short feed of what's new and a set
of insights: ideas that hold across two or more of its videos, each cited to the moment it was said.

```
video ─▶ transcript ─▶ brief ─┬─▶ feed.md       what's new, per refresh
                              └─▶ insights.md   what holds across 2+ videos
                                      └─▶ docs/ (rendered) ─▶ GitHub Pages
```

## Use

Run from this folder with a coding agent ([Claude Code](https://claude.com/claude-code) or any agent
that reads `AGENTS.md`). Needs [`uv`](https://docs.astral.sh/uv/).

| command | does |
|---|---|
| `/ytb add <channel-url> [--last N]` | follow a channel and backfill its latest N videos |
| `/ytb refresh [channel] [--limit N]` | daily: new videos → briefs → feed, joined to insights |
| `/ytb refresh <channel> full` | rare: regroup all of a channel's insights |
| `/ytb deploy [message]` | render `docs/`, commit, push to Pages |

The agent triages videos and writes briefs, feed and insights. A script does every fetch and render:
`.agents/skills/ytb/scripts/ytb.py`. The workflow itself is in `.agents/skills/ytb/SKILL.md`.

## Layout

```
<channel>/channel.md     name, url, about
<channel>/briefs/        one per video
<channel>/feed.md        newest first
<channel>/insights.md    topics → insights → cited claims
<channel>/transcripts/   local only, never committed
docs/                    generated site, never edit
```

## Rules

- Channels are isolated: none cites another.
- Every claim links to its timestamp in the video.
- Transcripts stay local: the creators' words aren't republished.
