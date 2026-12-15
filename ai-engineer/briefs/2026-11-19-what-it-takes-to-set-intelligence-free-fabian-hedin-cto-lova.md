---
type: brief
video: pZWPq_ZAmM4
url: https://youtu.be/pZWPq_ZAmM4
title: "What it takes to set intelligence free — Fabian Hedin, CTO, Lovable"
speaker: "Fabian Hedin, Lovable"
published: 2026-11-19
minutes: 22
cite: "[[ytb/ai-engineer/transcripts/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]"
ideas: ["Delete the scaffolding your model outgrew", "Long-running agents must survive restarts", "Give each agent a branch of everything", "Keep checking code after it merges"]
---
# Agents can run for ten hours once their history and computer outlive the process
Fabian Hedin, Lovable · 22 min · [▶ watch](https://youtu.be/pZWPq_ZAmM4)

**Context:** Lovable lets people build and run software by chatting with an agent. Its co-founder and CTO, Hedin, recounts how an early multi-agent system nearly sank the company, and what lets a similar design work today.

**Questions**
- Why did multi-agent systems fail in 2023 and work now?
- How can an agent keep working for hours while you keep deploying?
- How do you run many agents in parallel cheaply?
- What feedback does an agent need to stay on track?

**Pitch:** Lovable's 2023 multi-agent framework made its product worse because the models weren't ready, so it went back to one main model. With today's models the design works, and the hard part is keeping agents running. Lovable stores each agent's history as an append-only log, so any process can pick up the work, and saves the agent's whole computer so it can be resumed or copied quickly. Checks during each turn, and product data between turns, keep the agent on course.

## Claims
1. **Multi-agent systems were a good idea too early.** With 2023 models they made the product worse; one main model worked better until intelligence caught up. [▶ 1:49](https://youtu.be/pZWPq_ZAmM4?t=109) [▶ 2:48](https://youtu.be/pZWPq_ZAmM4?t=168)
2. **An agent's history should live apart from the process running it.** Every step is saved, so a new process can continue the task after a deploy or a security patch. [▶ 13:04](https://youtu.be/pZWPq_ZAmM4?t=784)
3. **The full history and the prompt should be separate things.** The log keeps everything; each model gets a prompt built from it, summarized to fit. [▶ 11:12](https://youtu.be/pZWPq_ZAmM4?t=672)
4. **Agents should be able to fork, both history and computer.** A copy shares what came before and uses new memory only when it changes something, so parallel attempts stay cheap. [▶ 9:55](https://youtu.be/pZWPq_ZAmM4?t=595) [▶ 16:40](https://youtu.be/pZWPq_ZAmM4?t=1000)
5. **Long runs need an inner and an outer feedback loop.** Builds, type checks and a browser check each turn; user behavior, A/B tests and payments inform the next ones. [▶ 19:33](https://youtu.be/pZWPq_ZAmM4?t=1173)

## Concepts
- **trajectory**: an agent's task history, kept as a log that is only ever added to (#2)
- **checkpoint**: a saved copy of a computer's disk, memory and running programs (#4)
- **copy-on-write**: sharing memory between copies until one of them changes it (#4)

## How it works
```
person · agent · schedule ─▶ inbox ─▶ append-only history ⇄ any stateless worker
history ─▶ prompt per model        checkpointed computer ─▶ resume or fork
```
Trade-off: agent histories can be forked but not merged back. Failure mode: without feedback loops, a long run drifts in the wrong direction.

## Evidence
- **#2 · own data:** Lovable deploys about 700 times a day, roughly every two minutes, while agents keep working [▶ 13:04](https://youtu.be/pZWPq_ZAmM4?t=784)
- **#4 · own data:** a new project's computer is copied from a ready-made checkpoint in about 230 milliseconds [▶ 14:45](https://youtu.be/pZWPq_ZAmM4?t=885)
- **#4 · own data:** rewriting the Vite dev server in Rust cut preview time from 40 seconds to three and memory use 6.5 times [▶ 17:29](https://youtu.be/pZWPq_ZAmM4?t=1049)

## Takeaways
- An idea that failed on older models may just have been early, which means it is worth retrying.
- Save every agent step as it happens, so a crash or a deploy costs nothing.
- Feed agents product results, not only build results.
