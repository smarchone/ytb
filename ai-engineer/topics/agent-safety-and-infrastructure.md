---
type: topic
channel: ai-engineer
updated: 2026-12-10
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
- In Vercel's eve framework, chosen tools carry an approval policy the framework enforces: the model can call the tool, but nothing runs until a person approves the input shown in Slack. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 38:34)

See also: Cap the blast radius

## Cap the blast radius

Agents will make mistakes; the question is how much one can break. The idea is to make mistakes cheap and contained: reversible launches, protected and tested backups, credentials out of reach, isolated environments, and a way to stop everything at once.

- The solo codebase keeps production secrets off agent machines, uses feature flags and tests restores of separate backups, after a case where an agent found a production token and dropped a database along with its untested backups. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 58:11)
- In Anthropic's trust design, credentials and networks are kept separate so every agent can be stopped at once without losing state, keys revoked, and a tighter limit pushed to all running agents. ([[2026-12-06-machine-trust-cj-avilla-anthropic|Avilla]] 23:16)
- During Netflix's rollout, limiting which connectors each role could use kept early conflicts down, as a fence to relax later rather than a fix. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 9:11)
- Running 30–50 agents on one machine caused port clashes, memory crashes and noisy measurements at Factory, so each worker gets its own cloud sandbox. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 52:30)
- At Amp, changes ship constantly in tiny steps: logging first, then a small push the agent watches for an hour, or a shadow system that compares results case by case. ([[2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp|Slack]] 7:28)

See also: Secrets stay outside the sandbox

## Branch the whole working state

Agents get the most done when they can try several fixes at once and check them against reality, but reality is production. The idea is to give each agent a cheap copy-on-write branch of everything it touches, so experiments are realistic and the winners can be merged back.

- At Databricks, where agents merge constantly and pre-merge tests go stale, tables, compute, permissions, files and sandboxes are all branchable, so agents try up to 10 pipeline fixes in parallel instead of handing people theories. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 5:16)
- For security investigations, agents fork an incident along with its conversation, memory, files and even the target service, and chase competing theories without waiting for approval. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 15:19)

See also: Cap the blast radius

## Act with the asker's permissions

A shared agent that runs on one service account is either too powerful for most of the people using it or too restricted to be useful. The idea is for the agent to act with the access of whoever is asking: each person connects their own accounts, and the framework, not the model, checks whose request it is before any tool runs.

- Vercel's company agent asks each person in a Slack thread to connect their own Notion or GitHub; a colleague who joins someone else's thread gets their own sign-in prompt, not the first person's access. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 11:46)

See also: Bounded autonomy

## Secrets stay outside the sandbox

Agents run code they wrote themselves, read files persistently and can be told by a prompt to print their environment, so any credential inside their sandbox will eventually leak. The idea is to keep secrets out entirely: the harness holds them, the sandbox only runs commands, and outbound calls pass a proxy that adds the real credential for approved destinations.

- Vercel's eve keeps the agent loop and credentials in serverless functions and sends only commands into the sandbox; calls that need a token, like GitHub, go through a proxy outside the sandbox that injects it. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 19:00)
- Gemini Managed Agents give the sandbox only dummy tokens; an egress proxy swaps in the real value on calls to each credential's allow-listed domains, so a prompt injection gets nothing and tokens rotate without touching the agent. ([[2026-12-09-afk-engineering-part-2-gemini-managed-agents-philipp-schmid|Schmid]] 29:47)

See also: Cap the blast radius
