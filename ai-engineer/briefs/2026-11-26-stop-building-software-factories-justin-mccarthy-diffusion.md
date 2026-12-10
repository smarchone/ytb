---
type: brief
video: 1S4hx3wgvBE
url: https://youtu.be/1S4hx3wgvBE
title: "Stop Building Software Factories — Justin McCarthy, Diffusion"
speaker: "Justin McCarthy, Diffusion"
published: 2026-11-26
minutes: 18
cite: "[[ytb/ai-engineer/transcripts/2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion]]"
ideas: ["Delete the scaffolding your model outgrew", "When building is free, judgment is the job", "Point software factories at products you already have"]
---
# Point software factories at the brownfield customers already pay for, and put engineers on building demand
Justin McCarthy, Diffusion · 18 min · [▶ watch](https://youtu.be/1S4hx3wgvBE)

**Context:** Looping agents into "software factories" now mostly works, and many teams are building them. McCarthy, founder and CEO of Diffusion, built one starting on the Claude 4 models and argues most teams are pointing them at the wrong work.

**Questions**
- Should new product ideas go through a software factory?
- What should a factory work on, and what should it be told to do?
- How much effort does a factory take, and does it get harder to maintain?
- If code is abundant, what is the engineer's job?

**Pitch:** Software factories (agents in feedback loops producing code) now work, but most new ideas don't yet know what they want, so industrializing them wastes time and tokens. McCarthy argues for brownfield factories instead: take the product customers already pay for, write its guarantees down as promises, and run continuous 24/7 loops that keep them while making the system faster, cheaper and safer. These factories simplify with each model release, and one takes about a week to stand up. With code now in glut, engineers' real job is a demand factory: agents that ask the market better questions, synthesize answers and run pricing experiments so that the company fills its brand envelope with new products customers will buy.

## Claims
1. **New ideas shouldn't go through a software factory.** When you don't yet know what you want, industrializing it gets the wrong thing, takes too long or costs too much. [▶ 2:22](https://youtu.be/1S4hx3wgvBE?t=142)
2. **Brownfield code is the right input for a factory because customers already define it.** Usage, feedback and support tickets supply everything needed to loop the system, and backlogs and tech debt can now be rewritten away. [▶ 3:22](https://youtu.be/1S4hx3wgvBE?t=202)
3. **Product guarantees written as promises can be kept by feedback loops.** A feature, a price or a security property is a promise you rarely want to regress; like an amplifier, a loop without a feedback leg only amplifies noise. [▶ 4:54](https://youtu.be/1S4hx3wgvBE?t=294)
4. **A brownfield factory should run continuously in the background.** Commits no longer need a daily or weekly rhythm; worries about speed or security apply around the clock. [▶ 6:40](https://youtu.be/1S4hx3wgvBE?t=400)
5. **Software factories simplify with every model release.** On the Claude 4 models they needed a hand-built Rube Goldberg contraption and huge token spend; now skills get shorter and harnesses more general. [▶ 8:44](https://youtu.be/1S4hx3wgvBE?t=524)
6. **"The same, but faster, cheaper, safer" is the right instruction for a brownfield factory.** Nobody debates those gains at Pareto equilibrium, "better" needs taste and belongs in discovery, and standing one up takes about a week. [▶ 10:39](https://youtu.be/1S4hx3wgvBE?t=639)
7. **Engineers should build a demand factory, because customers wanted margin and growth, not more software.** Working code is now in glut; agents can prioritize questions to the market, synthesize and re-rank answers overnight, and allocate limited experiments such as price-elasticity tests. [▶ 13:19](https://youtu.be/1S4hx3wgvBE?t=799)
8. **Growth means filling the brand envelope.** Find the plausible extensions of what you can promise (an energy drink, not motor oil), then more SKUs, product lines and share of wallet. [▶ 15:12](https://youtu.be/1S4hx3wgvBE?t=912)

## Concepts
- **software factory**: agents in continuous loops that turn intent into shipped code (#1, #5)
- **greenfield vs brownfield**: new territory where fit is still being discovered vs an existing product customers pay for (#1, #2)
- **promise**: any guarantee the product makes (feature, cost, price, security) that a loop keeps from regressing (#3)
- **demand factory**: the market-facing counterpart that generates and measures demand for what the software factory can produce (#7)
- **brand envelope**: the widest set of things the market would accept from your brand (#8)

## How it works
```
existing product ─▶ promises (features, cost, security) ─▶ agent loops 24/7: same, but faster/cheaper/safer
usage + support tickets ─▶ feedback leg ─▶ loop input
```
Trade-off: it keeps existing promises but can't make the product better or build a moat. Failure mode: without the feedback leg it amplifies noise.

## Evidence
- **#5 · demo:** SpaceX's Raptor 2 matched Raptor 1's envelope with fewer parts and higher performance, as an analogy for factories across model versions [▶ 8:44](https://youtu.be/1S4hx3wgvBE?t=524)

## Takeaways
- Most of the time you don't know what you want yet, which means a factory belongs on what already works, not on discovery.
- Factories get simpler with each model, which means getting one barely working now is enough.
- Stand up a brownfield factory on your existing commitments; it takes about a week.
- Write down your product's promises before looping on them.
- Tell the factory "same, but faster, cheaper, safer" and keep "better" for human judgment.
- Push your organization on demand yourself rather than waiting for sales and marketing.
- Find your brand's "energy drink" and start selling it now.
