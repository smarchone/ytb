---
type: brief
video: JNexz3Tbiu8
url: https://youtu.be/JNexz3Tbiu8
title: "Build the Workshop Before the Software Factory — Armin Ronacher, Earendil"
speaker: "Armin Ronacher, Earendil"
published: 2026-11-22
minutes: 20
cite: "[[ytb/ai-engineer/transcripts/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]"
ideas: ["Delete the scaffolding your model outgrew", "Your attention is the bottleneck now", "When building is free, judgment is the job", "Build only as fast as you understand", "Long-running agents must survive restarts", "Agents should write code, not tool calls"]
---
# Agents now work many times longer, but people can still only look after a handful of projects
Armin Ronacher, Earendil · 20 min · [▶ watch](https://youtu.be/JNexz3Tbiu8)

**Context:** Ronacher's company makes Pi, a coding agent whose core tools have not changed in a year. Looking back over a year of personal session data shows what better models changed, and what they didn't.

**Questions**
- What improves when only the model changes?
- Why doesn't more agent time mean more finished software?
- What should I hold on to when agents write the code?
- What do hours-long agent runs need from a harness?

**Pitch:** Models got so much better in a year that the same simple agent now runs far longer with fewer corrections. Human attention did not grow with it: projects started keep climbing, projects maintained stay flat. Ronacher argues for building a workshop first, a setup that makes excellent software, before a factory that makes more of it. That means pushing back on agents, moving only as fast as you understand, and building agents that can pause and resume.

## Claims
1. **Better models, not a better harness, made coding agents more capable.** Pi has the same core tools as a year ago, and most prompting and harness tricks are no longer needed. [▶ 1:42](https://youtu.be/JNexz3Tbiu8?t=102)
2. **Human attention sets the pace, however long agents run.** Starting projects got easy; maintaining them did not. [▶ 4:24](https://youtu.be/JNexz3Tbiu8?t=264)
3. **Knowing when to push back on an agent is the key skill.** Agents are rewarded for finishing a goal, not for a design you will still be happy with later; experienced engineers get visibly better results from the same tool. [▶ 7:58](https://youtu.be/JNexz3Tbiu8?t=478)
4. **Work only as fast as you can understand.** Ronacher rarely reads the code now, but has the agent write a short summary page before its final checks, about 70% of the way through. [▶ 9:38](https://youtu.be/JNexz3Tbiu8?t=578)
5. **Easy code makes shared standards more important.** If everyone generates their own version of a tool, file formats drift apart and people can no longer work together. [▶ 11:58](https://youtu.be/JNexz3Tbiu8?t=718)
6. **Long-running agents must be able to stop and resume.** Nobody can babysit overnight runs, and suspending the agent and its sandbox allows cheaper, slower token pricing. [▶ 15:17](https://youtu.be/JNexz3Tbiu8?t=917)
7. **Letting the agent write small programs opens up bulk work.** The program calls tools and a cheap decision model at each branch, without passing everything through the model's context. [▶ 17:19](https://youtu.be/JNexz3Tbiu8?t=1039)

## Concepts
- **workshop (atelier)**: a setup aimed at better, more ambitious software rather than more of it (#3)
- **durable agent**: an agent that can be stopped, suspended and brought back without losing its work (#6)
- **code mode**: the agent writes a program that makes its tool calls, instead of calling tools one by one (#7)

## Evidence
- **#1 · own data:** the longest tenth of agent runs went from about 2.5 minutes to 14 minutes or more in a year, with fewer corrections [▶ 3:29](https://youtu.be/JNexz3Tbiu8?t=209)
- **#2 · own data:** 141 projects started in a year, only 10–15 worked on regularly; daily prompts stayed flat at roughly 120–190 [▶ 6:08](https://youtu.be/JNexz3Tbiu8?t=368)

## Takeaways
- Agent time is elastic and attention is not, which means the number of projects you keep is the real limit.
- Ask for a short summary before the agent starts verifying, while you can still change its direction.
- Pause before generating your own version of a shared tool, and ask whether it should be a joint effort.
