---
type: brief
video: hUCn9ZnXujQ
url: https://youtu.be/hUCn9ZnXujQ
title: "Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM"
speaker: "Tejas Kumar, IBM"
published: 2026-12-03
minutes: 61
cite: "[[ytb/ai-engineer/transcripts/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]"
ideas: ["An agent is just a loop", "Long sessions rot: hand off to fresh workers", "The harness, not the model, decides what runs"]
---
# Every coding agent is a simple loop wrapped in tools, context controls and guardrails—and you only need to build the domain parts
Tejas Kumar, IBM · 61 min · [▶ watch](https://youtu.be/hUCn9ZnXujQ)

**Context:** Most developers treat coding agents as black boxes. Kumar builds one live, starting from a 10-line loop.

**Questions**
- How little separates a model from a coding agent?
- What controls cost and safety in the loop?
- Why do long tasks need fresh contexts?
- What should you build and what should you buy?

**Pitch:** Most developers treat coding agents like Claude Code or Codex as black boxes and don't realize how little machinery separates a raw language model from a production agent. Kumar builds a coding agent harness live from a 10-line `while (true)` loop, adding a tool registry, step/token budgets, permission gates, prompt caching, threshold-aware compaction, and clean-context task phases. He then swaps the backend to an offline IBM Granite model and swaps the coding tools for browser tools to prove the core loop is portable. The takeaway is a clear build-versus-buy split: build your domain tools, gates, budgets, and phase workflows, and buy durable execution.

## Claims
1. **A language model only generates text; tools, context primitives, and guardrails do everything else.** Without a harness, models forget key context, spin into runaway token spend, and execute destructive actions without asking. [▶ 3:25](https://youtu.be/hUCn9ZnXujQ?t=205)
   > "The model answers just a request. It just generates language. It can't do anything other than generate language. The harness does literally everything else"
2. **An agent harness is two nested loops: a conversation loop around a tool-execution loop.** The inner loop keeps invoking requested tools and appending tool results until the model stops with a reason other than `tool_use`. [▶ 18:48](https://youtu.be/hUCn9ZnXujQ?t=1128)
3. **Guardrails require both hard usage budgets and permission gates on destructive tools.** Enforce per-task step and token caps to stop runaway loops, and intercept dangerous tools to ask the user—feeding refusals back so the model asks what to do instead. [▶ 27:46](https://youtu.be/hUCn9ZnXujQ?t=1666)
4. **Prompt caching, tool-output truncation, and cliff-aware auto-compaction are non-negotiable for cost control.** Compact before provider pricing tiers jump (such as at 90k tokens before Haiku's 100k 5x cliff), truncate oversized tool outputs with instructions to re-query smaller slices, and cache multi-turn history. [▶ 33:29](https://youtu.be/hUCn9ZnXujQ?t=2009)
5. **Split long-horizon tasks into clean-context phases (subagents) instead of running one monolithic loop.** Passing a concise handoff note between bounded phases dramatically increases end-to-end completion reliability. [▶ 43:13](https://youtu.be/hUCn9ZnXujQ?t=2593)
6. **A well-factored harness decouples orchestration from both the model and the domain.** Swapping in a local offline model or replacing coding tools with browser tools leaves the core loop, caching, and context management unchanged. [▶ 48:36](https://youtu.be/hUCn9ZnXujQ?t=2916)
7. **Build your domain-specific harness components and buy durable execution.** Own your tool registry, permission gates, budgets, and phase workflows; buy managed harnesses or durable-execution platforms for crash-safe loops and retries. [▶ 53:56](https://youtu.be/hUCn9ZnXujQ?t=3236)
   > "Ultimately, you want someone you can sue if you lose money... because you can't sue yourself."

## Concepts
- **harness**: the software around an LLM that executes tools, manages context, and enforces guardrails (#1, #2)
- **canary technique**: instructing a model to prefix every reply with a fixed token so you can detect the exact turn it starts forgetting context (#1)
- **ephemeral prompt caching**: marking prior conversation turns as cached so multi-turn agent loops only pay full input processing on new tokens (#4)
- **phases**: breaking a long task into subagent runs that each start with a clean context window and pass a short note to the next phase (#5)

## How it works
```
user prompt ─▶ outer conversation loop ─▶ inner agent loop (LLM + ephemeral cache + 90k auto-compact)
  ─▶ tool_use? ─▶ budget check + permission gate ─▶ tool registry ─▶ truncate oversized output ─▶ append tool_result ┘
  ─▶ complex task ─▶ run_phase subagent (clean context) ─▶ handoff note ─▶ lead agent
```
Trade-off: building your own harness gives full control over costs and air-gapped models, but you own durability and crash recovery. Failure mode: omitting permission gates or compacting too late lets an agent wipe a repo or hit 5x token-pricing cliffs.

## Evidence
- **#4 · demo:** Running the same multi-file read prompt with ephemeral prompt caching cut token spend by roughly 2–3x compared to sending uncached history [▶ 40:32](https://youtu.be/hUCn9ZnXujQ?t=2432)
- **#5 · own data:** On a 120-step task, a single monolithic loop succeeded 29% of the time, whereas splitting it into 10 phases of 12 tasks raised success to 85% [▶ 43:13](https://youtu.be/hUCn9ZnXujQ?t=2593)
- **#6 · demo:** The same TypeScript harness ran completely offline via Ollama with IBM Granite 4 Tiny to read and write files [▶ 46:53](https://youtu.be/hUCn9ZnXujQ?t=2813), and switched to a cloud browser agent by swapping only the tool file [▶ 49:24](https://youtu.be/hUCn9ZnXujQ?t=2964)

## Takeaways
- A strong harness can lift a small or local model to production usefulness, **which** means you don't always need a bigger frontier model to improve outcomes.
- Context window size is not a cost-free buffer, **which** means auto-compaction thresholds should track provider pricing cliffs rather than max window limits.
- **Gate** every irreversible tool call with explicit user confirmation and return refusals as actionable agent feedback.
- **Split** long-horizon agent jobs into bounded phases with clean contexts instead of stretching one session to hundreds of steps.
