---
type: brief
video: DQwcuXgAIA0
url: https://youtu.be/DQwcuXgAIA0
title: "Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo"
speaker: "Brian Kennedy, ZoomInfo"
published: 2026-11-28
minutes: 12
cite: "[[ytb/ai-engineer/transcripts/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]"
ideas: ["Ten yes-or-no checks beat one verdict", "Most agent steps don't need a frontier model"]
---
# An LLM judge trusts the agent's story over the tool results; seven yes-or-no checks caught twice the failed tools at 40x lower cost
Brian Kennedy, ZoomInfo · 12 min · [▶ watch](https://youtu.be/DQwcuXgAIA0)

**Context:** ZoomInfo's multi-agent platform runs customer-built go-to-market workflows, and one LLM judge checks every agent step before it moves on, redoes or stops. Kennedy, an engineer on that platform, audited the judge after it approved an email that was never sent.

**Questions**
- How often is an LLM judge actually right?
- Why does a judge approve work that the tool results show failed?
- What can replace one general "is this good?" judge across endless kinds of jobs?
- How do you swap a judge safely in production?

**Pitch:** An agent reported scheduling an email it had no tool to send, and the LLM judge approved it. Audited against 500 hand-checked production steps, the judge was right only 65% of the time, mostly because it believed the agent's confident summary over the tool results that showed failure. Instead of writing a custom judge per use case, ZoomInfo asks the same seven small yes-or-no questions of every step, answerable from the receipts, through the decision model Jev in one call, with probability thresholds and an LLM fallback for unsure cases. In shadow mode over 37,000 decisions it caught 623 failed tools to the LLM judge's 294, 10x faster and 40x cheaper.

## Claims
1. **Any model that grades another model's work can rubber-stamp a fabrication.** The agent invented a scheduled email and the judge approved it; code reviewers and eval graders have the same risk. [▶ 0:51](https://youtu.be/DQwcuXgAIA0?t=51)
2. **One general judge can tell whether work looks finished, not whether it is right.** "Right" differs per job, and customer-built workflows make the jobs nearly infinite. [▶ 3:19](https://youtu.be/DQwcuXgAIA0?t=199)
3. **The production LLM judge was right about 65% of the time.** It accepted more than one in four steps it should have sent back. [▶ 4:11](https://youtu.be/DQwcuXgAIA0?t=251)
4. **LLM judges believe the agent's story over the receipts.** Given both the confident summary and the failing tool results, the judge went with the summary. [▶ 5:03](https://youtu.be/DQwcuXgAIA0?t=303)
5. **Small yes-or-no questions answered from the evidence beat one big "is this good?".** The same short list works for every step, where tuning a general judge is a prompt project that never ends. [▶ 6:00](https://youtu.be/DQwcuXgAIA0?t=360)
6. **A decision model can answer the verdict and its reasons in one call.** Jev returns accept, redo or stop plus seven yes-or-no answers that pick redo vs stop and feed the agent's retry. [▶ 7:03](https://youtu.be/DQwcuXgAIA0?t=423)
7. **Probability thresholds let a cheap judge defer to an LLM only when unsure.** Accept at 30% or more, redo or stop at 5% or less, LLM judge in between, cutoffs set from labeled steps. [▶ 7:59](https://youtu.be/DQwcuXgAIA0?t=479)
8. **A new judge should run in shadow mode before it decides anything.** Both judges see every step, only the old one counts, and the disagreements show what each misses. [▶ 8:53](https://youtu.be/DQwcuXgAIA0?t=533)
   > "We had trusted our judge until we measured it. Measure yours."

## Concepts
- **judge**: a second model that checks each agent step and chooses move on, redo or stop (#1, #2)
- **story vs receipts**: the agent's own summary vs the tool results that record what actually ran (#4, #5)
- **typed question**: a yes-or-no question or a choice from a fixed list, answered with a probability per option (#5, #6)
- **shadow mode**: running a new judge on live traffic and logging its decisions without letting them act (#8)
- **post-condition check**: a tool-specific question, such as "was the message delivered?", added when a step called that tool (#6)

## How it works
```
instructions + input + receipts (each tool call, ok/failed) + agent report ─▶ Jev, one call
─▶ P(accept/redo/stop) + 7 yes/no answers ─▶ ≥30% accept · ≤5% redo/stop · between ─▶ LLM judge
```
Trade-off: generic questions skip job-specific quality, which post-condition checks per tool start to add back. Failure mode: about three in ten steps fall in the unsure band and still need the LLM.

## Evidence
- **#3 · own data:** 500 production steps regraded by a larger model and hand-checked; judge right 65%, 118 wrong accepts [▶ 4:11](https://youtu.be/DQwcuXgAIA0?t=251)
- **#6 · demo:** on the fake email, LLM judge accepted in ~2.5 s; Jev gave accept 0%, redo 97%, stop 3% in ~0.2 s [▶ 7:03](https://youtu.be/DQwcuXgAIA0?t=423)
- **#7 · own data:** Jev confident on about 7 of 10 of the 500 steps; caught 74 of the 82 bad accepts there [▶ 7:59](https://youtu.be/DQwcuXgAIA0?t=479)
- **#8 · own data:** 37,000 shadow decisions, 728 clearly failed tools: LLM judge caught 294, Jev 623; the fake-email step ran 1,081 times, LLM caught it once, Jev 876 times [▶ 8:53](https://youtu.be/DQwcuXgAIA0?t=533)
- **#8 · own data:** Jev 10x faster and 40x cheaper than the LLM judge [▶ 9:44](https://youtu.be/DQwcuXgAIA0?t=584)

## Takeaways
- An LLM judge reads the agent's claims as evidence, which means it inherits the agent's hallucinations unless it is forced to look at tool results.
- Pick one place where a model decides whether work is good and rewrite it as a few yes-or-no questions answerable from the evidence.
- Ship the new check in shadow mode next to the old one and read the cases where they disagree.
- Measure your judge against hand-checked labels before trusting it.
