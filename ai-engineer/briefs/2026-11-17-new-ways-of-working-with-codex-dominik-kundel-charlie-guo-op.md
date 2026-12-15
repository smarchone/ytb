---
type: brief
video: IPh9YsWvDQk
url: https://youtu.be/IPh9YsWvDQk
title: "New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI"
speaker: "Dominik Kundel & Charlie Guo, OpenAI"
published: 2026-11-17
minutes: 58
cite: "[[ytb/ai-engineer/transcripts/2026-11-17-new-ways-of-working-with-codex-dominik-kundel-charlie-guo-op]]"
ideas: ["Give agents the warehouse, not more connectors", "Your attention is the bottleneck now", "Capture it raw now, let the agent sort it later", "10x faster isn't a speedup, it's a new product", "Let voice talk while agents work behind it", "Most agent steps don't need a frontier model", "Delete the scaffolding your model outgrew"]
---
# Codex works best as a colleague who already has your context and can act while you're away
Dominik Kundel & Charlie Guo, OpenAI · 58 min · [▶ watch](https://youtu.be/IPh9YsWvDQk)

**Context:** Codex grew in half a year from a coding tool into the engine behind many ChatGPT features. Kundel and Guo, from OpenAI's developer experience team, show how they use it day to day.

**Questions**
- How can I give an agent short, vague requests and still get the right result?
- When is paying for a faster model worth it?
- How do I delegate without watching every step?
- Which model and effort level should I pick?

**Pitch:** Kundel and Guo argue that you should be able to talk to an agent as you would to a colleague, without spelling everything out. That works when it is connected to your messages, documents and tools. Very fast models then bring back quick creative back-and-forth, while long jobs move to cloud machines that Codex sets up itself. Voice and always-on assistants manage many threads at once, and habits should be rechecked with every new model.

## Claims
1. **Agents connected to your everyday tools can work from vague prompts.** With Slack, Drive and code linked, Codex works out which person, file or thread you mean. [▶ 7:17](https://youtu.be/IPh9YsWvDQk?t=437)
2. **An agent with enough context can carry a routine job to the end.** It can watch for last-minute changes, reply to colleagues and publish on time. [▶ 8:19](https://youtu.be/IPh9YsWvDQk?t=499) [▶ 9:13](https://youtu.be/IPh9YsWvDQk?t=553)
3. **Activity history can teach an agent how you work.** With recording switched on, Codex learns habits, such as where you draft posts, and can find what you were reading. [▶ 15:04](https://youtu.be/IPh9YsWvDQk?t=904)
4. **Plans need a shared page, not a file in the repository.** People and agents edit the same document, so feedback isn't copied back and forth. [▶ 18:25](https://youtu.be/IPh9YsWvDQk?t=1105)
5. **Extra speed pays off when a person is iterating.** It brings back quick creative work, but helps little when builds and tests take most of the time. [▶ 21:51](https://youtu.be/IPh9YsWvDQk?t=1311)
6. **Voice works best as a control panel for many agents.** Rather than dictating one task, you ask it to check threads, pull messages and start new work. [▶ 45:10](https://youtu.be/IPh9YsWvDQk?t=2710)
7. **Most work doesn't need the highest reasoning setting.** Start lower, and let a mid-level model call stronger or cheaper helpers when needed. [▶ 51:04](https://youtu.be/IPh9YsWvDQk?t=3064)
8. **Drop your old habits when a new model arrives.** Try without them first, and bring back only what you still need. [▶ 54:24](https://youtu.be/IPh9YsWvDQk?t=3264)

## Concepts
- **plugin**: a bundle of connections, instructions and resources that gives an agent access to a tool (#1)
- **Dot**: OpenAI's always-on assistant, reachable by chat, text or phone (#2)
- **reasoning effort**: how long a model thinks before it answers (#7)

## Evidence
- **#2 · own data:** Kundel's Codex published a documentation update four minutes after a Sunday midnight deadline, having answered a colleague's question the day before [▶ 8:19](https://youtu.be/IPh9YsWvDQk?t=499)
- **#5 · benchmark:** Ultrafast mode runs eight times faster at six times the cost [▶ 20:52](https://youtu.be/IPh9YsWvDQk?t=1252)
- **#5 · demo:** small design changes to a live page took about five to ten seconds each [▶ 24:26](https://youtu.be/IPh9YsWvDQk?t=1466)

## Takeaways
- An agent's guesses are only as good as its connections, which means linking your tools can beat writing longer prompts.
- Run a live-reloading server before paying for speed.
- Ask your agent which model fits a task when you are unsure.
- Exclude private apps and sites before you turn on activity history.
