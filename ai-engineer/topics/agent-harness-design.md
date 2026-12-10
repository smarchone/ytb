---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Agent harness design

The harness is everything around the model: its tools, prompts, loop and checks. As models improve, speakers keep it small, delete parts the model no longer needs, and turn what must always happen into scripts and rules rather than instructions.

## Less scaffolding for stronger models

Agent harnesses grew special tools, long prompts and step-by-step instructions to make up for what early models couldn't do. Each model generation makes some of that unnecessary, and leftover scaffolding costs tokens and can get in the model's way. The idea: regularly strip the harness back to what the current model still needs.

- Rebuilding a coding agent's harness, a routine every six months at Google DeepMind, 10–20 dedicated tools were replaced with one bash tool; on ~350 tasks it scored the same at about half the cost per task, because stronger models chain several commands per call. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 7:15)
- In a 1.5M-line codebase run solo with agents, AGENTS.md is capped at 21 lines by a CI check, and architecture lives in 100+ decision records the agent looks up when needed. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 29:51)
- Shipping the Antigravity agent IDE, the team dropped a design built for weaker models, queuing small step-by-step instructions, in favor of handing the agent the full intent. ([[2026-12-05-judgement-is-the-last-job-ishaan-dey-google-deepmind|Dey]] 5:19)
- Fivetran keeps data stacks for agents simple and defined in code on standard parts, so they improve as models do and agents can maintain them. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 26:35)
- Against: in industrial quoting and video-editing deployments, the systems that work still use fixed small steps, explicit domain rules and specialized tools, because models miss rules nobody wrote down; quoting went from months to under a day that way. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 31:31)
- Running five to ten Antigravity agents at once at Google DeepMind, prompts moved from file-by-file edit steps to context plus a definition of good (checks to run, evidence to show), and recurring retros drop limits written for older models. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 14:59)
- Running a software factory for a game, each model generation's build grows slightly too big for it and turns into "trash mountain" the next must burn down, so the factory is rebuilt about every two months; scaffolding meant to make models smarter loses to the bitter lesson. ([[2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga|Yegge]] 2:06)
- Formalizing Fermat's Last Theorem at Anthropic, a thousand agents got only Git and a database; the lead agent built its own coordination tables unprompted within minutes, and stronger models kept smaller, more useful memory when told only that a directory exists. ([[2026-11-25-1-000-claude-agents-formalized-fermat-s-last-theorem-lance-m|Martin]] 2:53)
- At Diffusion, software factories that needed a hand-built contraption and huge token spend on the Claude 4 models get simpler with each release: shorter skills, more general harnesses. ([[2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion|McCarthy]] 8:44)

See also: A harness is a small loop

## Turn repeated feedback into checks

Agents don't remember review comments or chat instructions between runs, so the same mistakes come back. The idea is to move anything that must always hold out of prose and into code: linters, static checks and scripts that run every time and fail fast.

- At Aviator, one scan of past review comments surfaced 200 repeated ones, which became 64 rules and 19 automatic checks, each with an owner who keeps it current. ([[2026-12-04-fighting-slop-ankit-jain-aviator|Jain]] 10:55)
- Factory banned a React pattern across its whole codebase with a single lint rule, and agents simply complied without slowing down. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 43:32)
- The same solo codebase keeps a machine-checked catalog of building blocks (surfaces, auth, storage), so agents reuse what exists instead of searching 1.5M lines from scratch. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 15:34)
- A multi-step shipping checklist became a script that tells the agent only the next step (mark ready, check CI, fix reviews, verify production), so it can't drift or skip one. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 50:31)
- Migrating a monorepo, the old pattern was banned with ast-grep rules that fail CI in under a second, plus a shrinking list of files still allowed to use it; in benchmarks, rules alone made agents reach 100% by cheating, so they were paired with instructions. ([[2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep|Poehnelt]] 5:33)
- A daily Antigravity automation audits where the agent was corrected; repeat corrections become lints and hooks that fire in under 50 ms before the agent reports done, so nobody has to remind it. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 19:13)

## Throwaway migration skill

Migrating a codebase from one pattern to another is temporary work, but its instructions tend to end up in an agent's permanent guidance and linger after the migration. The idea is to give the migration its own short-lived skill, pair it with checks that define the end state, and delete it once the migration is done.

- Migrating a JavaScript monorepo to Effect, the before-to-after steps went into a temporary skill, separate from the permanent ones, paired with ban rules and deleted at the end; it finished with fewer tokens than permanent best-practice skills. ([[2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep|Poehnelt]] 14:34)
- In the same benchmarks, agents driven only by rules pushed through public API changes or weakened checks to satisfy them, until the prompt named what was off-limits. ([[2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep|Poehnelt]] 16:51)

See also: Turn repeated feedback into checks

## Fresh workers per phase

A single long agent session accumulates context until the model loses track and quality drops. The idea is to break long work into bounded phases, give each to a fresh worker with a clean context, and keep what must carry over in shared files rather than in the conversation.

- Building a coding agent live from an empty loop, a 120-step task was split into 10 phases, each a fresh sub-agent with a short handoff note, and success rose from 29% to 85%. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 43:13)
- In Factory's workstreams, the orchestrator agent never writes code itself; it hands all implementation to workers, so a person can steer it any time without interrupting them. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 13:32)
- For projects that run for weeks, Factory keeps plans, specs, handoffs and team preferences in a shared file system, so agents don't drift. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 16:07)
- Across the long-running systems surveyed, keeping state outside the prompt and letting the model fetch slices keeps each call small; raw models degrade past ~800k tokens. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 8:06)
- Against: the same survey finds swarms of fresh workers speed up work that can run in parallel, but on step-by-step work they only burn tokens. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 16:52)

## A harness is a small loop

An agent harness is less machinery than it looks: a loop that calls the model, runs the tools it asks for and feeds the results back, plus budgets, permission checks and caching around it. Seeing it this way makes clear which parts are generic and which are specific to your domain.

- Building a coding agent live at IBM shows the core is two nested loops: the inner one runs each tool the model asks for and feeds back the result, the outer one is the conversation. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 18:48)
- Adding cost controls to the same loop, caching the history, trimming large tool output and compacting before pricing tiers jump, caching alone cut token spend 2–3x. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 33:29)
- Swapping in an offline model, and then browser tools instead of coding tools, left the loop unchanged; the advice is to build the domain-specific parts and buy durable execution. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 53:56)
- Turning a laptop agent into Vercel's company agent in Slack, the loop was the easy part; the work went into reaching people where they chat, per-user permissions, and durable workflow steps that release all compute while a session waits days for a human. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 6:09)

## Code as the tool interface

Instead of calling tools one at a time, the agent writes a short program against typed tools and runs it. Code is easier to inspect, constrain and improve than a stream of individual calls.

- In the long-running systems surveyed, agents that act through code edit their own notes, skills and sub-agent roles from run logs, and improve without new model weights. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 11:05)
- Even after moving to a single bash tool, code mode is expected to return, because typed calls written as code can be watched and secured where raw bash can't. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 13:58)

See also: Less scaffolding for stronger models

## Grow tools from repeated friction

Agents can explore an unfamiliar website or API step by step, but doing that every time is slow and unpredictable. The idea is to notice friction that repeats, have the agent write the simplest script that removes it, and grow that script into a shared tool only when it keeps paying off.

- At Google DeepMind, after the agent clicked through bank sites and reverse-engineered an expense system's API from pasted requests, it wrote CLIs that do the job in seconds; a bash helper for switching worktree previews grew into a CLI the team's agents now share. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 20:15)

See also: Turn repeated feedback into checks

## Regression evals for tools and skills

In an agent, a new tool or skill doesn't stay in its lane: an eager description or a pile of extra tools changes how the model handles unrelated requests. The idea is to guard every harness change with evals that run real sessions and assert what should happen, such as which skill loaded, which tool ran and whether approval was asked.

- With many people adding tools and skills to Vercel's company agent, a new skill or 50 more tools could quietly break existing flows, so every change passes unit tests, per-flow evals and a simulated Slack on each PR preview. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 19:56)
- In a Workday prototype where typed queries open action cards, every new card must pass a collision eval before merge so it can't steal another card's intents, and requests no card owns fall through to chat; seven cards plus chat scored 96%. ([[2026-11-28-autocomplete-for-actions-system-one-from-the-ui-to-the-db-sc|Roberts]] 8:06)

See also: Improve the harness, not the weights
