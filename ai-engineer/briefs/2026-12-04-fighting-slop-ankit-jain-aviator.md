---
type: brief
video: Hs6nyeN5-bw
url: https://youtu.be/Hs6nyeN5-bw
title: "Fighting Slop — Ankit Jain, Aviator"
speaker: "Ankit Jain, Aviator"
published: 2026-12-04
minutes: 24
cite: "[[ytb/ai-engineer/transcripts/2026-12-04-fighting-slop-ankit-jain-aviator]]"
ideas: ["If it must always happen, don't prompt it", "Agents shouldn't grade their own work", "Stop reading diffs; review the decisions"]
---
# Stop reading diffs: review intent, evidence and decisions, and own the rules instead of the code
Ankit Jain, Aviator · 24 min · [▶ watch](https://youtu.be/Hs6nyeN5-bw)

**Context:** AI now writes 600-line PRs nobody can really review, and bots already catch most bugs. Jain's team at Aviator rethought what review is for.

**Questions**
- What is code review really for?
- What should people review when they stop reading diffs?
- How do repeated comments become checks?

**Pitch:** AI now writes 600-line PRs that nobody can really review, and AI bots already catch
most bugs. Jain argues review was never about bugs: it's how a team keeps a shared model of the
system. So stop reading diffs. Let agents argue before the PR, compile repeated comments into
checks, and have humans review only the decisions and the captured evidence. His 9-person team
merged 4x the PRs, in 3.4 hours instead of 2.1 days, with fewer reverts.

## Claims
1. **Code review is for shared mental models, not bugs.** Only 14% of review comments are bugs. [▶ 3:24](https://youtu.be/Hs6nyeN5-bw?t=204)
   > "Code review is not about the code. It's not about finding bugs. It's for us to build mental models."
2. **AI PRs are too big to review by reading.** The median is 600+ lines, past the 400 where review quality drops, and a diff never shows why. [▶ 5:09](https://youtu.be/Hs6nyeN5-bw?t=309)
3. **Fully automated review loses the decisions.** Opinions and trade-offs are the part only humans add. [▶ 5:57](https://youtu.be/Hs6nyeN5-bw?t=357)
4. **Let agents argue before a PR exists.** An author agent and a reviewer agent with opposite goals, with every disagreement written down. [▶ 8:24](https://youtu.be/Hs6nyeN5-bw?t=504)
5. **Capture intent and acceptance criteria instead of specs.** Specs rot unless maintained; intent and criteria already live in the agent session. [▶ 9:15](https://youtu.be/Hs6nyeN5-bw?t=555)
6. **Repeated review comments are unwritten rules.** Mine them into invariants, then compile them to deterministic checks. [▶ 10:55](https://youtu.be/Hs6nyeN5-bw?t=655)
   > "Every comment your team repeats is a guard rail you haven't written."
7. **A rule without an owner goes stale.** [▶ 12:43](https://youtu.be/Hs6nyeN5-bw?t=763)
8. **Humans should own the rules that verify the code, not the code.** [▶ 18:15](https://youtu.be/Hs6nyeN5-bw?t=1095)
   > "You can outsource your thinking, you can't outsource your understanding."

## Concepts
- **argue / capture / codify / prove / debate / own**: Aviator's six steps that replace line-by-line review (#4-#8)
- **intent + acceptance criteria**: why the change exists and how it should behave, taken from BDD (#5)
- **invariant**: a rule with scope, verified-by, provenance and owner (#6, #7)
- **shadow mode**: the LLM check and its script replacement run side by side before the script is promoted (#6)
- **context debt**: the team losing its understanding of the system (#1, #8)

## How it works
```
author agent ⇄ reviewer agent ─▶ decisions file ─▶ humans debate only the unsettled ones
past comments ─▶ rules ─▶ ast-grep checks (shadow ─▶ promote) ─▶ CI · acceptance criteria ─▶ agent captures evidence
```
Trade-off: the first 90 days are double work (reviewing code and the rules). Failure mode: rules nobody owns go stale.

## Evidence
- **#1 · study:** Microsoft 2013: 44% review to find bugs, 14% of comments are bugs [▶ 3:24](https://youtu.be/Hs6nyeN5-bw?t=204)
- **#2 · study:** 2006: review quality drops beyond 400 lines [▶ 4:15](https://youtu.be/Hs6nyeN5-bw?t=255)
- **#6 · own data:** one scan, 200 candidate comments → 64 rules → 19 deterministic checks [▶ 11:53](https://youtu.be/Hs6nyeN5-bw?t=713)
- **#8 · own data:** 9 engineers, ~100 → ~400 PRs a week; median merge 2.1 days → 3.4 hours; reverts down [▶ 19:19](https://youtu.be/Hs6nyeN5-bw?t=1159)

## Takeaways
- AI reviewers took over the bug-hunting, **which** exposed that human review comments were mostly decisions.
- Decisions outlive the PR, **which** makes a weekly decision log the team's tribal knowledge for agents.
- **Mine** your last 1,000 review comments and ship the top 20 as CI checks.
- **Review** intent, decisions and evidence instead of the diff.
