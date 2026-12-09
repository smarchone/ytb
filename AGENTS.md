# AGENTS.md · ytb

YouTube channel briefs and brains. Each channel is an isolated folder: transcript → brief → brain (topics › ideas › points) + a delta per refresh,
rendered to `docs/` and served by GitHub Pages.

## Commands

When the operator types one of these, read `.agents/skills/ytb/SKILL.md` and follow it exactly:

| operator types | does |
|---|---|
| `/ytb add <channel-url> [--last N]` | start a channel and backfill its latest N videos |
| `/ytb refresh [channel] [--limit N]` | daily: new videos → briefs → points placed under ideas, delta logged |
| `/ytb refresh <channel> full` | rare: regroup a channel's topics and ideas |
| `/ytb deploy [message]` | render `docs/`, commit, push to Pages |

A plain request ("refresh AI Engineer", "what's new on the channels") maps to the same file.

## Rules

- Run from this folder. Fetch, seen.md and docs/ change only through `.agents/skills/ytb/scripts/ytb.py` (needs `uv`).
- Channels never cite each other.
- Never commit `*/transcripts/` (gitignored: the creators' words stay local). Never force-push.
