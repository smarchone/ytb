# ytb

**Keep up with a YouTube channel without watching it.**

Good channels post more hours of talks than anyone can watch, and you can't skim a video. So you either
fall behind or burn evenings on talks that repeat each other, and the one idea three speakers agreed
on never surfaces.

ytb reads every video for you. Each talk gets a one-page brief: what it's about, the questions it
answers, its claims. Each channel gets a brain: topics, the ideas speakers keep returning to, what each
idea gets you, and every point linked to the moment it was said. Each refresh tells you what changed:
new ideas, new pushback, better evidence. Watch only the minutes that matter.

```
video ─▶ transcript ─▶ brief ─▶ topics/*.md   topic › idea › point
                              ├─▶ runs/*.md     what each refresh added
                              └─▶ index.md      the whole brain in one file (generated)
                                      └─▶ docs/ (rendered) ─▶ GitHub Pages
```

## Use

Run from this folder with a coding agent ([Claude Code](https://claude.com/claude-code) or any agent
that reads `AGENTS.md`). Needs [`uv`](https://docs.astral.sh/uv/).

| command | does |
|---|---|
| `/ytb add <channel-url> [--last N]` | follow a channel and backfill its latest N videos |
| `/ytb refresh [channel] [--limit N]` | daily: new videos → briefs → points placed under ideas, with a delta |
| `/ytb refresh <channel> full` | rare: regroup a channel's topics and ideas |
| `/ytb deploy [message]` | render `docs/`, commit, push to Pages |

The agent triages videos and writes briefs and the brain. A script does every fetch and render:
`.agents/skills/ytb/scripts/ytb.py`. The workflow itself is in `.agents/skills/ytb/SKILL.md`.
