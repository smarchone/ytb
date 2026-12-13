---
type: brief
video: PEkRWqhBbl4
url: https://youtu.be/PEkRWqhBbl4
title: "Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory"
speaker: "Luke Alvoeiro, Factory"
published: 2026-12-12
minutes: 16
cite: "[[ytb/ai-engineer/transcripts/2026-12-12-earning-autonomy-from-missions-to-workstreams-luke-alvoeiro]]"
ideas: ["Agents earn autonomy the way new hires do", "Agents should write code, not tool calls", "Give each agent one area to own", "Agents shouldn't grade their own work", "Review findings must prove they matter", "Agents should learn while they sleep", "Point software factories at products you already have"]
---
# Coding agents earn full autonomy one checkpoint at a time, judged by how often their merges need no fix
Luke Alvoeiro, Factory · 16 min · [▶ watch](https://youtu.be/PEkRWqhBbl4)

**Context:** Factory's Missions product ran plan-up-front multi-agent projects for days, but teams found it rigid, costly and private to one person. Alvoeiro leads Factory's core agent team and describes its replacement, Workstreams.

**Questions**
- Why did a plan-everything-up-front multi-agent product fit only some work?
- How should an always-running agent team be orchestrated?
- When is it safe to let agent PRs merge without a person?
- What does a software factory look like in production?

**Pitch:** Missions assumed you could plan everything up front, its milestone reviews ballooned scope, and what it learned stayed with one person. Factory rebuilt around an operating-system model: a cheaper agent that writes programs instead of single tool calls, scalable sandboxes, and Workstreams, standing goals run by a short-instruction orchestrator that delegates by area of ownership. Work flows from signals (Slack, Sentry) to a spec, a PR and platform-level validation, with human checkpoints at L1 that are removed as the work proves itself, up to auto-merge at L4. The bar for L4 is a regret-free merge rate better than human PRs; at Factory 52% of PRs now come from workstreams.

## Claims
1. **The best software factories are built around people, not lights-out.** People decide what matters and how far to trust agents; agents earn their keep by delivering. [▶ 1:42](https://youtu.be/PEkRWqhBbl4?t=102)
2. **Adversarial review at every milestone ballooned agent projects.** Strong reviewers kept finding issues, growing one mission from 60 features to over 200, with cost and time to match. [▶ 2:43](https://youtu.be/PEkRWqhBbl4?t=163)
3. **Code mode cuts long-horizon agent waste.** The model writes one program that runs many tools and prints only what matters, instead of one call per round trip. [▶ 4:43](https://youtu.be/PEkRWqhBbl4?t=283)
4. **Rigid agent graphs failed; a short-instruction orchestrator works.** A rule-bound DAG of agents was too rigid, too costly and didn't generalize; the orchestrator now just delegates first and gives each agent an area of ownership. [▶ 6:33](https://youtu.be/PEkRWqhBbl4?t=393)
5. **Autonomy is raised one checkpoint at a time.** L1 pauses at spec, PR and merge; the owner removes checkpoints as specs prove accurate and PRs merge cleanly, up to L4 auto-merge. [▶ 9:03](https://youtu.be/PEkRWqhBbl4?t=543)
6. **Agents should learn from shared memory and each other's work.** A shared file system holds memory and versioned skills; agents mine teammates' PRs and review comments into them, so nothing starts cold. [▶ 9:49](https://youtu.be/PEkRWqhBbl4?t=589)
7. **The merge judge reads its rules from mainline, so a change can't rewrite them.** After code, security and QA review, a risk judge with the diff and a checkout decides; review guidelines are mined weekly and reverts traced daily back into the loop. [▶ 11:34](https://youtu.be/PEkRWqhBbl4?t=694)
8. **Auto-merge is earned when agent PRs break less than human ones.** The metric is the regret-free merge rate: changes that never need a revert or follow-up, measured for both side by side, like self-driving cars. [▶ 12:32](https://youtu.be/PEkRWqhBbl4?t=752)
9. **A software factory starts by naming the signals you track.** Bug reports in Slack, failing CI, error spikes and orphan tickets all wait on someone to notice; hand the costliest one to a workstream at L1. [▶ 14:22](https://youtu.be/PEkRWqhBbl4?t=862)

## Concepts
- **signal**: anything that tells you how software should evolve, like a Sentry alert or a Slack request (#9)
- **workstream**: a standing goal with an identity, environment, memory and a team of agents under an orchestrator (#4)
- **code mode**: programmatic tool calling, where the model writes a program that calls many tools at once (#3)
- **regret-free merge rate**: share of merged changes that never need a revert or follow-up fix (#8)

## How it works
```
signal (Slack · Sentry · Linear) ─▶ triage vs goal ─▶ spec ─▶ PR ─▶ code·security·QA review ─▶ risk judge ─▶ merge
checkpoints at spec / PR / merge (L1) ─▶ removed as regret-free merge rate holds ─▶ L4 auto-merge
```
Trade-off: autonomy waits on measured trust, so early levels still cost human time. Failure mode: rigid orchestration graphs don't generalize.

## Evidence
- **#3 · own data:** moving 150 Linear tickets took ~30 inference requests and 1M tokens one call at a time, ~60k tokens as one program [▶ 4:43](https://youtu.be/PEkRWqhBbl4?t=283)
- **#2 · own data:** milestone adversarial review grew a mission from 60 to over 200 features [▶ 2:43](https://youtu.be/PEkRWqhBbl4?t=163)
- **#9 · own data:** one October week, ~800 PRs, 99% Droid-written and all Droid-reviewed; 52% from workstreams; the Slack bug-report workstream merges 53 PRs a week, flaky tests ~40 [▶ 13:31](https://youtu.be/PEkRWqhBbl4?t=811)

## Takeaways
- Trust is a dial, not a day-one decision, which means you only need to trust an agent enough to unlock the next checkpoint.
- Engineers become regulators of the factory: they choose signals, goals, review guidelines and autonomy levels.
- Write down your team's signals and give the one that wastes the most time to an agent team that stops for review at every step.
- Measure agent and human PRs on the same regret-free merge rate before letting agents auto-merge.
