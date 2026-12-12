---
type: brief
video: dhlpFrzDyoU
url: https://youtu.be/dhlpFrzDyoU
title: "Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro"
speaker: "Doug Clauson, Kiro"
published: 2026-12-11
minutes: 19
cite: "[[ytb/ai-engineer/transcripts/2026-12-11-ship-more-as-a-team-of-one-with-kiro-crew-doug-clauson-kiro]]"
ideas: ["Your attention is the bottleneck now", "Build the verifier before the agent", "Review findings must prove they matter", "Agents shouldn't grade their own work", "Stop reading diffs; review the decisions", "Make agents subtract after every change", "Keep checking code after it merges"]
---
# A small team reached 3,000 PRs a week by taking people out of the feedback loop, step by step
Doug Clauson, Kiro · 19 min · [▶ watch](https://youtu.be/dhlpFrzDyoU)

**Context:** Many teams bolt AI onto an old process and see 10–20% gains. Clauson is a product manager on Kiro, Amazon's agentic development system, and describes how the open-source Kiro Crew team works.

**Questions**
- Why do teams using AI agents see only small gains?
- How does one developer go from one agent session to fifty?
- How do you stop agent code review from looping forever?
- What checks remain after a PR merges?

**Pitch:** Amazon teams that only shrank code generation gained 10–20%; teams that changed how they worked had a median 4.5x. The Kiro Crew team climbed from one session per person to 50+ in five stages: parallel sessions, memory and schedules on always-on remote machines, an assembly-line pipeline, and finally an orchestrator agent that watches and unsticks the others. Along the way they learned to get confidence from tests, triage review comments into blocking and non-blocking, run six single-vote reviewers across model families, own the review record instead of the code, teach agents to subtract, and keep checking after merge with a release gate and continuous security agents.

## Claims
1. **Bolting AI onto an old process gives small gains; changing the process gives large ones.** Teams shrinking only code generation saw 1.1–1.2x; Amazon Stores teams that changed how they worked had a median 4.5x, some over 10x. [▶ 1:13](https://youtu.be/dhlpFrzDyoU?t=73)
2. **When a person is the feedback loop, the person is the bottleneck.** Each stage that removed the developer from a job (kicking off work, staying online, gluing sessions, unsticking the pipeline) raised sessions per person: 2–3, 10–20, 20–40, then 50+ with an orchestrator agent. [▶ 7:28](https://youtu.be/dhlpFrzDyoU?t=448)
3. **Confidence to ship comes from tests, not from reading code.** You can't read everything, but you can test everything the same way every time; the team spends about 20% of its time on tests. [▶ 11:39](https://youtu.be/dhlpFrzDyoU?t=699)
4. **Review comments must be triaged into blocking and non-blocking.** Fixing every comment produced an endless loop of new findings; only build-breaking issues block, naming nits wait. [▶ 12:39](https://youtu.be/dhlpFrzDyoU?t=759)
5. **Six independent reviewers with one vote each gate the merge.** Two code reviewers from different model families, plus design, first-principles, UX and security reviewers; any red sends the PR to a fix skill. [▶ 13:28](https://youtu.be/dhlpFrzDyoU?t=808)
6. **The team owns the review record, not the code.** They stopped reading code; if the process ran and results are wrong, they fix the review process. [▶ 14:22](https://youtu.be/dhlpFrzDyoU?t=862)
7. **Agents must be taught to subtract, and roadmaps too.** A dedicated role removes code to fight over-engineering; since saying yes is now cheap, the roadmap also says no to protect the product's shape. [▶ 14:22](https://youtu.be/dhlpFrzDyoU?t=862)
8. **Merging is not the last check.** A release gate installs and runs the product and checks core flows; security agents run hourly, daily and always-on as a pen tester. [▶ 15:46](https://youtu.be/dhlpFrzDyoU?t=946)

## Concepts
- **sessions per person**: how many agent sessions one developer can run at once; the team's real metric (#2)
- **Ultra Mode**: Kiro Crew's orchestrator agent that sets goals, starts work, watches and unsticks other agents (#2)
- **review record**: the trace of which review steps ran and what they found (#6)
- **release gate**: a pre-release run that installs the product and exercises its core flows (#8)

## How it works
```
orchestrator ─▶ 50+ agent sessions ─▶ fast gate ─▶ 6 reviewers (1 vote each) ─▶ all green? merge : prepare-PR skill
merged ─▶ release gate (install, run core flows) ─▶ release       security agents: hourly · daily · always-on
```
Trade-off: velocity is mostly tests and small fixes (about 1 in 10 PRs is a feature). Failure mode: the next wall is orchestrators coordinating orchestrators, where guardrails matter more.

## Evidence
- **#1 · study:** Amazon Stores study, median 4.5x normalized velocity against each team's own baseline; some above 10x [▶ 1:13](https://youtu.be/dhlpFrzDyoU?t=73)
- **#2 · own data:** ~16,500 PRs merged since the August 4 launch, over 3,000 in one week, with a small team [▶ 4:52](https://youtu.be/dhlpFrzDyoU?t=292)

## Takeaways
- Agents were fast enough long ago, which means the gains now come from finding where the process makes them wait.
- Track sessions per developer, not PRs, and remove whatever job keeps a person in each loop.
- Move agents to always-on remote machines so schedules run with the laptop lid closed.
- Fix the review process, not the PR, when the record shows a bad result slipped through.
