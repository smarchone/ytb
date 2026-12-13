---
type: topic
channel: ai-engineer
updated: 2026-12-13
---
# Agent Harness

**What does an agent need around the model?** Less than frameworks suggest, and less with every model generation.

## An agent is just a loop

**Strip any agent down and it's a loop: call the model, run its tools, feed results back.** Budgets, caching and permission checks wrap around that loop. Seeing it plainly shows which parts are generic and which are yours to build.

- **IBM live build:** the core is two nested loops. The inner one runs each tool the model asks for; the outer one is the conversation. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 18:48)
- **Cost controls on the same loop:** caching the history alone cut token spend 2–3x. Trimming large tool output and compacting before pricing tiers jump help too. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 33:29)
- **Swapping model and tools:** an offline model, then browser tools instead of coding tools, left the loop unchanged. Build the domain-specific parts; buy durable execution. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 53:56)
- **Vercel's Slack agent:** the loop was the easy part. The work went into reaching people where they chat, per-user permissions, and durable steps that free all compute while a session waits days for a human. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 6:09)

See also: Delete the scaffolding your model outgrew

## Delete the scaffolding your model outgrew

**Each model generation turns part of the harness into dead weight.** Special tools, long prompts and step-by-step instructions covered for weaker models; now they cost tokens and get in the way. Strip the harness back regularly and hand the model intent instead of steps.

- **Google DeepMind coding agent:** a rebuild every six months replaced 10–20 dedicated tools with one bash tool. On ~350 tasks it scored the same at about half the cost, because stronger models chain several commands per call. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 7:15)
- **1.5M-line solo codebase:** a CI check caps AGENTS.md at 21 lines. Architecture lives in 100+ decision records the agent looks up when needed. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 29:51)
- **Antigravity agent IDE:** the team dropped a design that queued small step-by-step instructions for weaker models. The agent now gets the full intent. ([[2026-12-05-judgement-is-the-last-job-ishaan-dey-google-deepmind|Dey]] 5:19)
- **Fivetran data stacks:** kept simple and defined in code on standard parts, so they improve as models do and agents can maintain them. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 26:35)
- **Five to ten parallel Antigravity agents:** prompts moved from file-by-file edits to context plus a definition of good (checks to run, evidence to show). Recurring retros drop limits written for older models. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 14:59)
- **A game's software factory:** each model generation's build grows slightly too big for it and becomes "trash mountain" the next must burn down. The factory is rebuilt about every two months; scaffolding loses to the bitter lesson. ([[2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga|Yegge]] 2:06)
- **Fermat's Last Theorem at Anthropic:** a thousand agents got only Git and a database. The lead agent built its own coordination tables within minutes, and stronger models kept smaller, more useful memory when told only that a directory exists. ([[2026-11-25-1-000-claude-agents-formalized-fermat-s-last-theorem-lance-m|Martin]] 2:53)
- **Diffusion's factories:** on Claude 4 they needed a hand-built contraption and huge token spend. Each release since makes them simpler: shorter skills, more general harnesses. ([[2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion|McCarthy]] 8:44)
- Against: **industrial quoting and video editing:** the systems that work still use fixed small steps, explicit domain rules and specialized tools, because models miss rules nobody wrote down. Quoting went from months to under a day that way. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 31:31)

See also: An agent is just a loop

## Long sessions rot: hand off to fresh workers

**Long agent sessions pile up context until quality drops.** Break long work into bounded phases, give each to a fresh worker with a clean context, and keep what must carry over in shared files, not the conversation.

- **120-step coding task:** split into 10 phases, each a fresh sub-agent with a short handoff note. Success rose from 29% to 85%. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 43:13)
- **Factory's orchestrator:** it never writes code; it hands all implementation to workers. A person can steer it any time without interrupting them. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 13:32)
- **Factory's weeks-long projects:** plans, specs, handoffs and team preferences live in a shared file system, so agents don't drift. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 16:07)
- **Long-running systems surveyed:** state lives outside the prompt and the model fetches slices, so each call stays small. Raw models degrade past ~800k tokens. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 8:06)
- Against: **the same survey:** swarms of fresh workers speed up parallel work, but on step-by-step work they only burn tokens. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 16:52)

## Give each agent one area to own

**Split agent work by area, one agent per area, and route new work to the agent that owns it.** Agents sharing a surface split their attention and collide; rigid graphs of agents don't generalize. An orchestrator or a trigger fans the work out by area and collects the reports.

- **Factory's workstreams:** a rule-bound graph of agents proved too rigid and too costly. The orchestrator now gets two instructions: delegate first, and give each agent an area to own, so new tasks go to the existing owner. ([[2026-12-12-earning-autonomy-from-missions-to-workstreams-luke-alvoeiro|Alvoeiro]] 6:33)
- **Composio's security and SRE swarms:** a cron or a deploy fans out one agent per surface, like Datadog or CloudTrail logs. Pattern agents follow one attack across surfaces to catch what single-surface agents miss. ([[2026-12-12-what-it-takes-to-run-a-company-on-agent-swarms-karan-vaidya|Vaidya]] 3:43)

See also: Long sessions rot: hand off to fresh workers

## Agents should write code, not tool calls

**Let the agent write a short program against typed tools instead of calling them one at a time.** Code is easier to inspect, constrain and improve than a stream of single calls.

- **After the move to one bash tool:** code mode is expected to return. Typed calls written as code can be watched and secured; raw bash can't. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 13:58)
- **Long-running systems surveyed:** agents that act through code edit their own notes, skills and sub-agent roles from run logs. They improve without new model weights. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 11:05)
- **Factory's Droid:** moving 150 Linear tickets one call at a time took ~30 model calls and 1M tokens. As one model-written program it took ~60k, and the model saw only whether each move worked. ([[2026-12-12-earning-autonomy-from-missions-to-workstreams-luke-alvoeiro|Alvoeiro]] 4:43)

See also: Delete the scaffolding your model outgrew

## Agent state belongs on the server

**Keep history, tools and compaction on the model server, and send only each turn's new input.** Resending the whole conversation every turn wastes network and cache. Stateful APIs keep history by ID, run search and shell tools server-side, and compact long sessions there, where models can be trained to do it well.

- **Codex on open models:** vLLM Agentic API rebuilds OpenAI's and Anthropic's stateful APIs over open models, with state in SQLite or Postgres. Codex fixed a bug through it on a home GPU, and its file search matched OpenAI's on three retrieval benchmarks. ([[2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b|Arceo]] 15:36)

See also: Long sessions rot: hand off to fresh workers

## Script the friction the agent keeps hitting

**When the agent hits the same friction twice, have it script the fix.** Exploring a site or API step by step every time is slow and unpredictable. Start with the simplest script, and grow it into a shared tool only when it keeps paying off.

- **Google DeepMind expenses:** the agent clicked through bank sites and reverse-engineered an expense API from pasted requests, then wrote CLIs that do the job in seconds. A bash helper for switching worktree previews grew into a CLI the team's agents now share. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 20:15)

See also: If it must always happen, don't prompt it

## Migrations deserve disposable skills

**Give a migration its own short-lived skill, and delete it when the migration is done.** Otherwise its instructions end up in the agent's permanent guidance and linger. Pair the skill with checks that define the end state.

- **JavaScript monorepo to Effect:** the before-to-after steps went into a temporary skill, paired with ban rules and deleted at the end. It used fewer tokens than permanent best-practice skills. ([[2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep|Poehnelt]] 14:34)

See also: If it must always happen, don't prompt it

## Fix the harness before touching the weights

**When an agent underperforms, improve the prompts, call patterns and tools before retraining.** Measured against evals and real traces, those changes are cheaper, faster and easy to undo.

- **UiPath decision model:** a 14-hour automated search against strong evals found call patterns nobody would have guessed. Ranking accuracy rose from 0.866 to 0.889, LLM level. ([[2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst|Vikram & Bernstein]] 8:29)
- **Real deployments:** weight updates are hard to roll back when quality quietly collapses. Fix the harness from production traces first. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 53:17)
- **Baseten GPU kernels:** agents optimize only after profiling the whole workload. They keep just the changes that pass correctness and end-to-end speed checks. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 19:06)
- Against: **brute-force research benchmark:** 153 runs across 18 models reached ~80% of the human record without inventing a single new method. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 23:40)

See also: Every new skill can break old behavior
