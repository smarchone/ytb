---
type: brief
video: u-Gy1PQ4dYw
url: https://youtu.be/u-Gy1PQ4dYw
title: "Inference Engineering for Coding Agents — Philip Kiely, Baseten"
speaker: "Philip Kiely, Baseten"
published: 2026-12-06
minutes: 25
cite: "[[ytb/ai-engineer/transcripts/2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten]]"
ideas: ["Fix the harness before touching the weights", "Most agent steps don't need a frontier model", "Cheap tokens can still make an expensive agent", "Kernel wins rarely survive production"]
---
# Inference engineering for coding agents starts with model routing and cache affinity, not isolated kernels
Philip Kiely, Baseten · 25 min · [▶ watch](https://youtu.be/u-Gy1PQ4dYw)

**Context:** Teams chase GPU kernel speedups for coding agents and miss bigger wins higher up, or find a faster kernel doesn't speed up serving. Kiely works on inference at Baseten.

**Questions**
- Where are the biggest inference savings?
- How do you route between a frontier and a small model?
- When does kernel work pay off?

**Pitch:** Teams often chase low-level GPU kernel speedups for coding agents while ignoring much larger savings higher in the stack—or discovering that a faster kernel benchmark does not speed up the serving engine. Kiely walks through Baseten's whole-system approach: first route tasks between a frontier and a flash model using task embeddings and internal activations, then manage KV prefix cache affinity and model-driven context compaction across subagents, and only then let agents optimize kernels against end-to-end workload profiles. Focusing on system bottlenecks like kernel fusion, overlapped launches, and CPU host loops yields real production speedups and up to 72% lower routing cost.

## Claims
1. **Route to the right model before optimizing inference.** Saving 5% on a kernel is wasted effort if sending easier tasks to a flash model cuts task cost by 50% or more. [▶ 1:27](https://youtu.be/u-Gy1PQ4dYw?t=87)
2. **Model routing must score success probability against task-based cost, not token price.** A model with 10x cheaper tokens that uses 10x as many tokens costs the same per task, so routers should compare separate success and expected-cost predictors as a ratio. [▶ 4:42](https://youtu.be/u-Gy1PQ4dYw?t=282)
3. **Training a reliable router requires repeated runs to suppress label and selection noise.** Single-shot benchmark runs are too stochastic to separate real routing signal from luck, so averaging multiple runs per task is necessary to beat a random router. [▶ 6:47](https://youtu.be/u-Gy1PQ4dYw?t=407)
4. **Internal model activations are a strong routing signal for task difficulty.** Running a cheap open model's forward pass without generating tokens and fitting a head on its intermediate activations predicts how many steps the task will take, complementing semantic embeddings and task attributes. [▶ 10:48](https://youtu.be/u-Gy1PQ4dYw?t=648)
5. **Subagent session affinity depends on whether context compaction pays back its cache miss.** Let models summarize their own context rather than using deterministic harness compaction, and only fork a new session ID to compact when the subagent will run enough turns to amortize recomputing uncached input tokens. [▶ 15:22](https://youtu.be/u-Gy1PQ4dYw?t=922)
6. **Isolated kernel speedups rarely make production inference faster.** Microbenchmarks miss workload-dependent batching, engine integration ripple effects, and larger overhead in memory movement, launch gaps, and CPU control loops. [▶ 18:06](https://youtu.be/u-Gy1PQ4dYw?t=1086)
7. **Agent-driven kernel optimization works only when guided by end-to-end profiling and a self-improving loop.** Agents should profile the full workload first, target system bottlenecks—kernel fusion, programmatic dependent launch (PDL), and host loop minimization—and retain only changes that pass correctness and end-to-end speed checks. [▶ 19:06](https://youtu.be/u-Gy1PQ4dYw?t=1146)

## Concepts
- **task-based cost**: total spend to finish a task rather than price per million tokens, accounting for how many tokens each model consumes (#2)
- **label noise vs. selection noise**: label noise is a model passing a task on one run and failing on another; selection noise is a random router appearing effective by luck (#3)
- **subagent session affinity**: sending a shared session ID header so multi-turn calls land on the inference node holding the warm KV prefix cache (#5)
- **programmatic dependent launch (PDL)**: overlapping dependent GPU kernels at thread-block granularity so consumer blocks start as soon as their input lands instead of waiting for the entire prior grid (#7)
- **host loop minimization**: grouping hundreds of individual CPU kernel launches into minimal graphs to remove CPU-side scheduling bottlenecks (#7)

## How it works
```
task ─▶ embeddings + cheap-model activations ─▶ success/cost router ─▶ frontier | flash model (with session ID)
workload trace ─▶ E2E profiler ─▶ agent proposes fusion / PDL / graph ─▶ correctness + E2E check ─▶ agent memory
```
Trade-off: routing adds ~429 ms P95 latency and compaction pays a one-time uncached prefill cost. Failure mode: switching models mid-thread or optimizing isolated kernels that break cache warmth or ignore serving-engine overhead.

## Evidence
- **#3 · own data:** Averaged 4 runs per task on Opus 5.5 and 8 runs on GLM-5.3 Flash across cleaned public benchmarks (>90% software engineering tasks such as SWE-bench) to raise signal-to-noise ratio [▶ 7:43](https://youtu.be/u-Gy1PQ4dYw?t=463)
- **#4 · benchmark:** Baseten's two-model router added at most 429 ms P95 latency while cutting cost by 72% with less than a 1-point drop in output quality [▶ 12:35](https://youtu.be/u-Gy1PQ4dYw?t=755)
- **#7 · own data:** Baseten's agentic framework proposed and implemented fusion and kernel optimizations end-to-end on image generation models (such as Flux.2), where serving engines are less hand-tuned than LLMs [▶ 22:09](https://youtu.be/u-Gy1PQ4dYw?t=1329)

## Takeaways
- Optimizing one inference layer in isolation hides bigger system gains, **which** means model routing and KV cache management come before kernel tuning.
- Models now handle summarization inside their RL training, **which** makes deterministic harness compaction obsolete.
- **Send** a consistent session ID header on ongoing agent loops, and skip compaction for single-turn or short subagents.
- **Gate** agent-written kernel optimizations on end-to-end workload profiles and correctness checks, not isolated microbenchmarks.
