---
type: brief
video: AnUH-wLTizU
url: https://youtu.be/AnUH-wLTizU
title: "I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind"
speaker: "Philipp Schmid, Google DeepMind"
published: 2026-12-07
minutes: 16
cite: "[[ytb/ai-engineer/transcripts/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]"
ideas: ["Delete the scaffolding your model outgrew", "Agents should write code, not tool calls", "Cheap tokens can still make an expensive agent"]
---
# Models eat the harness: one bash tool matches a 20-tool agent on score at half the cost
Philipp Schmid, Google DeepMind · 16 min · [▶ watch](https://youtu.be/AnUH-wLTizU)

**Context:** Coding agents grew 10–20 dedicated tools and long prompts to help weaker models. Schmid rebuilds his harness every six months, and this time kept one tool.

**Questions**
- Do agents still need dedicated tools, or is one shell enough?
- Why do harnesses with the same score differ in cost?
- What should evals measure next to accuracy?

**Pitch:** Coding agents grew 10-20 dedicated tools and long system prompts to help weaker models.
Schmid rebuilds his harness every six months and this time gave the agent a single bash tool. On
his ~350-task eval it scores the same as structured-tool harnesses at about half the cost, because
stronger models chain many commands in one call, often writing one Python script for every edit.
Accuracy-only evals hide this, so he argues for measuring tokens per task, and for deleting the
harness before the model makes it obsolete.

## Claims
1. **Models learn to route around a harness they don't need.** Post-training rewards results, not tool choice. [▶ 1:38](https://youtu.be/AnUH-wLTizU?t=98)
2. **One bash tool covers what 10-20 tools did.** Files, planning, memory, and sub-agents by calling itself. [▶ 4:11](https://youtu.be/AnUH-wLTizU?t=251)
3. **Equal scores hide a ~2x cost gap.** Harnesses differ in dollars per task, not in accuracy. [▶ 7:15](https://youtu.be/AnUH-wLTizU?t=435)
4. **The better the model, the more fewer tools pay off.** Stronger models chain more commands per bash call. [▶ 11:11](https://youtu.be/AnUH-wLTizU?t=671)
   > "Models will keep eating the harness."
5. **Token efficiency is the next eval axis.** 2027 is about tokens per task. [▶ 11:11](https://youtu.be/AnUH-wLTizU?t=671)
6. **Code mode over MCP may come back.** Typed calls can be watched and secured where bash can't. [▶ 13:58](https://youtu.be/AnUH-wLTizU?t=838)
   > "Give your model a computer, not a toolbox."

## Concepts
- **harness**: the tools, system prompt and loop around a model (#1, #2)
- **bash-only agent**: one tool running commands in a clean subshell, with async handles for long jobs (#2)
- **tokens per task**: his proposed second eval axis next to score (#3, #5)
- **code mode**: the model writes TypeScript or Python against typed tools instead of shell (#6)

## How it works
```
model ─▶ bash (subshell) ─▶ ripgrep reads + one inline Python script for all edits
long jobs ─▶ file handle the model polls · plans and memory ─▶ files · sub-agents ─▶ CLI calls itself
```
Trade-off: bash is opaque to security review. Failure mode: weaker models use bash one command at a time and gain nothing.

## Evidence
- **#2 · demo:** file tools take ~10 turns and ~10x the tokens of ~2 bash turns for the same change [▶ 1:38](https://youtu.be/AnUH-wLTizU?t=98)
- **#3 · benchmark:** own ~350 tasks, four harnesses, similar scores; bash + media viewer ~2x cheaper (one run per task) [▶ 7:15](https://youtu.be/AnUH-wLTizU?t=435)
- **#4 · benchmark:** 2.2-3.7 commands per bash call for the stronger model vs 1.3-1.8 for the older Flash [▶ 11:11](https://youtu.be/AnUH-wLTizU?t=671)

## Takeaways
- A complex harness doesn't fail on score; the model works around it, **which** means the cost shows up only in tokens.
- **Rebuild** the harness from scratch each model generation and delete what the model no longer needs.
- **Measure** cost per task next to accuracy when comparing harnesses.
