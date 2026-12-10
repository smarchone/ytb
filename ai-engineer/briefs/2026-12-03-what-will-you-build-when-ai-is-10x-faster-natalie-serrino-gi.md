---
type: brief
video: 5cLSqc4i3WY
url: https://youtu.be/5cLSqc4i3WY
title: "What Will You Build When AI Is 10x Faster? — Natalie Serrino, Gimlet Labs"
speaker: "Natalie Serrino, Gimlet Labs"
published: 2026-12-03
minutes: 18
cite: "[[ytb/ai-engineer/transcripts/2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi]]"
ideas: ["10x faster isn't a speedup, it's a new product"]
---
# Ten-times faster inference unlocks inline agents and shifts the bottleneck to tool calls
Natalie Serrino, Gimlet Labs · 18 min · [▶ watch](https://youtu.be/5cLSqc4i3WY)

**Context:** Coding agents take one to two minutes per turn, which breaks flow even when they win end to end. Serrino works on faster inference at Gimlet Labs.

**Questions**
- Is agent latency just a comfort problem?
- Why can't you have both fast tokens and many tokens?
- What becomes possible at 10x speed?

**Pitch:** Coding agents routinely take one to two minutes per turn, breaking developer flow and forcing context switches even though they beat manual work end to end. Serrino argues that inference latency is not merely a comfort metric: just as sub-second web latency reshaped internet products, 10x faster tokens unlock entirely new real-time, in-path agent applications. Because fast tokens and high token volume trade off under fixed power budgets, she splits models across heterogeneous accelerators (such as GPUs and SRAM-centric chips) to push the latency-throughput frontier up and to the right. Once inference accelerates, tool calls become the dominant delay, and agents move from after-the-fact async monitors to inline defenders that block attacks in the live request path.

## Claims
1. **Current coding agent latency breaks human flow.** People begin context-switching after 10 seconds of waiting, whereas the median coding agent turn takes 63 seconds. [▶ 5:25](https://youtu.be/5cLSqc4i3WY?t=325)
2. **Small latency increases cause lasting drops in user engagement.** Web-era experiments at Amazon, Google, Yahoo, and Bing showed that adding even 100 milliseconds reduced usage and revenue, and affected users returned less often even after the delay was removed. [▶ 4:33](https://youtu.be/5cLSqc4i3WY?t=273)
3. **Token speed and token throughput are fundamentally at odds.** Generating faster tokens consumes more energy per token, creating a Pareto frontier under a fixed power footprint. [▶ 5:25](https://youtu.be/5cLSqc4i3WY?t=325)
4. **Heterogeneous inference shifts the latency-throughput Pareto frontier.** Splitting a model across different accelerator classes—such as GPUs paired with SRAM-centric chips—produces faster and more tokens for the same power budget despite network overhead. [▶ 8:04](https://youtu.be/5cLSqc4i3WY?t=484)
5. **Ten-times faster inference makes tool calls the next bottleneck.** In an agent turn where inference takes 80% of the time and tool calls take 18%, accelerating inference 10x leaves tool calls at 67% of total latency. [▶ 10:52](https://youtu.be/5cLSqc4i3WY?t=652)
6. **Ultra-fast inference moves agents from async monitoring into the live request path.** An inline security agent can block an unfamiliar exploit before it lands instead of detecting the breach after the app is already compromised. [▶ 14:00](https://youtu.be/5cLSqc4i3WY?t=840)
   > "We're all thinking about how to use them in an async way, but we should think about how to use them in online ways as well."

## Concepts
- **Pareto frontier**: the trade-off curve between tokens per second per user (speed) and total tokens produced per unit of power (throughput) (#3, #4)
- **heterogeneous inference**: splitting a single model's execution across multiple accelerator types matched to each workload phase (#4)
- **online agent**: an agent placed directly in the synchronous request path rather than running asynchronously on logs (#6)

## How it works
```
model workload ─▶ split across accelerators (GPU + SRAM-centric) ─▶ 10x faster tokens
telemetry + verifiable outputs ─▶ recursive self-optimization loop ─▶ full-stack kernel & tool speedup
```
Trade-off: splitting models across chip types adds network overhead that must be outweighed by per-stage hardware gains. Failure mode: optimizing inference alone without optimizing tool calls leaves 67% of turn latency untouched.

## Evidence
- **#1 · own data:** A Figma slide-editing agent turn took ~2 minutes (80% inference, 18% tool calls); June industry data puts the median coding agent turn at 63 seconds [▶ 1:57](https://youtu.be/5cLSqc4i3WY?t=117)
- **#4 · demo:** Side-by-side Snake coding demo finished noticeably faster on heterogeneous inference than on traditional homogeneous GPU inference [▶ 9:55](https://youtu.be/5cLSqc4i3WY?t=595)
- **#6 · demo:** Against a real `node-tar` file-overwrite exploit, an async defender detected the attack only after site takeover, while an ultra-fast inline defender blocked the upload live [▶ 14:00](https://youtu.be/5cLSqc4i3WY?t=840)

## Takeaways
- Latency determines product category rather than just user comfort, **which** means 10x faster inference unlocks synchronous, in-path agent architectures that async designs cannot replicate.
- Accelerating inference exposes tool-call latency immediately, **which** means end-to-end agent speed requires optimizing the full stack from kernels to tool execution.
- **Design** upcoming agent workflows for sub-second response times now, rather than assuming agents must remain background batch workers.
