---
type: brief
video: U92J5mCDLMc
url: https://youtu.be/U92J5mCDLMc
title: "40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition"
speaker: "Walden Yan, Cognition"
published: 2026-11-18
minutes: 14
cite: "[[ytb/ai-engineer/transcripts/2026-11-18-40x-more-merged-prs-with-2-7x-the-engineers-walden-yan-cpo-c]]"
ideas: ["Ask agents for proof, not code", "When building is free, judgment is the job", "Build the verifier before the agent", "Let agents improve the factory that runs them", "Give agents jobs, not tasks"]
---
# Giving agents goals and a testable codebase took Cognition to 40 times more merged PRs
Walden Yan, Cognition · 14 min · [▶ watch](https://youtu.be/U92J5mCDLMc)

**Context:** Over a year, Cognition's merged pull requests (PRs) grew 40 times while its engineering team grew 2.7 times. Yan, co-founder and chief product officer, explains what changed in the codebase, the teams and the way agents are used.

**Questions**
- What has to change before agents can handle work from start to finish?
- What do engineers do once any written ticket can go to an agent?
- What is the difference between giving an agent a task and a job?

**Pitch:** Buying a coding agent isn't enough; you have to change how you build. Cognition made every service run on one machine, so agents can test everything themselves and send back video proof. Small pods now own a product area from bug report to testing, because any describable ticket goes to an agent. The next step is to give agents jobs: a measurable goal to pursue for weeks, with people deciding only what matters.

## Claims
1. **Development should be self-driving by default, with people as the escalation.** Agents take a PR from bug report to merge and monitoring, and ask when judgment is needed. [▶ 1:51](https://youtu.be/U92J5mCDLMc?t=111)
2. **Engineers must own outcomes, because any describable ticket can go to an agent.** Pods of two or three handle customer reports, product decisions and testing as well as code. [▶ 1:51](https://youtu.be/U92J5mCDLMc?t=111) [▶ 2:44](https://youtu.be/U92J5mCDLMc?t=164)
3. **Video proof lets engineers skip the IDE.** A bug report forwarded in Slack comes back as a PR plus a recording of the fix, ready to send to the customer. [▶ 3:49](https://youtu.be/U92J5mCDLMc?t=229)
4. **Agents need a codebase they can test entirely on their own.** Every service runs locally with mocked third parties, on machines rebuilt every hour. [▶ 4:37](https://youtu.be/U92J5mCDLMc?t=277)
5. **Agents should tune the software factory too.** With every run tracked in the cloud, an agent looks for wasted time and tokens and posts ideas daily. [▶ 6:21](https://youtu.be/U92J5mCDLMc?t=381)
6. **Give agents jobs, not tasks.** Set a measurable goal, and let the agent add the monitoring, plan the work and report progress over days or weeks. [▶ 8:00](https://youtu.be/U92J5mCDLMc?t=480) [▶ 8:52](https://youtu.be/U92J5mCDLMc?t=532)

## Concepts
- **self-driving PR**: a change an agent takes from report to merge without a person (#1)
- **pod**: two or three engineers who own a product area end to end (#2)
- **job**: a lasting goal with a number attached, rather than a single piece of work (#6)

## How it works
```
Slack bug report ─▶ agent on a fresh machine (all services local) ─▶ PR + video ─▶ merge ─▶ monitoring
goal + metric ─▶ agent plans, ships, measures, repeats ─▶ person decides on escalations
```
Trade-off: making every service run locally was a large migration. Failure mode: engineers who only pass tickets to an agent add little.

## Evidence
- **#1 · own data:** 40 times more merged PRs in a year with 2.7 times the engineers [▶ 0:12](https://youtu.be/U92J5mCDLMc?t=12)
- **#6 · own data:** given a set of new Nvidia GPUs and a throughput goal, an agent found eight or nine improvements in about a week, taking them from slower than the previous generation to clearly faster [▶ 10:40](https://youtu.be/U92J5mCDLMc?t=640)
- **#6 · own data:** an agent told to keep an Android app level with the iOS one built a working app in 44 days, merging 40–50 PRs on some days with no human messages; it had not shipped yet [▶ 12:26](https://youtu.be/U92J5mCDLMc?t=746)

## Takeaways
- If you can measure it, an agent can work on it, which means finding the right number becomes the engineer's job.
- Mock your outside services so agents can test without touching anything live.
- Replace one recurring request to an agent with a standing goal and a weekly report.
