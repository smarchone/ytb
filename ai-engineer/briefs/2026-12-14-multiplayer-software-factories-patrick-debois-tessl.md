---
type: brief
video: jff02Et8VvA
url: https://youtu.be/jff02Et8VvA
title: "Multiplayer Software Factories — Patrick Debois, Tessl"
speaker: "Patrick Debois, Tessl"
published: 2026-12-14
minutes: 32
cite: "[[ytb/ai-engineer/transcripts/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]"
ideas: ["Give each agent one area to own", "Give each agent a branch of everything", "Green PRs can still break each other", "Let everyone ship through the engineers' factory", "Your attention is the bottleneck now", "Scale the checks to what can't be undone", "A software factory needs its own engineers"]
---
# Once a whole company shares one software factory, coordination becomes the hard part
Patrick Debois, Tessl · 32 min · [▶ watch](https://youtu.be/jff02Et8VvA)

**Context:** Most talk of software factories means one developer running agents on a laptop. Debois, a DevOps veteran now at Tessl, looks at what breaks when a whole company's people and agents share one main branch and one ticket board. It is a survey of what teams are trying, not a finished recipe.

**Questions**
- What breaks when everyone's agents push to the same main branch?
- How do you stop agents from colliding, before and after they write code?
- Which changes still need a person?
- Who looks after the factory itself?

**Pitch:** A factory that works for one developer hits new limits when shared: merge conflicts, agents reversing each other's features, and a slow, costly CI pipeline. Debois treats it as a concurrency problem. Split work by ownership, freeze each agent's view of the world, and test pull requests (PRs) in combination, because two correct changes can be wrong together. On the people side, agents should offer options, checks should follow the cost of failure, and someone must maintain the factory like a platform team.

## Claims
1. **In a shared software factory, CI becomes the bottleneck and a hidden cost.** Each merge forces the other PRs to rebase and retest, so you pay for far more testing on top of the agents. [▶ 3:39](https://youtu.be/jff02Et8VvA?t=219)
2. **Agent work should be split by ownership before it starts.** Teams carve it by directory, file or even function, and each agent claims a task and lists what it will touch. [▶ 5:36](https://youtu.be/jff02Et8VvA?t=336)
3. **Isolating agents takes more than a git worktree.** Test data, context, memory, disk and APIs also change mid-run, so tools now fork the whole environment. [▶ 7:23](https://youtu.be/jff02Et8VvA?t=443)
4. **Two PRs that each pass can still be wrong together.** Merge checks should test whether the combined intent holds; speculative merge queues test combinations of PRs before they land. [▶ 10:14](https://youtu.be/jff02Et8VvA?t=614)
5. **Product people should build through the engineering factory, not around it.** Features they vibe-coded alone had to be redone; the shared factory applies engineering standards from the start. [▶ 14:44](https://youtu.be/jff02Et8VvA?t=884)
6. **Agents should bring people options and summaries, not open questions.** A choice of A, B or C is easier to answer than "what do you want?", and daily summaries per team keep people in the loop. [▶ 16:41](https://youtu.be/jff02Et8VvA?t=1001) [▶ 22:06](https://youtu.be/jff02Et8VvA?t=1326)
7. **Merge checks should follow the cost of failure, not just its likelihood.** Better context and harnesses lower the odds of a mistake; you also need to know the damage and how easily you can roll back. [▶ 18:31](https://youtu.be/jff02Et8VvA?t=1111)
   > "What is the worst thing that can happen?"
8. **A software factory needs its own maintainers.** It creates its own tickets, stale context and runaway agents, so a factory engineer role appears, like a platform team for coding. [▶ 23:01](https://youtu.be/jff02Et8VvA?t=1381)

## Concepts
- **multiplayer factory**: one shared pipeline that engineering, sales, marketing and their agents all send requests to (#1)
- **speculative merge queue**: a queue that tests combinations of waiting PRs in advance, so only conflicting ones need a rebase (#4)
- **agent incident**: a ticket caused by something an agent did, which a person must sort out (#8)

## How it works
```
Slack request ─▶ ticket ─▶ agent claims files ─▶ frozen environment ─▶ PR ─▶ combined-intent check ─▶ merge
risk by folder: docs ─▶ straight to production · middle ─▶ canary · auth ─▶ person
```
Trade-off: more isolation and combined testing means more infrastructure and CI spend. Failure mode: an agent builds on code another agent is changing at the same moment.

## Evidence
- **#8 · own data:** Tessl had five factory tickets filed about the factory itself, with no clear owner [▶ 4:41](https://youtu.be/jff02Et8VvA?t=281)

## Takeaways
- Agents sharing a codebase are a concurrency problem, which means locks, retries, isolation and queues are the tools to borrow.
- Ask "what is the worst that can happen?" before deciding a change can merge unreviewed.
- Use code ownership folders as a first, cheap risk signal.
- Schedule nightly or weekly upkeep of context, skills and coding standards, because commit checks miss slow decay.
