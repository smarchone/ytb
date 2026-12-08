# ytb

**Keep up with a YouTube channel without watching it.**

Good channels post more hours of talks than anyone can watch, and you can't skim a video. So you either
fall behind or burn evenings on talks that repeat each other, and the one idea three speakers agreed
on never surfaces.

ytb reads every video for you. Each channel becomes a feed you can scan in seconds, a one-page brief per
talk, and insights: the ideas that hold across two or more talks, each claim linked to the moment it
was said. Watch only the minutes that matter.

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
