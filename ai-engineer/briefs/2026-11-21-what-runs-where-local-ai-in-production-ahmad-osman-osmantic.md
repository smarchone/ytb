---
type: brief
video: GKSQYbELDzw
url: https://youtu.be/GKSQYbELDzw
title: "What Runs Where? Local AI in Production — Ahmad Osman, Osmantic"
speaker: "Ahmad Osman, Osmantic"
published: 2026-11-21
minutes: 56
cite: "[[ytb/ai-engineer/transcripts/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]"
ideas: ["Most agent steps don't need a frontier model", "Public benchmarks can't pick your model", "Kernel wins rarely survive production", "Match the hardware to the workload", "10x faster isn't a speedup, it's a new product", "Agents need search built for agents, not people", "Agents should learn while they sleep"]
---
# Local AI pays off when model, chip and engine are tuned to one workload
Ahmad Osman, Osmantic · 56 min · [▶ watch](https://youtu.be/GKSQYbELDzw)

**Context:** Local models are now good enough for much agent work, yet many people try one, get a poor result and go back to the cloud. Osman's company, Osmantic, builds software for running AI on your own machines.

**Questions**
- Which work can a small or local model handle?
- What hardware should I buy, and when should I rent?
- Why do local models seem worse than they are?
- Can an agent learn about me without being retrained?

**Pitch:** You don't need frontier intelligence at every step; small models trained on your own traces can do much of the work for far less. But speed depends on matching the chip, the model and the inference engine (the software that runs the model) to your workload, and published benchmarks won't tell you how. Local setups also need the basics, like web search. Osman expects the next step, models that keep learning about one user, to happen only on machines that user controls.

## Claims
1. **Small specialized models can replace frontier models on many agent steps.** Traces from a frontier model can seed the tests and training data for a small one. [▶ 37:06](https://youtu.be/GKSQYbELDzw?t=2226)
2. **Public benchmarks contradict each other, so test on your own work.** The gap between open and closed models swings from large to reversed depending on the benchmark. [▶ 7:27](https://youtu.be/GKSQYbELDzw?t=447) [▶ 54:56](https://youtu.be/GKSQYbELDzw?t=3296)
3. **Agents often wait on tools more than on tokens.** Running commands and reading results takes much of the time, so even one older GPU is useful. [▶ 7:27](https://youtu.be/GKSQYbELDzw?t=447)
4. **Hardware should be chosen for the workload.** Long prompts are limited by computing power, long answers by memory speed, and parallel agents by how well the software batches requests. [▶ 19:05](https://youtu.be/GKSQYbELDzw?t=1145)
5. **Optimize the whole inference pipeline, not one part.** Each stage is a systems-engineering problem, and a huge gain in one can barely move the total. [▶ 28:25](https://youtu.be/GKSQYbELDzw?t=1705)
6. **Local models need search as much as cloud ones do.** Without it, they can't know about anything released after their training. [▶ 32:56](https://youtu.be/GKSQYbELDzw?t=1976)
7. **Rent GPUs until your use is heavy enough to justify buying.** Idle GPUs cost the same as busy ones, and owning them brings upkeep and failures. [▶ 39:27](https://youtu.be/GKSQYbELDzw?t=2367)
8. **Markdown memory won't make agents learn; training per user will.** Memory files bloat and contradict each other, and big providers won't train a model for each person. [▶ 48:38](https://youtu.be/GKSQYbELDzw?t=2918)

## Concepts
- **prefill / decode**: reading the prompt, then writing the answer; each is limited by different hardware (#4)
- **batching**: serving many requests at once, which matters when agents run in parallel (#4)
- **continual learning**: a model that keeps updating itself from one user's work (#8)

## Evidence
- **#1 · study:** Airbnb, as cited by Osman, matched frontier quality with a 2-billion-parameter model at 1% of the cost [▶ 37:06](https://youtu.be/GKSQYbELDzw?t=2226)
- **#4 · demo:** at 50 parallel requests, an RTX Pro 6000 reached almost 1,300 tokens per second while the other machines handled requests one at a time [▶ 22:59](https://youtu.be/GKSQYbELDzw?t=1379)
- **#5 · benchmark:** a tokenizer about 100 times faster made the whole request only 1.1% faster [▶ 28:25](https://youtu.be/GKSQYbELDzw?t=1705)
- **#6 · demo:** a local model failed to change a new GPU's fan colors, then managed it once given a search engine [▶ 32:56](https://youtu.be/GKSQYbELDzw?t=1976)

## Takeaways
- A weak first try with a local model may be a missing tool, which means you should check its setup before blaming the model.
- Keep the traces of your frontier-model work, because they can become tests and training data later.
- Measure speed and accuracy on your own machine rather than copying a posted recipe.
- Buy hardware with next year's models in mind.
