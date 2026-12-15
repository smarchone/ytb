---
type: brief
video: G5HSZdJKzCQ
url: https://youtu.be/G5HSZdJKzCQ
title: "Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition"
speaker: "Charlie Meyer & Giovanni D'Antonio, Cognition"
published: 2026-12-14
minutes: 46
cite: "[[ytb/ai-engineer/transcripts/2026-12-14-do-it-all-with-devin-charlie-meyer-giovanni-d-antonio-cognit]]"
ideas: ["Your attention is the bottleneck now", "When building is free, judgment is the job", "Agents should learn while they sleep", "Two models review better than one", "An agent should never outrank whoever asks", "Let everyone ship through the engineers' factory", "Models are commodities; context is the moat", "Build the verifier before the agent"]
---
# A personal agent in a public Slack channel can take over an engineer's relay work
Charlie Meyer & Giovanni D'Antonio, Cognition · 46 min · [▶ watch](https://youtu.be/G5HSZdJKzCQ)

**Context:** Much of an engineer's day goes to relaying messages and chasing reviews. Meyer, who works on Cognition's security product, shows a self-built Slack agent that does it instead; D'Antonio, from its research team, explains how the models underneath are trained.

**Questions**
- How do I stop being the go-between for bugs, reviews and status updates?
- How does one agent keep months of context and act on my behalf?
- What makes a small model good enough for this work?
- Can I trust a model to grade another model's work?

**Pitch:** Meyer was drowning in Slack pings, and opened a public channel where every message starts a Devin session with shared memory and Meyer's own access. Told once how to handle each kind of request, it triages, fixes, reviews and reports back, leaving Meyer the product decisions. Colleagues and their agents use the same channel. D'Antonio adds that fast, cheap models make this pleasant to use, that the edge in training them is data and taste rather than math, and that grading still depends on people.

## Claims
1. **A personal agent should own outcomes, so its engineer stops relaying messages.** Meyer maps each kind of Slack input to a wanted result; the agent fixes, verifies in production and tells whoever asked. [▶ 4:19](https://youtu.be/G5HSZdJKzCQ?t=259)
   > "I am no longer a meat proxy."
2. **Engineers should keep the "should we build this?" questions and delegate execution.** Agents handle the bug work and status updates, but are weak at judging product direction. [▶ 6:25](https://youtu.be/G5HSZdJKzCQ?t=385)
3. **A work agent needs one persistent memory that it tidies daily.** Every session from the channel reads and writes the same files; an end-of-day pass links threads and consolidates notes. [▶ 10:24](https://youtu.be/G5HSZdJKzCQ?t=624)
4. **Two independent model reviews make a better PR review.** One phrase sends a PR to two sub-agents on different models, which review separately, then merge and deduplicate their findings. [▶ 11:35](https://youtu.be/G5HSZdJKzCQ?t=695)
5. **A personal agent can safely act with its owner's full access.** It uses Meyer's own access token, so it reaches private messages but never more than Meyer can see. [▶ 20:53](https://youtu.be/G5HSZdJKzCQ?t=1253)
6. **Non-technical colleagues can start real work through an engineer's agent.** They report bugs or adjust a live preview in the thread, and the agent applies the engineer's standards. [▶ 15:26](https://youtu.be/G5HSZdJKzCQ?t=926)
7. **Data and taste matter more than math when training a model.** The methods are published; proprietary data and knowing what good looks like are not. Post-training can only re-weight knowledge the model already has, so new knowledge goes in first. [▶ 36:23](https://youtu.be/G5HSZdJKzCQ?t=2183) [▶ 26:24](https://youtu.be/G5HSZdJKzCQ?t=1584)
8. **Models can't yet be trusted to write their own graders.** They do tasks and mock environments well, but reliable verifiers are the hard part, so Cognition still grades a lot by hand. [▶ 42:26](https://youtu.be/G5HSZdJKzCQ?t=2546)

## Concepts
- **meat proxy**: a person whose job is passing messages between people, agents and systems (#1)
- **dreaming**: an end-of-day pass where the agent reviews its work and reorganizes its memory (#3)
- **mid-training**: a second round of pre-training on proprietary data, to add knowledge before post-training (#7)
- **reward hacking**: a model gaming its grader instead of doing the task (#8)

## How it works
```
Slack message ─▶ triage automation ─▶ Devin session (owner's access) ⇄ shared file memory
                                          └─▶ fix · review · reply ─▶ status emoji in thread
```
Trade-off: it takes time to adopt, and suits team work more than solo development. Failure mode: the agent is only as good as the instructions and access it has been given.

## Evidence
- **#1 · demo:** asked to "please help" with a newly disclosed vulnerability, the agent checked Meyer's apps and merged a version bump under standing instructions; the apps turned out not to be vulnerable [▶ 14:19](https://youtu.be/G5HSZdJKzCQ?t=859)
- **#6 · demo:** a business lead reported a broken payment button in preview and the agent began investigating at once [▶ 15:26](https://youtu.be/G5HSZdJKzCQ?t=926)
- **#7 · benchmark:** SWE-2 Flash is about a tenth the size of SWE-2, with scores the speaker calls very comparable [▶ 23:40](https://youtu.be/G5HSZdJKzCQ?t=1420)

## Takeaways
- Most relay work is a mapping from input to wanted outcome, which means writing that mapping once can retire it.
- Put your agent in a channel colleagues can see, so they can use your setup without waiting for you.
- Save your review standards as a named command the first time you type them out.
- Grade agent output by hand before trying to automate the grading.
