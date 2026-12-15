---
type: brief
video: MDI81OaZAD4
url: https://youtu.be/MDI81OaZAD4
title: "How to build an agent that builds the culture — Zach Bruggeman, Ramp"
speaker: "Zach Bruggeman, Ramp"
published: 2026-11-20
minutes: 14
cite: "[[ytb/ai-engineer/transcripts/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]"
ideas: ["One company agent beats personal setups", "Ask agents for proof, not code"]
---
# One shared coding agent, used in the open, spread across Ramp without a mandate
Zach Bruggeman, Ramp · 14 min · [▶ watch](https://youtu.be/MDI81OaZAD4)

**Context:** Ramp built its own coding agent, Inspect, about a year ago, and it now writes most of the company's code. Bruggeman, an engineer who built it, covers the culture around the tool rather than the plumbing.

**Questions**
- How do you get a whole company using coding agents well?
- How do people learn to trust code an agent wrote?
- What does working in public change?

**Pitch:** When everyone sets up their own agents, setup time multiplies and good practice stays with a few people. Ramp runs one agent for everyone, so an improvement made once reaches the whole company. Sessions are open to colleagues by default, so people learn by watching each other, and each pull request shows the conversation and proof behind it. That openness turned skeptics into contributors, and engineers outside the core team built Ramp's review agent on top of it.

## Claims
1. **One shared agent spreads good practice faster than personal setups.** Nobody finds the best way of working alone; with a single tool, each improvement reaches everyone, and usage never had to be mandated. [▶ 2:46](https://youtu.be/MDI81OaZAD4?t=166) [▶ 3:37](https://youtu.be/MDI81OaZAD4?t=217)
2. **Open agent sessions replace formal AI training.** Sessions are public inside the company by default, so people copy what works, and the tool's builders see what to add next. [▶ 3:37](https://youtu.be/MDI81OaZAD4?t=217) [▶ 4:55](https://youtu.be/MDI81OaZAD4?t=295)
3. **Trust in agent code grows from visible proof.** Reviewers see the conversation, the tools used, screenshots and a video of the agent testing the app, not just a diff. [▶ 6:35](https://youtu.be/MDI81OaZAD4?t=395)
4. **Fixing problems in public draws people in.** A skeptical colleague's bug report turned into a shared thread and new ideas within an hour. [▶ 9:14](https://youtu.be/MDI81OaZAD4?t=554)
5. **Teams should use agents to build bigger things together, not alone.** Two engineers built a review agent on the shared platform without asking permission, and it replaced bought tools. [▶ 11:49](https://youtu.be/MDI81OaZAD4?t=709)

## Concepts
- **information silo**: know-how that stays with one person or team (#1)
- **verification agent**: an agent that clicks through the app in a browser and records that the change works (#3)

## Evidence
- **#1 · own data:** about 75% of Ramp's code is written and shipped through Inspect [▶ 1:05](https://youtu.be/MDI81OaZAD4?t=65)
- **#4 · demo:** Inspect traced a bug to its own telemetry library, which never closed its responses; after the fix, the errors stopped [▶ 8:16](https://youtu.be/MDI81OaZAD4?t=496)

## Takeaways
- A shared default lowers the effort of doing it well, which means adoption can come without a mandate.
- Make agent sessions visible to colleagues by default, and private only when needed.
- Ask your team what it has been waiting to do, then try it together.
