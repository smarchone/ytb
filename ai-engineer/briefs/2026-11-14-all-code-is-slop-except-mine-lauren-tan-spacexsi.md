---
type: brief
video: O_zcc6Xl12g
url: https://youtu.be/O_zcc6Xl12g
title: "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI"
speaker: "Lauren Tan, SpaceXSI"
published: 2026-11-14
minutes: 18
cite: "[[ytb/ai-engineer/transcripts/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]"
ideas: ["If it must always happen, don't prompt it", "Agents copy whatever your codebase shows them", "Build the verifier before the agent", "Stop reading diffs; review the decisions", "Keep checking code after it merges"]
---
# A strict, clean codebase let one team merge 11,000 agent pull requests with few reverts
Lauren Tan, SpaceXSI · 18 min · [▶ watch](https://youtu.be/O_zcc6Xl12g)

**Context:** Agents make it easy to produce huge amounts of code and hard to trust it. Tan, who works on Grok Bot at SpaceXSI, spent six months making the codebase safe enough for agents to merge most of their own work.

**Questions**
- How do I trust code that nobody reads line by line?
- What should I do each time I correct an agent?
- What should be in place before I build a software factory?

**Pitch:** Agents copy what they see, so a messy codebase spreads its own mess. Tan's answer is to turn each correction into a rule the code enforces, design the structure so wrong choices aren't possible, and spend heavily on checking. Written instructions come last. With those foundations, review shrinks to looking at videos, screenshots and diagrams, and the team ships thousands of pull requests (PRs) while the app gets faster.

## Claims
1. **Every correction to an agent should become a check in the code.** Lint rules and better design remove a problem for good; another line of instructions doesn't. [▶ 2:32](https://youtu.be/O_zcc6Xl12g?t=152) [▶ 9:23](https://youtu.be/O_zcc6Xl12g?t=563)
2. **Agents spread whatever patterns the codebase already has.** Workarounds and old code look like the house style, so clean them up before they multiply. [▶ 4:18](https://youtu.be/O_zcc6Xl12g?t=258)
3. **Comments give agents an excuse for quick fixes.** They used them to justify workarounds and the next agent believed them, so Grok Bot bans 99% of comments. [▶ 6:56](https://youtu.be/O_zcc6Xl12g?t=416) [▶ 7:44](https://youtu.be/O_zcc6Xl12g?t=464)
4. **Folder structure can prevent mistakes.** Code for the app's two processes lives in separate folders, and imports between them are blocked automatically. [▶ 6:02](https://youtu.be/O_zcc6Xl12g?t=362)
5. **Most agent spending should go to verification.** Agents make thorough testing and even mathematical proof affordable. [▶ 12:05](https://youtu.be/O_zcc6Xl12g?t=725)
6. **Review can shrink to the evidence.** People look at videos, screenshots and diagrams, and agents merge most of their own PRs. [▶ 9:23](https://youtu.be/O_zcc6Xl12g?t=563)
7. **Automating a sloppy process only makes more slop.** Fix the codebase and the checks first, then build the factory. [▶ 14:51](https://youtu.be/O_zcc6Xl12g?t=891)

## Concepts
- **lint rule**: an automatic check that rejects a banned code pattern (#1)
- **feature map**: a list of the app's features as users see them, so agents know where to look (#5)
- **formal verification**: proving with math that a design or algorithm always holds (#5)

## How it works
```
code design + lint rules ─▶ tests and types ─▶ runtime + formal checks ─▶ a little written guidance
agent PR ─▶ evidence (video, diagrams) ─▶ merge ─▶ agents stress-test each release ─▶ fix PRs
```
Trade-off: about six months of groundwork came first. Failure mode: one tolerated workaround gets copied everywhere.

## Evidence
- **#6 · own data:** 11,000 PRs shipped in a month with about 0.5% reverted, and 227 contributors in October [▶ 13:45](https://youtu.be/O_zcc6Xl12g?t=825)
- **#1 · own data:** banning React's misused useEffect in product code removed that whole class of bug from review [▶ 5:08](https://youtu.be/O_zcc6Xl12g?t=308)
- **#7 · demo:** each new Grok Bot release sets off agents that use the whole app, find bugs, and open and merge the fixes [▶ 15:49](https://youtu.be/O_zcc6Xl12g?t=949)
- **#3 · own data:** in Cursor's app, quick-fix timers justified by comments spread until performance suffered [▶ 7:44](https://youtu.be/O_zcc6Xl12g?t=464)

## Takeaways
- Your codebase is the agent's biggest prompt, which means cleaning it up improves every future change.
- Write error messages that tell the agent how to fix the cause.
- Put written rules last, for things that need judgment.
