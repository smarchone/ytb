---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Agent Harness

The harness is everything around the model: the loop, its tools, prompts and handoffs. Speakers find it smaller than it looks and getting smaller, as each model generation makes some of it unnecessary.

## An agent is just a loop

Agent frameworks make the harness look like heavy machinery. Strip it down and it is a loop: call the model, run the tools it asks for, feed the results back. Budgets, caching and permission checks wrap around that loop, and seeing it this plainly shows which parts are generic and which are yours to build.

- Building a coding agent live at IBM shows the core is two nested loops: the inner one runs each tool the model asks for and feeds back the result, the outer one is the conversation. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 18:48)
- Adding cost controls to the same loop, caching the history, trimming large tool output and compacting before pricing tiers jump, caching alone cut token spend 2–3x. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 33:29)
- Swapping in an offline model, and then browser tools instead of coding tools, left the loop unchanged; the advice is to build the domain-specific parts and buy durable execution. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 53:56)
- Turning a laptop agent into Vercel's company agent in Slack, the loop was the easy part; the work went into reaching people where they chat, per-user permissions, and durable workflow steps that release all compute while a session waits days for a human. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 6:09)

See also: Delete the scaffolding your model outgrew

## Delete the scaffolding your model outgrew

Harnesses grew special tools, long prompts and step-by-step instructions to cover for what early models couldn't do. Each new generation turns some of that into dead weight that costs tokens and gets in the model's way. The habit is to strip the harness back regularly to what the current model still needs, and hand it intent instead of steps.

- Rebuilding a coding agent's harness, a routine every six months at Google DeepMind, 10–20 dedicated tools were replaced with one bash tool; on ~350 tasks it scored the same at about half the cost per task, because stronger models chain several commands per call. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 7:15)
- In a 1.5M-line codebase run solo with agents, AGENTS.md is capped at 21 lines by a CI check, and architecture lives in 100+ decision records the agent looks up when needed. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 29:51)
- Shipping the Antigravity agent IDE, the team dropped a design built for weaker models, queuing small step-by-step instructions, in favor of handing the agent the full intent. ([[2026-12-05-judgement-is-the-last-job-ishaan-dey-google-deepmind|Dey]] 5:19)
- Fivetran keeps data stacks for agents simple and defined in code on standard parts, so they improve as models do and agents can maintain them. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 26:35)
- Running five to ten Antigravity agents at once at Google DeepMind, prompts moved from file-by-file edit steps to context plus a definition of good (checks to run, evidence to show), and recurring retros drop limits written for older models. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 14:59)
- Running a software factory for a game, each model generation's build grows slightly too big for it and turns into "trash mountain" the next must burn down, so the factory is rebuilt about every two months; scaffolding meant to make models smarter loses to the bitter lesson. ([[2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga|Yegge]] 2:06)
- Formalizing Fermat's Last Theorem at Anthropic, a thousand agents got only Git and a database; the lead agent built its own coordination tables unprompted within minutes, and stronger models kept smaller, more useful memory when told only that a directory exists. ([[2026-11-25-1-000-claude-agents-formalized-fermat-s-last-theorem-lance-m|Martin]] 2:53)
- At Diffusion, software factories that needed a hand-built contraption and huge token spend on the Claude 4 models get simpler with each release: shorter skills, more general harnesses. ([[2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion|McCarthy]] 8:44)
- Against: in industrial quoting and video-editing deployments, the systems that work still use fixed small steps, explicit domain rules and specialized tools, because models miss rules nobody wrote down; quoting went from months to under a day that way. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 31:31)

See also: An agent is just a loop

## Long sessions rot: hand off to fresh workers

A single long agent session piles up context until the model loses track and quality drops. The fix is to break long work into bounded phases, give each to a fresh worker with a clean context, and keep what must carry over in shared files rather than in the conversation.

- Building a coding agent live from an empty loop, a 120-step task was split into 10 phases, each a fresh sub-agent with a short handoff note, and success rose from 29% to 85%. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 43:13)
- In Factory's workstreams, the orchestrator agent never writes code itself; it hands all implementation to workers, so a person can steer it any time without interrupting them. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 13:32)
- For projects that run for weeks, Factory keeps plans, specs, handoffs and team preferences in a shared file system, so agents don't drift. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 16:07)
- Across the long-running systems surveyed, keeping state outside the prompt and letting the model fetch slices keeps each call small; raw models degrade past ~800k tokens. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 8:06)
- Against: the same survey finds swarms of fresh workers speed up work that can run in parallel, but on step-by-step work they only burn tokens. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 16:52)

## Agents should write code, not tool calls

Instead of calling tools one at a time, the agent writes a short program against typed tools and runs it. Code is easier to inspect, constrain and improve than a stream of individual calls.

- Even after moving to a single bash tool, code mode is expected to return, because typed calls written as code can be watched and secured where raw bash can't. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 13:58)
- In the long-running systems surveyed, agents that act through code edit their own notes, skills and sub-agent roles from run logs, and improve without new model weights. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 11:05)

See also: Delete the scaffolding your model outgrew

## Good tools grow out of friction

Agents can explore an unfamiliar website or API step by step, but doing that every time is slow and unpredictable. The idea is to notice friction that repeats, have the agent write the simplest script that removes it, and grow that script into a shared tool only when it keeps paying off.

- At Google DeepMind, after the agent clicked through bank sites and reverse-engineered an expense system's API from pasted requests, it wrote CLIs that do the job in seconds; a bash helper for switching worktree previews grew into a CLI the team's agents now share. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 20:15)

See also: If it must always happen, don't prompt it

## Migrations deserve disposable skills

Migrating a codebase from one pattern to another is temporary work, but its instructions tend to end up in an agent's permanent guidance and linger after the migration. The idea is to give the migration its own short-lived skill, pair it with checks that define the end state, and delete it once the migration is done.

- Migrating a JavaScript monorepo to Effect, the before-to-after steps went into a temporary skill, separate from the permanent ones, paired with ban rules and deleted at the end; it finished with fewer tokens than permanent best-practice skills. ([[2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep|Poehnelt]] 14:34)

See also: If it must always happen, don't prompt it

## Fix the harness before touching the weights

When an agent underperforms, the tempting fix is to retrain the model. The idea is to first improve everything around it, such as prompts, call patterns and tools, measured against evals and real traces, because those changes are cheaper, faster and easy to undo.

- Tuning a small decision model at UiPath, an automated search ran 14 hours against strong evals and found call patterns nobody would have guessed, raising ranking accuracy from 0.866 to 0.889, at LLM level. ([[2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst|Vikram & Bernstein]] 8:29)
- Looking across real deployments, weight updates prove hard to roll back when quality quietly collapses, so the advice is to fix the harness from production traces first. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 53:17)
- At Baseten, agents optimize GPU kernels only after profiling the whole workload, and keep just the changes that pass correctness and end-to-end speed checks. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 19:06)
- Against: in a benchmark of brute-force automated research, 153 runs across 18 models reached ~80% of the human record without inventing a single new method. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 23:40)

See also: Every new skill can break old behavior
