---
type: brief
video: Cyt3LU8TyNc
url: https://youtu.be/Cyt3LU8TyNc
title: "'Where is all the automation?' — Diogo Almeida, TypeSafe AI"
speaker: "Diogo Almeida, TypeSafe AI"
published: 2026-11-15
minutes: 23
cite: "[[ytb/ai-engineer/transcripts/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]"
ideas: ["Automation needs reliability, not brilliance", "Most agent steps don't need a frontier model", "Capture it raw now, let the agent sort it later", "Screen what agents read and what they do"]
---
# AI automates so little because it was trained to assist people, not to run unattended
Diogo Almeida, TypeSafe AI · 23 min · [▶ watch](https://youtu.be/Cyt3LU8TyNc)

**Context:** Models solve famous math problems yet can't be trusted with accounting. Almeida, who co-created the training method behind ChatGPT, now runs TypeSafe AI, which makes Jev, a model built for decisions inside software.

**Questions**
- Why is AI superhuman at some tasks and useless at others?
- What would a model need before it could run without supervision?
- What could software do with cheap, dependable judgment built in?

**Pitch:** Chat models were trained on human approval, so they excel when a person is there to check them. Automation needs something else: answers that are dependable every time, because software can't tell a brilliant answer from a silly one. Almeida argues for models trained for narrow, reliable decisions that code can call like any other function. That would add a new building block to software, from smarter agent memory to live security.

## Claims
1. **Today's language models are built for assistance, not automation.** Training on human feedback made them good at pleasing a person, who then has to check the result. [▶ 3:41](https://youtu.be/Cyt3LU8TyNc?t=221) [▶ 5:03](https://youtu.be/Cyt3LU8TyNc?t=303)
2. **Automation needs reliability more than flashes of genius.** If you can't tell the good answers from the bad, you can't leave the system alone. [▶ 9:16](https://youtu.be/Cyt3LU8TyNc?t=556)
   > "You get Einstein 95% of the time, but Mr. Bean 5% of the time."
3. **Training for the right task beats more data or computing power.** The big leaps came from choosing a better task, not a bigger model. [▶ 5:51](https://youtu.be/Cyt3LU8TyNc?t=351)
4. **Intelligence belongs inside software, not in a chatbot beside it.** A cheap decision model could act like a new logic gate, letting code use common sense. [▶ 10:33](https://youtu.be/Cyt3LU8TyNc?t=633) [▶ 13:55](https://youtu.be/Cyt3LU8TyNc?t=835)
5. **Agents should be able to search their whole history on every call.** Today's designs avoid it because changing the prompt wastes the model's cache. [▶ 15:58](https://youtu.be/Cyt3LU8TyNc?t=958) [▶ 16:47](https://youtu.be/Cyt3LU8TyNc?t=1007)
6. **Live AI security is a problem of speed and cost, not intelligence.** Spotting a bad action is easier than carrying one out, but the check must be fast and cheap enough to run every time. [▶ 18:19](https://youtu.be/Cyt3LU8TyNc?t=1099)
7. **Slop comes from pushing the cost of unreliable AI onto others.** Companies won't trust it with their own costly decisions, so they let readers do the filtering. [▶ 19:11](https://youtu.be/Cyt3LU8TyNc?t=1151) [▶ 20:08](https://youtu.be/Cyt3LU8TyNc?t=1208)

## Concepts
- **RLHF**: training a model on human ratings of its answers (#1)
- **KV cache**: the model's saved work on a prompt, lost when earlier text changes (#5)
- **decision model**: a model that returns a choice for code to use, rather than text for a person (#4)

## Evidence
- **#3 · study:** in the original RLHF work, by Almeida's account, a GPT-2-sized model trained for instructions matched what a vastly larger untrained one might do [▶ 8:09](https://youtu.be/Cyt3LU8TyNc?t=489)

## Takeaways
- A benchmark average hides the bad 5%, which means it can't tell you whether a task can run unattended.
- Break work into stages that can each be checked.
- Look for the fuzzy rules in your code that a small decision model could replace.
