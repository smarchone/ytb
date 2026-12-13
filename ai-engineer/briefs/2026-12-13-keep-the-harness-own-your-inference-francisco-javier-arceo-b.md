---
type: brief
video: 8qaJcrhTraA
url: https://youtu.be/8qaJcrhTraA
title: "Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten"
speaker: "Francisco Javier Arceo, Baseten"
published: 2026-12-13
minutes: 40
cite: "[[ytb/ai-engineer/transcripts/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]"
ideas: ["Agent state belongs on the server"]
---
# Half the agent loop now runs on the server, and open models can serve the same stateful APIs
Francisco Javier Arceo, Baseten · 40 min · [▶ watch](https://youtu.be/8qaJcrhTraA)

**Context:** Coding harnesses like Codex and Claude Code talk to stateful, increasingly agentic lab APIs whose server side is opaque. Arceo, a forward-deployed engineer at Baseten, leads vLLM Agentic API, an open server that speaks those same APIs.

**Questions**
- What happens between a coding harness and the model server?
- Why are lab APIs moving state, tools and compaction to the server?
- Can open models serve the same APIs that Codex and Claude Code expect?
- How should agent infrastructure scale toward swarms?

**Pitch:** The agent loop spans two runtimes: the harness runs local tools like shell and file edits, while the server runs its own loop with web search, file search, shell, skills and compaction. Stateful APIs (OpenAI Responses, Anthropic's new message threads) send only the marginal turn, which saves network and helps prompt caching, and labs move compaction and memory server-side because they can train models on them. vLLM Agentic API reproduces those contracts over open models on vLLM, SGLang or Dynamo, with state in SQLite or Postgres, so you keep your harness and own the inference. Its file search matches OpenAI's on retrieval benchmarks, and a Codex demo fixed a bug on a home DGX Spark.

## Claims
1. **The agent loop spans two runtimes.** The client harness executes local tool calls; the server runs its own loop with server-side tools before replying. [▶ 3:23](https://youtu.be/8qaJcrhTraA?t=203)
2. **Stateful APIs send only the marginal turn.** The server keeps the history by response ID, which saves network and gives hints for prompt caching. [▶ 3:23](https://youtu.be/8qaJcrhTraA?t=203)
3. **The server side of agents is opaque and needs open machinery.** Without open servers you can't trace the work, enforce guardrails or investigate failures. [▶ 4:17](https://youtu.be/8qaJcrhTraA?t=257)
4. **The API is becoming the runtime.** Web search, file search, shell, skills, containers, compaction and memory move server-side, because labs can train models on them and beat hard-coded client logic. [▶ 15:36](https://youtu.be/8qaJcrhTraA?t=936)
5. **Open models can serve the harnesses' own API contracts.** vLLM Agentic API implements Responses and Messages over vLLM, SGLang or Dynamo, with state in SQLite or Postgres; Codex fixed a swapped L1/L2 penalty against it. [▶ 20:18](https://youtu.be/8qaJcrhTraA?t=1218)
6. **Server-side file search makes RAG a single call.** The server chunks, embeds and runs hybrid search; you upload files and set how many results to inject. [▶ 23:25](https://youtu.be/8qaJcrhTraA?t=1405)
7. **Compaction must keep the task, not the logs.** Task constraints, unfinished work, retrieved sources and calls must survive; superfluous logs go; the server keeps the full history for audit. [▶ 28:40](https://youtu.be/8qaJcrhTraA?t=1720)
8. **Agent serving should be disaggregated.** State rehydration and tool calls are CPU work, so they run apart from GPU prefill and decode pods. [▶ 30:55](https://youtu.be/8qaJcrhTraA?t=1855)
9. **Swarms should branch from shared checkpoints.** Starting many agents from one cached prefix avoids paying a cold start for each. [▶ 34:21](https://youtu.be/8qaJcrhTraA?t=2061)

## Concepts
- **marginal turn**: only the new input for this step, sent with the previous response's ID (#2)
- **compaction**: summarizing past context into a new state so a long session can continue (#7)
- **disaggregated serving**: splitting inference into separately scaled stages, like prefill and decode, and CPU-only agent logic (#8)
- **prefill / decode**: reading the prompt into the cache, then generating tokens one by one (#8)

## How it works
```
harness (Codex · Claude Code) ─▶ marginal turn ─▶ Agentic API: rehydrate state · server tools · compaction (CPU)
  ─▶ router ─▶ prefill pod ─▶ decode pod (GPU) ─▶ tool calls back to harness
```
Trade-off: a home GPU is far slower than lab clusters. Failure mode: compaction that drops constraints or unfinished work derails the task.

## Evidence
- **#6 · benchmark:** default file search comparable to OpenAI's on NFCorpus, SciFact and ArguAna [▶ 24:42](https://youtu.be/8qaJcrhTraA?t=1482)
- **#5 · demo:** Codex reproduced a failing test and fixed a swapped Elastic Net penalty term, served by an open model on a DGX Spark [▶ 25:45](https://youtu.be/8qaJcrhTraA?t=1545)

## Takeaways
- State is an input to inference, which means where history lives decides cost, speed and who can audit it.
- Point your existing harness at a self-hosted endpoint before switching harnesses to use open models.
- Keep CPU-bound agent state and tool handling off GPU nodes.
- Test what survives compaction for your own tasks instead of trusting a default.
