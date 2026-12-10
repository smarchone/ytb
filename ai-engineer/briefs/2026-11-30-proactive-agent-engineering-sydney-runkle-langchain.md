---
type: brief
video: cjiIvQqN5eI
url: https://youtu.be/cjiIvQqN5eI
title: "Proactive Agent Engineering — Sydney Runkle, LangChain"
speaker: "Sydney Runkle, LangChain"
published: 2026-11-30
minutes: 30
cite: "[[ytb/ai-engineer/transcripts/2026-11-30-proactive-agent-engineering-sydney-runkle-langchain]]"
ideas: ["Agents earn autonomy the way new hires do", "Agents should learn while they sleep", "Shared memory deserves code review", "Your attention is the bottleneck now"]
---
# Proactive agents flip the bottleneck to human attention, solved by dreaming memory and review UX
Sydney Runkle, LangChain · 30 min · [▶ watch](https://youtu.be/cjiIvQqN5eI)

**Context:** Personal agents are moving from one-off sessions to always-on threads that wake on events and give work back to you. Runkle builds them at LangChain.

**Questions**
- What changes when an agent acts before you ask?
- How should agent memory learn, and from what?
- How do you keep proactive agents from becoming noise?

**Pitch:** Personal agents are shifting from reactive, single-task sessions to proactive, continuous threads that wake on events and schedules to pursue long-term goals. Once an agent gives work back to you instead of waiting for prompts, human attention becomes the scarcest resource—and noisy pings quickly get ignored. Runkle argues protecting attention requires two things: memory that learns from initial precedent, human feedback and real-world outcomes via offline "dreaming" jobs, and review-focused UX embedded where you already work. Paired with explicit goal constraints and gradual autonomy, agents can earn trust and stay usefully silent until they truly need a human.

## Claims
1. **Proactive agents move from reactive tasks to event- and schedule-driven goals.** They run asynchronously in a single continuous thread, waking on real-world events or user- and self-set schedules. [▶ 4:23](https://youtu.be/cjiIvQqN5eI?t=263)
2. **Proactivity flips context engineering into attention engineering for humans.** When you hand an agent a goal, it hands work back to you—so the hard problem is delivering the right context to the human at the right time. [▶ 5:38](https://youtu.be/cjiIvQqN5eI?t=338)
   > "Get your human in the loop the right context at the right time for the task in service of the human's goal."
3. **Agent memory must learn from three signals: precedent, live human feedback and real-world outcomes.** Seed memory from existing data at onboarding, refine it from edits and rejections, and close the loop on whether actions actually succeeded. [▶ 7:40](https://youtu.be/cjiIvQqN5eI?t=460)
4. **Offline dreaming pipelines turn traces into preferences, but deciding what to keep is hard.** Background jobs distill traces and feedback into memories, yet need secondary cleanup jobs so they do not over-index on one-off feedback. [▶ 11:57](https://youtu.be/cjiIvQqN5eI?t=717)
   > "Remembering is pretty easy. Knowing what to remember is really difficult."
5. **Useful silence is as valuable as useful action, and lack of response is high signal.** Not pinging on low-value events preserves trust; if a user ignores a draft with no bad consequence, memory should record that silence. [▶ 13:46](https://youtu.be/cjiIvQqN5eI?t=826)
6. **Proactive UX must be async, review-focused and placed where users already work.** Queue routine outputs in bulk-review interfaces or Slack and interrupt only when urgent. [▶ 14:43](https://youtu.be/cjiIvQqN5eI?t=883)
7. **Goal-seeking agents need explicit constraints and progressive disclosure of autonomy.** Because agent loops over-optimize narrow goals, specify "optimize X given Y" and gradually remove human approvals as memory earns trust. [▶ 16:34](https://youtu.be/cjiIvQqN5eI?t=994)
8. **Separate memory by type and governance: org memory overrides personal memory.** Store procedural knowledge in skills, semantic facts in files and episodic history in searchable threads; let personal memory update freely while gating org memory behind PR review and role-based access. [▶ 20:12](https://youtu.be/cjiIvQqN5eI?t=1212)

## Concepts
- **memory seed**: initial preferences and relationship context extracted from existing history (such as past emails) when onboarding an agent (#3)
- **dreaming**: an offline background pipeline that reviews agent traces, human feedback and outcomes to distill and clean up memories (#4)
- **useful silence**: an agent correctly deciding not to notify or interrupt the user on an event (#5)
- **progressive disclosure of autonomy**: gradually weaning an agent off human-in-the-loop approval as its memory proves reliable (#7)
- **attention engineering**: flipping context engineering from models to humans so people get only timely, high-signal pings (#2)

## How it works
```
events / schedules ─▶ proactive agent (role-scoped + seeded memory) ─▶ useful silence | async review UX (Slack / bulk inbox)
traces + human edits/silence + real-world outcomes ─▶ dreaming pipeline (+ cleanup job) ─▶ personal & org memory ─┘
```
Trade-off: frequent dreaming updates adapt faster but over-index on non-generalizable feedback unless paired with deduplication and cleanup. Failure mode: noisy notifications that train the user to ignore all pings, or multiplayer Slack threads leaking one user's permissioned memory to another.

## Evidence
- **#4 · own data:** LangChain's internal Content Studio agent runs a nightly dreaming job that learned Runkle's lowercase slide preference while enforcing org brand colors and fonts [▶ 12:48](https://youtu.be/cjiIvQqN5eI?t=768)
- **#6 · own data:** Runkle does 90% of her coding inside Slack where agents ping reviewers, while using a separate bulk-review inbox for email drafts [▶ 15:42](https://youtu.be/cjiIvQqN5eI?t=942)
- **#8 · own data:** LangChain's internal GTM agent (used by hundreds of employees) allows unguarded personal memory updates but gates org memory and skills behind PR review with domain teams and RBAC/ABAC [▶ 23:44](https://youtu.be/cjiIvQqN5eI?t=1424)

## Takeaways
- Proactive agents turn the human into the reviewer of agent-generated work, **which** means optimizing for useful silence matters as much as optimizing for action.
- Knowing what to forget or keep scoped is harder than storing everything, **which** means dreaming pipelines need both salience rules and cleanup jobs.
- **Seed** new personal agents from existing history and track downstream outcomes, not just in-the-loop prompt edits.
- **Gate** organizational skills and shared memory through PR review while letting personal preferences update freely.
