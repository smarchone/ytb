---
type: brief
video: TqWEJhxcWzk
url: https://youtu.be/TqWEJhxcWzk
title: "Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks"
speaker: "Elise Gonzales & Bradford Chang, Databricks"
published: 2026-12-13
minutes: 62
cite: "[[ytb/ai-engineer/transcripts/2026-12-13-agentic-code-review-with-omnigent-elise-gonzales-bradford-ch]]"
ideas: ["Stop reading diffs; review the decisions", "Two models review better than one", "Review findings must prove they matter", "The harness, not the model, decides what runs", "Make the worst case small", "Point software factories at products you already have"]
---
# Running two coding agents on the same PR catches problems one of them misses
Elise Gonzales & Bradford Chang, Databricks · 62 min · [▶ watch](https://youtu.be/TqWEJhxcWzk)

**Context:** Omnigent, an open-source tool from Databricks, drew about 4,400 pull requests (PRs) in a month, too many for people to review. Gonzales, its product manager, and Chang, a solution architect, run a workshop on the review-and-repair setup they use.

**Questions**
- How do I review far more PRs than my team can read?
- Is it worth having more than one model review a change?
- How do I get rid of nitpicking review comments?
- How do I let an agent fix code without letting it do anything it likes?

**Pitch:** Agents now open more PRs than people can review, so agents should take the first pass and people the decisions. Omnigent sits above coding agents like Claude Code and Codex (a "meta-harness"), runs both on each PR and merges their findings into one comment. Review focus, models and blocked actions live in short config files that apply to every agent. In the demo it found a data leak, dropped style comments after a one-line edit, and wrote the fix and a regression test when a person asked.

## Claims
1. **Agents should do the first review pass, so people only make the decisions.** Agents dig for bugs and reproduce them; people judge whether the fix and the direction are right. [▶ 2:08](https://youtu.be/TqWEJhxcWzk?t=128) [▶ 2:57](https://youtu.be/TqWEJhxcWzk?t=177)
2. **Different coding agents reviewing one PR find more than either alone.** Each brings its own perspective, like a second human reviewer, and an orchestrator merges the findings. [▶ 33:15](https://youtu.be/TqWEJhxcWzk?t=1995)
3. **A review agent's focus should be tuned to what the team cares about.** One line of config can demand file-and-line evidence, impact and a test for each finding, and skip style. [▶ 36:14](https://youtu.be/TqWEJhxcWzk?t=2174)
4. **Agent policies should sit above the coding agents, so one rule covers all of them.** Databricks found the same check, like catching a pasted API key, had to be built differently for each tool. [▶ 52:20](https://youtu.be/TqWEJhxcWzk?t=3140)
5. **Policies steer agents; only a sandbox truly contains them.** For anything that must never happen, add OS limits or a throwaway machine, because a policy alone is not a sandbox. [▶ 50:37](https://youtu.be/TqWEJhxcWzk?t=3037)
6. **Issue reports can flow to a proposed fix without an engineer.** One agent reproduces the issue, a second fixes it and opens a PR, and maintainers approve. [▶ 58:56](https://youtu.be/TqWEJhxcWzk?t=3536)

## Concepts
- **meta-harness**: a layer that runs several coding agents through one interface, with shared rules (#2)
- **policy**: a declared rule checked on each agent action, such as "no repo-wide search" (#4)

## How it works
```
PR opened ─▶ GitHub Action ─▶ orchestrator ─▶ Claude Code + Codex ─▶ one merged comment
person comments "repair …" ─▶ repair agent (under policy) ─▶ fix + regression test
```
Trade-off: two reviews per PR cost more inference than one. Failure mode: running repairs on an unsandboxed CI runner with code you don't trust.

## Evidence
- **#1 · own data:** about 4,400 PRs in a month on the Omnigent repo [▶ 1:08](https://youtu.be/TqWEJhxcWzk?t=68)
- **#2 · demo:** review flagged a CSV export leaking every user's notes; only Claude Code noticed the new test couldn't catch it [▶ 33:15](https://youtu.be/TqWEJhxcWzk?t=1995)
- **#3 · demo:** after the focus line changed, style comments disappeared from the second review (one model was swapped too) [▶ 47:55](https://youtu.be/TqWEJhxcWzk?t=2875)
- **#4 · demo:** told to search the whole repo, the repair agent was blocked by the policy and carried on with the rest [▶ 56:00](https://youtu.be/TqWEJhxcWzk?t=3360)

## Takeaways
- Review agents are configuration, which means trying a new model on your PRs can be a one-word edit.
- Write down what your team wants a review to ignore, not only what it should find.
- Keep repairs behind a person's comment until they run in a sandbox.
- Pick one slow step in your delivery process that could run while you're in meetings, and automate that first.
