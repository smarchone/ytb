---
type: brief
video: -NFMsM2y0Vk
url: https://youtu.be/-NFMsM2y0Vk
title: "12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory"
speaker: "Dex Horthy, Factory"
published: 2026-11-23
minutes: 20
cite: "[[ytb/ai-engineer/transcripts/2026-11-23-12-rules-for-a-software-factory-that-doesn-t-ship-slop-dex-h]]"
ideas: ["Build the verifier before the agent", "Stop reading diffs; review the decisions"]
---
# A software factory is old engineering with an agent in the build step, and it still needs human review to avoid slop
Dex Horthy, Factory · 20 min · [▶ watch](https://youtu.be/-NFMsM2y0Vk)

**Context:** Software factories, where agents build features end to end, were last summer's hype, and unreviewed agent PRs are piling up. Horthy, ex-CEO of HumanLayer and now at Factory, brings benchmark data to his earlier hunch that someone still has to read the code.

**Questions**
- What actually makes a software factory, and how much of it is new?
- Can agents keep a codebase healthy over months without humans?
- How much planning is worth it before letting an agent build?
- What is slop, and why does reviewing still matter?

**Pitch:** A software factory is the pre-AI pipeline (tracker, build, tests, review, CI, rollout,
monitoring) with "an agent builds it" swapped into the build step. Horthy organizes it around
forward pressure, which starts work automatically, and back pressure, which lets agents climb toward
quality without a human: agent review, testing, lint rules, CI. The weak spot is maintenance:
on Slop Code Bench, which grows a codebase feature by feature, the best model scores about 16%, and
newer models write more of the flagged patterns. So he plans in proportion to how costly a change
would be later, and launches an Anti-Slop Manifesto arguing that people still own and review what they ship.

## Claims
1. **Software factories are just good engineering.** The tracker, tests, CI, canaries and monitoring predate AI; only the builder changes, and verification is the part no vendor can sell you. [▶ 2:11](https://youtu.be/-NFMsM2y0Vk?t=131)
2. **A factory runs on forward pressure and back pressure.** Forward pressure routes requests and incidents straight to agents; back pressure lets agents fix the low-hanging problems before a human looks. [▶ 4:06](https://youtu.be/-NFMsM2y0Vk?t=246)
3. **Unattended models don't maintain codebase quality over time.** Agents solve one-off problems well but don't refactor bad abstractions as features accumulate. [▶ 7:06](https://youtu.be/-NFMsM2y0Vk?t=426)
4. **Planning effort should follow expected pain.** How likely a decision is to change, times how hard it is to change: argue about database schemas, not button colors. [▶ 10:15](https://youtu.be/-NFMsM2y0Vk?t=615)
5. **Agents need tools to check their own work.** Visual mockups for alignment, browsers and screenshots for testing, lint rules against slop, feature flags to try ideas. [▶ 11:31](https://youtu.be/-NFMsM2y0Vk?t=691)
6. **A unified forge keeps decisions next to code.** Designs and decisions scattered across chat and docs should sit with the code so the why survives. [▶ 12:25](https://youtu.be/-NFMsM2y0Vk?t=745)
7. **Slop is asymmetric and compounding.** Producing a thousand-line PR costs almost nothing while reviewing it costs the same as ever, and the next agent copies what slop it reads. [▶ 15:08](https://youtu.be/-NFMsM2y0Vk?t=908)
   > "Slop is when we put less effort into producing something than we ask the consumer on the other end to spend understanding it."
8. **Reviewing something will always have alpha.** Agent reviewers and linters help but aren't sufficient; what gets reviewed depends on the stakes. [▶ 17:40](https://youtu.be/-NFMsM2y0Vk?t=1060)
   > "If you bring nothing to the table, no thinking, then you're just going to get the same AI output as everybody else."

## Concepts
- **software factory**: the standard delivery pipeline with an agent doing the build (#1)
- **forward pressure**: whatever starts work automatically, like feature requests or 3 a.m. incidents (#2)
- **back pressure**: automated review, tests, linters and verifiers that raise quality before a human sees it (#2, #5)
- **Slop Code Bench**: a benchmark that has models extend a codebase over checkpoints and scores both correctness and code quality (#3)
- **expected pain**: chance a decision changes times cost of changing it, used to size planning (#4)
- **unified forge**: one place for code plus the designs and decisions behind it (#6)
- **slop**: output that costs its reader more to understand than it cost to make (#7)

## How it works
```
requests, incidents ─▶ forward pressure ─▶ agent builds ─▶ back pressure (agent review, tests, lint, CI)
  ─▶ human review (scaled to stakes) ─▶ flags, canaries ─▶ users ─▶ new requests, incidents
```
Trade-off: more planning costs hours up front but cuts rework on hard-to-change parts. Failure mode: hands-off feature pushing lets slop accumulate, and later agents copy it.

## Evidence
- **#3 · benchmark:** Slop Code Bench is far from saturated: the best model scores about 16.3%, GPT-5.5 about 15% [▶ 1:22](https://youtu.be/-NFMsM2y0Vk?t=82)
- **#3 · benchmark:** about 200 code-quality rules; patterns flagged as poor are more common in today's models than in models from six months ago, e.g. Python 2-style `%s` formatting instead of f-strings [▶ 7:57](https://youtu.be/-NFMsM2y0Vk?t=477)
- **#8 · study:** an industry study finds about 30% of PRs merge without review, with more incidents per PR and more bugs per developer [▶ 1:22](https://youtu.be/-NFMsM2y0Vk?t=82)

## Takeaways
- A software factory isn't a new invention, which means the old disciplines of planning, testing and review are its parts list.
- Newer models write more slop patterns, not fewer, which means codebase quality won't improve on its own as models get better.
- Route feature requests and incidents to agents, and give them review, tests and linters to iterate against before a human looks.
- Spend planning time on decisions that are expensive to change, like schemas, and prompt loosely for the rest.
- Add slop-specific lint rules for your language so agents get pushed back without a human in the loop.
- Review some subset of agent output, chosen by the stakes, and push back kindly when someone sends you slop.
