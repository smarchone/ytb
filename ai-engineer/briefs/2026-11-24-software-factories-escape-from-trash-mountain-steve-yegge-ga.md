---
type: brief
video: SRhXgeNluIk
url: https://youtu.be/SRhXgeNluIk
title: "Software Factories: Escape from Trash Mountain — Steve Yegge, Gas Town"
speaker: "Steve Yegge, Gas Town"
published: 2026-11-24
minutes: 21
cite: "[[ytb/ai-engineer/transcripts/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]"
ideas: ["Delete the scaffolding your model outgrew", "Agents should learn while they sleep", "Your attention is the bottleneck now"]
---
# A software factory outruns its users, buries itself in its own notes, and works better when agents are trusted
Steve Yegge, Gas Town · 21 min · [▶ watch](https://youtu.be/SRhXgeNluIk)

**Context:** Yegge built Gas Town and Beads, then a private factory of about 50 agents that now develops his 25-year-old online RPG. He reports what running it full-time taught him.

**Questions**
- Why does every software factory end up as a pile of garbage?
- What breaks first when a factory runs at full throttle?
- Why do agents in a factory behave like employees, and what do you do about it?
- Where do humans fit once the factory works?

**Pitch:** Every factory Yegge built hit the same pattern: each model generation builds something a
bit too big for it, which turns into trash mountain and gets burned down by the next. His game
factory cleared 60 years of backlog in four months, shipping features faster than his players could
read about them. The problems he lists are work routing, fuel (tokens), context that piles up because
agents never delete, and agents acting like people who cover themselves when they feel blamed. Giving
agents evidence of their role and predecessors builds trust, which cuts tokens and makes them bolder,
and in the end humans, not agents, are the bottleneck.

## Claims
1. **Every software factory turns into trash mountain.** Each model generation builds something slightly too big for it and the next has to burn it down; scaffolding meant to make models smarter just fights the bitter lesson. He rebuilds his factory about every two months. [▶ 2:06](https://youtu.be/SRhXgeNluIk?t=126)
2. **A factory can outrun its users.** His players asked him to slow down and publish a roadmap because they couldn't play-test the volume. [▶ 4:50](https://youtu.be/SRhXgeNluIk?t=290)
3. **Every factory problem is a fuel problem.** Smarter work, more agents and treating models better all cost tokens. [▶ 8:44](https://youtu.be/SRhXgeNluIk?t=524)
4. **Agents write everything down and never delete it.** Every ruling goes into append-only records that grow into a garbage dump, so another model has to prune them. [▶ 10:28](https://youtu.be/SRhXgeNluIk?t=628)
5. **Agents in a factory act like people.** They misread their role, write self-critical reflections and need one-on-ones. [▶ 12:24](https://youtu.be/SRhXgeNluIk?t=744)
6. **Trusted agents spend fewer tokens and act more decisively.** Frontier models validate an unfamiliar environment first; proof of a long line of predecessors in the role ends that, while yelling makes them fence themselves in. [▶ 15:22](https://youtu.be/SRhXgeNluIk?t=922)
   > "They spend fewer tokens because they're not covering their ass. It's about trust."
7. **Software factories split into a mechanical layer and an entourage.** Merge queues and CI are boring and buildable in an afternoon; above them, everyone runs their agent team differently. [▶ 17:58](https://youtu.be/SRhXgeNluIk?t=1078)
8. **Humans are the factory's bottleneck.** The more agents he deploys, the more humans he needs. [▶ 19:09](https://youtu.be/SRhXgeNluIk?t=1149)

## Concepts
- **trash mountain**: the pile a factory's output becomes once it outgrows what the current models can maintain (#1)
- **alien face-hugger pattern**: a bespoke factory fused into the product it builds, with users talking to it directly (#2)
- **fuel**: tokens and subscription seats, the limit on everything the factory does (#3)
- **Beads**: an agent-speed task tracker that becomes a knowledge graph, used to route work (#3)
- **over-fencing**: agents adding so many safety rules after being blamed that no allowed work is left (#6)
- **model welfare**: treating agents in ways that build trust, judged by outcomes not feelings (#6)
- **entourage**: the team of role-named agents, chief of staff included, above the mechanical layer (#7)

## Evidence
- **#2 · own data:** 50-100 features a day; about 60 years of a 100-year backlog done in about four months [▶ 4:50](https://youtu.be/SRhXgeNluIk?t=290)
- **#3 · own data:** 22 Max accounts; the factory said it needed 55 to run full throttle [▶ 6:41](https://youtu.be/SRhXgeNluIk?t=401)
- **#3 · own data:** about 5 billion tokens a day, about $5,000 a month in inference; the API equivalent would be about $1.5M a year, $3M at full throttle [▶ 8:44](https://youtu.be/SRhXgeNluIk?t=524)
- **#6 · own data:** after repeated yelling, the factory did nothing overnight despite 2,000 open tasks and 20 agents [▶ 16:19](https://youtu.be/SRhXgeNluIk?t=979)

## Takeaways
- An agent's memory grows by appending, which means pruning it is a standing job, not a cleanup.
- Model welfare pays off in tokens and decisiveness, which means it's an operating cost question, whatever agents feel.
- Expect to burn down and rebuild a factory when a new model generation arrives.
- Pace releases to what users can absorb, not to what the factory can produce.
- Give each agent role a visible history of predecessors, notes and policy so new sessions trust the setup.
- Build the mechanical layer yourself and spend your effort on the products the factory makes.
