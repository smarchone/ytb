---
type: brief
video: L7hEflQAQeg
url: https://youtu.be/L7hEflQAQeg
title: "Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath"
speaker: "Chibi Vikram, Kevin Bernstein, UiPath"
published: 2026-12-02
minutes: 16
cite: "[[ytb/ai-engineer/transcripts/2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst]]"
ideas: ["Fix the harness before touching the weights", "Most agent steps don't need a frontier model"]
---
# Most automation steps need fast, focused decision models—not a general-purpose LLM
Chibi Vikram, Kevin Bernstein, UiPath · 16 min · [▶ watch](https://youtu.be/L7hEflQAQeg)

**Context:** Teams jumped from rigid if-else automations straight to full LLM agents for every step, and paid for it in latency and cost. UiPath builds the step in between.

**Questions**
- Which steps actually need a reasoning agent?
- Can a small model match an LLM's accuracy, and how?
- How do you keep the LLM out of production?

**Pitch:** Teams jumped from rigid if-else RPA workflows straight to handing entire tasks to general-purpose LLM agents, paying heavily in latency and cost. Vikram and Bernstein argue that enterprise automations should insert a fast, parallel decision model (Jev) between deterministic steps and deep reasoning agents, reserving expensive "System 2" agents only for steps that need multi-tool investigation. Using evaluation-driven hill climbing, UiPath discovered call patterns like Tournament reranking and offline category distillation that let Jev match LLM quality at a fraction of the cost and latency. In production workflows, this yields order-of-magnitude speedups and can remove the LLM from the runtime path altogether.

## Claims
1. **Automations should place fast decision models between deterministic code and full agents.** Handing every step to a general-purpose LLM wastes compute when most cognitive branches only need quick, parallel judgment. [▶ 1:46](https://youtu.be/L7hEflQAQeg?t=106)
2. **Combine System 1 decision checks with System 2 investigative agents in one orchestrated flow.** Fast System 1 checks screen high-volume events in parallel and decide whether enough evidence exists before invoking a slower, tool-calling System 2 agent. [▶ 3:13](https://youtu.be/L7hEflQAQeg?t=193)
3. **Evaluation-driven hill climbing can discover call architectures that extract LLM-level accuracy from smaller models.** Letting a search harness iterate overnight against strong reranking evals uncovered strategies a human wouldn't guess from a single API call. [▶ 8:29](https://youtu.be/L7hEflQAQeg?t=509)
4. **Tournament reranking beats direct per-chunk scoring by running parallel knockout rounds.** Grouping chunks into cohorts and promoting winners across rounds with thousands of parallel Jev calls outperforms naive scoring while staying under a second. [▶ 10:15](https://youtu.be/L7hEflQAQeg?t=615)
   > "It might look less intelligent on its own, but with these strategies and patterns, we can get more intelligent with even the current Jev model that we have"
5. **Use a frontier LLM offline to refine classification buckets, then remove the LLM from production.** Iterating LLM-proposed categories against Jev classifications over millions of emails distills the intelligence into the taxonomy so live routing runs on Jev alone. [▶ 13:08](https://youtu.be/L7hEflQAQeg?t=788)

## Concepts
- **System 1 vs. System 2 agents**: fast, parallel decision checks (Jev) for routine judgments versus methodical, tool-calling agents for deeper investigation (#2)
- **hill-climbing harness**: an automated loop that searches over API call strategies against an evaluation benchmark until a target score is reached (#3)
- **Tournament reranking**: a knockout bracket where parallel Jev calls compare cohorts of RAG chunks and promote winners across rounds (#4)

## How it works
```
event ─▶ deterministic steps + System 1 (Jev) parallel checks ─▶ enough evidence?
  no  ─▶ System 2 agent (tools, bank APIs) ─▶ re-check with Jev ┘
  yes ─▶ grading model ─▶ human review / automated action
```
Trade-off: requires strong eval sets to discover and validate small-model call patterns. Failure mode: naive single-shot calls to a smaller model underperform until wrapped in the right architecture.

## Evidence
- **#2 · demo:** Live Maestro Flow fraud demo screens 60 credit card transactions with Jev in fractions of a second, escalates a $48,000 flag to a System 2 agent that queries a bank API, and scores fraud at 4.97/5 [▶ 4:57](https://youtu.be/L7hEflQAQeg?t=297)
- **#2 · own data:** Customers replacing typical LLM workflow calls with Jev see ~50x higher speed at 7.1x lower cost [▶ 6:45](https://youtu.be/L7hEflQAQeg?t=405)
- **#3 · benchmark:** A 14-hour hill-climbing run on UiPath's reranking eval set lifted Jev from 0.866 (naive scoring) to 0.889 using Tournament reranking [▶ 9:21](https://youtu.be/L7hEflQAQeg?t=561)
- **#4 · benchmark:** Tournament reranking completes thousands of parallel Jev calls in under 1 second, delivering a 15x speedup on live indexes [▶ 10:15](https://youtu.be/L7hEflQAQeg?t=615)

## Takeaways
- A smaller model's raw single-call accuracy is a floor, not a ceiling, **which** means architecture search over fast parallel calls can close the gap to frontier LLMs.
- Offline LLMs can compile their judgment into a fixed taxonomy, **which** eliminates expensive LLM inference from high-volume live routing.
- **Gate** expensive System 2 agents behind a fast System 1 sufficiency check so deep reasoning only runs when evidence is missing.
