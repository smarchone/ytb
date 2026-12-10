---
type: brief
video: cYcYfM9Mvwo
url: https://youtu.be/cYcYfM9Mvwo
title: "Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare"
speaker: "Michelle Chen, Cloudflare"
published: 2026-11-27
minutes: 20
cite: "[[ytb/ai-engineer/transcripts/2026-11-27-why-cloudflare-became-a-neolab-michelle-chen-cloudflare]]"
ideas: ["Most agent steps don't need a frontier model", "10x faster isn't a speedup, it's a new product"]
---
# Small System 1 models made edge inference matter again, so Cloudflare trained its own and cut an agent's LLM tokens 94%
Michelle Chen, Cloudflare · 20 min · [▶ watch](https://youtu.be/cYcYfM9Mvwo)

**Context:** Cloudflare launched Workers AI in 2023 betting that models would shrink and network latency would matter, then watched models grow to trillions of parameters. Chen, group PM for Workers AI, tells how a closed-source System 1 model pushed the company into training its own.

**Questions**
- What happened to the bet that models would get small enough for the edge?
- What is a System 1 model, and how does it differ from an LLM?
- Why would an infrastructure company train its own models?
- How much does pairing System 1 models with an LLM save in an agent workflow?

**Pitch:** Cloudflare put GPUs at the edge expecting small models, but frontier models grew, so it pivoted to serving trillion-parameter models as part of an "agent cloud" that never quite fit its distributed network. When System 1 decision models arrived, models that decide in one forward pass instead of generating tokens, small and fast mattered again, but the leading one was closed source. Cloudflare trained its own decision model, Clef, over a weekend and followed with Cleric, which extracts typed JSON from unstructured text. In a CI-triage agent, System 1 models prune tools, extract values and shrink logs so the LLM is called once: same answer, about 2x faster, 72% cheaper and 94% fewer tokens.

## Claims
1. **Workers AI's bet on small models at the edge was wrong at first.** Models grew from 7B frontier scale to trillions of parameters, and network latency mattered less. [▶ 4:36](https://youtu.be/cYcYfM9Mvwo?t=276)
2. **Cloudflare served giant LLMs because they fit its developer platform, not its network.** Kimi, GLM and DeepSeek joined compute and storage primitives in an "agent cloud" story. [▶ 5:52](https://youtu.be/cYcYfM9Mvwo?t=352)
3. **System 1 models take work off LLMs instead of replacing them.** One forward pass turns inputs into a decision, leaving the LLM for meaningful work. [▶ 7:36](https://youtu.be/cYcYfM9Mvwo?t=456)
4. **Small fast models make network latency matter again.** The original Workers AI hypothesis returns once models answer in milliseconds. [▶ 9:26](https://youtu.be/cYcYfM9Mvwo?t=566)
   > "Cloudflare was not wrong here. We actually were just early."
5. **Being a neolab means building the missing piece instead of waiting for it.** The leading decision model was closed, so Cloudflare trained Clef in 48 hours and shipped four models in three weeks. [▶ 9:26](https://youtu.be/cYcYfM9Mvwo?t=566)
6. **An extraction model gives agents typed values from unstructured input.** Cleric reads emails, messages or images and returns typed JSON, including computed and estimated values. [▶ 11:46](https://youtu.be/cYcYfM9Mvwo?t=706)
7. **An agent that routes its cheap steps to System 1 models reaches the same answer with one LLM call.** Tool pruning, value extraction and log reading move off the LLM. [▶ 14:44](https://youtu.be/cYcYfM9Mvwo?t=884)

## Concepts
- **neolab**: a company that trains its own models to fill gaps in its stack (#5)
- **System 1 model**: a decision or extraction model that maps inputs to an output in one forward pass, no autoregressive generation (#3, #4)
- **decision model**: a System 1 model that picks among options so an agent can act without an LLM reasoning or a human approving (#3, #5)
- **extraction model**: a System 1 model that pulls, computes or estimates typed values from unstructured input (#6)
- **agent cloud**: agents deployed on Cloudflare, powered by its models, using its compute and storage (#2)

## How it works
```
CI failure ─▶ Clef Flash prunes 40 tools to ~10 ─▶ Cleric extracts PR number ─▶ code calls APIs
logs ─▶ Cleric pulls exact error + affected lines ─▶ one LLM call decides and acts
```
Trade-off: more models to orchestrate in exchange for fewer LLM calls. Failure mode: none named; System 1 models are meant to augment, not replace, the LLM.

## Evidence
- **#5 · own data:** experiment three days after the closed model launched; Clef trained over a 48-hour weekend; four models in three weeks [▶ 9:26](https://youtu.be/cYcYfM9Mvwo?t=566)
- **#7 · demo:** six LLM calls vs one, 40,000 LLM tokens vs 1,800, same answer [▶ 16:53](https://youtu.be/cYcYfM9Mvwo?t=1013)
- **#7 · demo:** off conference Wi-Fi, 9.2 s vs 17.2 s (about 2x faster), 72% cheaper, LLM calls 5 to 1, 94% fewer tokens [▶ 16:53](https://youtu.be/cYcYfM9Mvwo?t=1013)

## Takeaways
- An infrastructure bet can be early rather than wrong, which means keeping the pieces ready and reacting fast when the missing one appears.
- Sending every request to an LLM pays reasoning prices for intuitive decisions, which means many agent steps belong to a cheaper class of model.
- Move tool pruning, value extraction and log reading off the LLM and keep it for the final decision.
- Extract the exact error from logs before handing them to an LLM instead of pasting hundreds of lines.
