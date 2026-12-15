---
type: brief
video: 0LeT996Hz3E
url: https://youtu.be/0LeT996Hz3E
title: "Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp"
speaker: "Zach Lloyd, Warp"
published: 2026-11-20
minutes: 18
cite: "[[ytb/ai-engineer/transcripts/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]"
ideas: ["One company agent beats personal setups", "Let agents improve the factory that runs them", "Public benchmarks can't pick your model", "A software factory needs its own engineers"]
---
# Coding agents improve steadily once the setup that runs them is code you can measure
Zach Lloyd, Warp · 18 min · [▶ watch](https://youtu.be/0LeT996Hz3E)

**Context:** Most developers still prompt coding agents one at a time on their own laptops. Lloyd, founder of Warp and a former Google Docs engineering lead, builds a platform for company software factories.

**Questions**
- Why don't local coding agents scale to a whole company?
- What makes something a software factory rather than a pile of automations?
- How can a factory improve itself?
- How do I know which model or skill is best for us?

**Pitch:** Local, hand-prompted agents are capped by human time and leave cost and security hard to control. Lloyd defines a software factory as cloud agents described entirely in code, recorded on every run and improved in a loop. Evals score finished sessions; agents read the scores and propose changes to the factory as pull requests. Benchmarks built from your own past tasks then settle which model, skill or setup works best.

## Claims
1. **Local agents prompted by hand don't scale.** Throughput is capped by human time, and everyone picking their own models and skills makes cost, security and governance hard to manage. [▶ 1:52](https://youtu.be/0LeT996Hz3E?t=112)
2. **A software factory should be defined in code.** Triggers, workflow, tools and policies live in files, so you can branch, test and roll back the factory itself. [▶ 3:38](https://youtu.be/0LeT996Hz3E?t=218)
3. **Every agent run should be recorded and scored.** Conversations and artifacts are the raw material for improvement; without them you are running on vibes. [▶ 8:41](https://youtu.be/0LeT996Hz3E?t=521) [▶ 12:52](https://youtu.be/0LeT996Hz3E?t=772)
4. **Agents can improve the factory that runs them.** They look for patterns in failed or low-scoring runs and open a pull request against the factory's definition. [▶ 14:44](https://youtu.be/0LeT996Hz3E?t=884)
5. **Only a benchmark on your own data shows which setup is best.** Replay real past tasks against different models, harnesses or skills, and compare cost with quality. [▶ 15:51](https://youtu.be/0LeT996Hz3E?t=951)
6. **Improving the factory is the new engineering skill.** Evals, benchmarks and A/B tests join debuggers and profilers as tools engineers must master. [▶ 6:37](https://youtu.be/0LeT996Hz3E?t=397)

## Concepts
- **factory as code**: the whole agent setup written in declarative files, like Terraform for cloud servers (#2)
- **online eval**: an automatic score given to real agent sessions as they run (#3)

## How it works
```
issue or signal ─▶ agents in sandboxes ─▶ PR, with every run recorded
recorded runs ─▶ online evals ─▶ agent finds a pattern ─▶ PR to the factory's code
```
Trade-off: central recording and evals must be built before the gains arrive. Failure mode: changing models or skills on vibes, with no baseline.

## Evidence
- **#3 · demo:** one of Warp's evals flags redundant tests, a common habit of coding agents [▶ 13:52](https://youtu.be/0LeT996Hz3E?t=832)

## Takeaways
- A factory in code can be changed by agents, which means it can improve the same way the product does.
- Start recording agent sessions centrally before you need the data.
- Test removing a skill as well as adding one.
