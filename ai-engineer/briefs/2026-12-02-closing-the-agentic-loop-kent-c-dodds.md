---
type: brief
video: Zo4hSRXD1Ww
url: https://youtu.be/Zo4hSRXD1Ww
title: "Closing the Agentic Loop — Kent C. Dodds"
speaker: "Kent C. Dodds, Kody"
published: 2026-12-02
minutes: 63
cite: "[[ytb/ai-engineer/transcripts/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]"
ideas: ["Delete the scaffolding your model outgrew", "If it must always happen, don't prompt it", "Agents earn autonomy the way new hires do", "Scale the checks to what can't be undone", "Make the worst case small", "Agents should learn while they sleep"]
---
# Autonomous coding agents scale to a 1.5M-line codebase when primitives, deterministic ship loops and friction logs close the loop
Kent C. Dodds, Kody · 63 min · [▶ watch](https://youtu.be/Zo4hSRXD1Ww)

**Context:** Dodds runs a 1.5M-line codebase alone with coding agents, which bloat code, forget steps and can break production quietly.

**Questions**
- What earns an agent the right to merge on its own?
- How do you steer agents in a huge codebase with a tiny AGENTS.md?
- How do you make agent mistakes cheap?

**Pitch:** Managing a massive codebase solo with coding agents breaks down when agents bloat code, forget workflow steps, or break production silently. Dodds argues that earning autonomy rests on the same three pillars used to manage human teams: good PRs up front, automated verification, and a bounded production blast radius. In Kody, he pairs a YAML catalog of codebase primitives, architectural decision records, and a CI-capped 21-line `AGENTS.md` with a deterministic tick-based Ship PR script, risk-gated merges, feature flags, and post-ship friction logs. The result is a self-improving loop where agents ship and clean up overnight while the human focuses on product and architectural decisions.

## Claims
1. **Earning agent autonomy rests on three pillars: good PRs, automated verification, and bounded blast radius.** Graduate agents to the next level of abstraction once you find yourself approving their work every time. [▶ 8:40](https://youtu.be/Zo4hSRXD1Ww?t=520)
2. **A machine-checked primitives catalog is the most critical artifact for steering agents in a large codebase.** Mapping surfaces, auth, runtime, and storage in YAML lets agents reuse, extend, or combine existing building blocks instead of searching millions of lines from scratch. [▶ 15:34](https://youtu.be/Zo4hSRXD1Ww?t=934)
3. **Keep `AGENTS.md` tiny and put architectural context in ADRs linked to primitives.** Enforcing a 21-line CI limit on `AGENTS.md` prevents context bloat while ADRs record trade-offs and consequences agents can reference directly. [▶ 29:51](https://youtu.be/Zo4hSRXD1Ww?t=1791)
4. **Classify PRs as one-way or two-way doors to gate autonomous merging.** Reversible two-way doors auto-merge once CI is green; one-way doors touching auth, secrets, billing, or destructive migrations wait for human review. [▶ 40:42](https://youtu.be/Zo4hSRXD1Ww?t=2442)
5. **Use the PR template for progressive disclosure rather than front-loading every rule.** Requiring cleanup checks, manual verification notes, and a system diagram of touched primitives prompts agents to delete dead code and simplify designs right before opening a PR. [▶ 42:30](https://youtu.be/Zo4hSRXD1Ww?t=2550)
6. **Move multi-step agent skills into deterministic state-machine scripts wherever possible.** A tick-based Ship PR script tells the agent the single next step—marking ready, checking CI, fixing reviews, verifying production health—so it doesn't drift or waste tokens. [▶ 50:31](https://youtu.be/Zo4hSRXD1Ww?t=3031)
   > "Agents are slow, they're unreliable, they're non-deterministic by their nature... so as much as possible want to take the stuff that you're asking them to do and get it into a script somewhere, so that it is reliable."
7. **Have agents file friction logs after every deploy so the workflow improves itself overnight.** Agents won't spontaneously fix painful dev workflows unless asked what was hard and what wasted context; scheduled agents then cluster and fix those friction reports. [▶ 55:35](https://youtu.be/Zo4hSRXD1Ww?t=3335)
8. **Feature flags and tested, off-volume backups make autonomous agent mistakes cheap.** Feature flags turn risky launches into two-way doors, while removing `.env` files from agent machines and testing restores prevents accidental production wipes. [▶ 58:11](https://youtu.be/Zo4hSRXD1Ww?t=3491)

## Concepts
- **primitives catalog**: a YAML map of reusable system building blocks (surfaces, auth, runtime, storage, UI components) with links to code, docs, and ADRs (#2, #5)
- **ADR (Architectural Decision Record)**: a markdown record of context, decision, consequences, and status (`accepted` or `superseded`) written with agents (#3)
- **two-way vs. one-way door**: reversible changes that can auto-merge versus hard-to-undo changes that require human sign-off (#4, #8)
- **progressive disclosure**: surfacing rules at the moment of action—such as inside a PR template—instead of loading them all into initial context (#5)
- **friction log**: a post-deploy report where the agent documents workflow pain, slow tests, or unnecessary context so background agents can fix them (#7)

## How it works
```
human + agent ─▶ primitives.yaml + ADRs ─▶ implementer agent ─▶ PR template (door, cleanup, diagram)
  ─▶ deterministic Ship PR tick loop (CI, AI review, risk-gated merge, prod health check)
  ─▶ friction log + Sentry/user bugs ─▶ overnight fixer agents (product calls queued for human)
```
Trade-off: upfront discipline to maintain schemas, flags, and cleanup scripts. Failure mode: agents left with prod credentials or unpruned tests and superseded ADRs slowly corrupting the repo.

## Evidence
- **#1 · own data:** Solo-managed 1.5M-line codebase (3M lines shipped, ~1.5M deleted) built in a few months on ~$20–25k in tokens, including adding org support over a weekend [▶ 11:39](https://youtu.be/Zo4hSRXD1Ww?t=699)
- **#3 · own data:** Over 100 ADRs accumulated in Kody alongside an `AGENTS.md` hard-capped at 21 lines by static CI checks [▶ 29:51](https://youtu.be/Zo4hSRXD1Ww?t=1791)
- **#7 · demo:** An agent working on another feature spotted `expires [object Object]` in a table and filed a structured friction issue with repro steps and a fix plan [▶ 1:00:06](https://youtu.be/Zo4hSRXD1Ww?t=3606)
- **#8 · study:** Pocket OS lost its production database when an agent aiming at staging found a prod token in another file and dropped the volume holding both the DB and its untested backups [▶ 58:11](https://youtu.be/Zo4hSRXD1Ww?t=3491)

## Takeaways
- Agent autonomy is a management problem, **which** means clear primitives, PR contracts, and blast-radius controls matter more than prompt tricks.
- Asking agents to report friction after every deploy turns one-off pain into a compounding loop, **which** keeps documentation and tooling from rotting.
- **Cap** `AGENTS.md` in CI and move process checklists into deterministic scripts that hand agents one step at a time.
- **Separate** production secrets from agent environments and test backup restores before letting agents auto-merge.
