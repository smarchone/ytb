---
type: topic
channel: ai-engineer
updated: 2026-12-09
---
# Agent safety and infrastructure

Agents now act faster than anyone can approve each step. Speakers stop asking for approval on every action: they set limits up front, make mistakes cheap to undo, and give agents isolated copies of the world to work in.

## Bounded autonomy

Asking a person to approve every agent action doesn't scale and trains people to click through. The idea is to set limits up front, a floor and a ceiling on what the agent may do, and to widen or narrow them based on what monitoring shows.

- In Anthropic's agent trust design, each agent's permissions grow when legitimate requests repeat and shrink when unused, but never beyond a ceiling a person has signed, with automatic monitoring in place of "allow" prompts. ([[2026-12-06-machine-trust-cj-avilla-anthropic|Avilla]] 16:16)
- With goal-seeking agents at LangChain, limits are stated explicitly ("optimize X given Y") and human approvals are removed gradually as an agent earns trust. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 16:34)
- Rolling out agents at Netflix, checks scale with the stakes, from reads, to writes that can be rolled back, to actions that can't be undone, like an org-wide email. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 16:40)
- In the solo codebase, an agent earns autonomy the way a person does, through good PRs, automatic checks and a limited blast radius, and moves up a level once its work gets approved every time. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 8:40)
- The live-built harness caps steps and tokens per task and intercepts destructive tools to ask the user, feeding a refusal back so the model asks what to do. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 27:46)

See also: Cap the blast radius

## Cap the blast radius

Agents will make mistakes; the question is how much one can break. The idea is to make mistakes cheap and contained: reversible launches, protected and tested backups, credentials out of reach, isolated environments, and a way to stop everything at once.

- The solo codebase keeps production secrets off agent machines, uses feature flags and tests restores of separate backups, after a case where an agent found a production token and dropped a database along with its untested backups. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 58:11)
- In Anthropic's trust design, credentials and networks are kept separate so every agent can be stopped at once without losing state, keys revoked, and a tighter limit pushed to all running agents. ([[2026-12-06-machine-trust-cj-avilla-anthropic|Avilla]] 23:16)
- During Netflix's rollout, limiting which connectors each role could use kept early conflicts down, as a fence to relax later rather than a fix. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 9:11)
- Running 30–50 agents on one machine caused port clashes, memory crashes and noisy measurements at Factory, so each worker gets its own cloud sandbox. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 52:30)

## Branch the whole working state

Agents get the most done when they can try several fixes at once and check them against reality, but reality is production. The idea is to give each agent a cheap copy-on-write branch of everything it touches, so experiments are realistic and the winners can be merged back.

- At Databricks, where agents merge constantly and pre-merge tests go stale, tables, compute, permissions, files and sandboxes are all branchable, so agents try up to 10 pipeline fixes in parallel instead of handing people theories. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 5:16)
- For security investigations, agents fork an incident along with its conversation, memory, files and even the target service, and chase competing theories without waiting for approval. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 15:19)

See also: Cap the blast radius
