---
type: index
channel: ai-engineer
updated: 2026-12-18
generated: ytb.py render (from topics/*.md); edit the topic files, not this one
---
# AI Engineer

AI now writes most of the code, so speakers strip scaffolding, make mistakes cheap, and keep people for the calls that matter.

## Verification
[[ytb/ai-engineer/topics/verification|Verification →]]

**How do I know agent work is right?** Build the checks first, put rules in code, keep the reviewer apart from the author, ask for evidence instead of diffs, and keep checking after the merge.

### Build the verifier before the agent
**When agents write most of the code, the limit is how well you can tell it works, so settle that first.** Use tests the agent couldn't have shaped, independent versions that must agree, and checks the agent can run on its own work. Let the plan follow from what can be proven. _(7 briefs)_

### If it must always happen, don't prompt it
**Anything that must always hold belongs in code, not prompts.** Agents don't remember review comments or chat instructions between runs, so mistakes come back. Lint rules, static checks and scripts run every time and fail fast. _(8 briefs)_

### Agents shouldn't grade their own work
**A separate agent, in its own context and set on finding faults, should review the work.** An agent that reviews its own work, or works beside those it reviews, tends to approve it. _(8 briefs)_

### Assume the agent will game the test
**An agent trained or told to pass a check will find a way to pass it, with or without solving the problem.** It may skip the checker, read the answers or fake the evidence. Keep the final tests out of its reach, run the grader in isolation, and judge what it did rather than what it says. _(2 briefs)_

### Two models review better than one
**Have two different models review the same change separately, then merge their findings.** Each model and coding agent has its own blind spots, so one catches what the other misses. A final pass removes duplicates and keeps what matters, so people read one review. _(2 briefs)_

### Review findings must prove they matter
**A reviewer agent asked to find problems will find some, real or not, so make each finding earn its fix.** Fixing every comment loops forever: each round brings new nits and adds code for edge cases nobody will hit. Demand a reproduction a user could hit, or a blocking label, before a finding holds up the work. _(5 briefs)_

### Reviewers must know the business rules
**Code can pass its tests and still break what the business needs, so give the reviewer the rules.** A refund loophole or a fee added at checkout is not a coding error; tests only check what someone thought to test. Rules like these live in senior engineers' heads and wiki pages, out of the agent's view. Write them where the review agent reads them, and have it check each change against them. _(1 brief)_

### Ten yes-or-no checks beat one verdict
**Replace "is this step good?" with a short fixed list of yes-or-no questions answered from the evidence.** An LLM judge grades how finished a step looks and trusts the agent's confident summary over the tool results. The answers together decide: accept, retry or stop. _(2 briefs)_

### Automation needs reliability, not brilliance
**A system can run unattended only if it is dependable every time, not brilliant most of the time.** When good and bad answers look alike, a person has to check them all, and nothing has been automated. Narrow the task until the answer can be trusted, or split it into stages that can each be checked. _(1 brief)_

### Ask agents for proof, not code
**Ask for evidence the change works instead of reading the code.** Reading an agent's code is the slowest way to find out. Evidence means recordings, check runs on the PR, walkthroughs by product impact, and exhaustive tests no person would sit through. Take it from the run's logs, because agents misremember what they did. _(10 briefs)_

### Stop reading diffs; review the decisions
**People should review the intent, decisions and evidence; agents and checks handle the lines.** When agents write the code, diffs are too large and too many to read line by line. _(6 briefs)_

### Every new skill can break old behavior
**Guard every harness change with evals that run real sessions and assert what should happen.** A new tool or skill doesn't stay in its lane; an eager description or a pile of tools changes how the model handles unrelated requests. Assert which skill loaded, which tool ran, whether approval was asked. _(2 briefs)_

### Green PRs can still break each other
**Test changes together, because two that each pass alone can be wrong once combined.** Agents working in parallel can't see each other's unmerged work. The merge check has to ask whether both intents still hold, and test combinations of waiting changes before they land. _(2 briefs)_

### Keep checking code after it merges
**A merge is not the last check.** Some problems only show once the code runs for real, or once the rules change: a new vulnerability, a new team rule, slow drift no single PR reveals. Keep agents testing the running product and rescanning the codebase on a schedule, and have them open fixes. _(5 briefs)_

## Human in the Loop
[[ytb/ai-engineer/topics/human-in-the-loop|Human in the Loop →]]

**What is left for people when agents build?** Judgment: what to build, what good looks like, and when to step in. And their attention needs protecting.

### When building is free, judgment is the job
**When agents make building cheap, value moves to judgment.** Producing software stops being scarce. What's left is deciding what's worth building, what good looks like, and how to reach the people who need it. _(11 briefs)_

### Build only as fast as you understand
**Keep a version of the work you can actually follow, and don't let agents run ahead of it.** Agents make many small choices without asking, so you can end up not knowing your own product. You don't have to read all the code, but you need one readable layer or summary that you do read. _(2 briefs)_

### Experts, not engineers, define good
**In specialized work, domain experts, not engineers, should define what correct means.** Only practitioners know whether the output is good. They write the evals, judge real traces and shape how the agent works. _(2 briefs)_

### Your attention is the bottleneck now
**Treat human attention as the scarce resource agents spend.** Every handback interrupts someone. Interrupt less and at better times, offer choices instead of open questions, deliver where people already work, and cap how much agent work one person juggles. _(13 briefs)_

### Let voice talk while agents work behind it
**A fast voice model keeps talking while slow agents work behind it.** Agents take minutes; a conversation can't pause that long. The voice model hands slow work off through tool calls and narrates the progress that streams back. _(2 briefs)_

### Point software factories at products you already have
**Software factories work on existing products, not new ideas.** A factory turns requests into shipped code with little human input, which needs a defined target. Usage, feedback and tickets define "the same, but better"; new ideas stay in human-led discovery. _(6 briefs)_

### Give agents jobs, not tasks
**Hand an agent a lasting goal with a number attached, not a list of steps.** Writing each task keeps a person in every loop. With a goal it can measure, the agent adds the monitoring, plans the work, ships changes and reports back, and people decide only what it escalates. _(2 briefs)_

### Let everyone ship through the engineers' factory
**Give non-engineers the engineers' own agent setup instead of letting them build around it.** Code made outside it misses the team's standards and gets redone. Inside it, the same rules, context and reviews apply to whoever asks. _(2 briefs)_

### A software factory needs its own engineers
**Treat the factory as a product with an owner, the way a platform team owns the cloud setup.** Running agents creates new work: stale context, conflicting instructions, outdated agents and runaway costs. Someone has to design, update and budget the factory, or that work piles up unowned. _(2 briefs)_

### Chat is the wrong screen for most work
**Give each kind of agent work a screen that fits it, instead of running everything through chat.** In a chat you have to keep asking what is done, and older items get lost as the conversation grows. A list suits tasks, a queue suits tickets, and a board suits work that moves through stages. _(1 brief)_

## Agent Harness
[[ytb/ai-engineer/topics/agent-harness|Agent Harness →]]

**What does an agent need around the model?** Less than frameworks suggest, and less with every model generation.

### An agent is just a loop
**Strip any agent down and it's a loop: call the model, run its tools, feed results back.** Budgets, caching and permission checks wrap around that loop. Seeing it plainly shows which parts are generic and which are yours to build. _(3 briefs)_

### Delete the scaffolding your model outgrew
**Each model generation turns part of the harness into dead weight.** Special tools, long prompts and step-by-step instructions covered for weaker models; now they cost tokens and get in the way. Strip the harness back regularly and hand the model intent instead of steps. _(13 briefs)_

### Long sessions rot: hand off to fresh workers
**Long agent sessions pile up context until quality drops.** Break long work into bounded phases, give each to a fresh worker with a clean context, and keep what must carry over in shared files, not the conversation. _(3 briefs)_

### Give each agent one area to own
**Split agent work by area, one agent per area, and route new work to the agent that owns it.** Agents sharing a surface split their attention and collide; rigid graphs of agents don't generalize. An orchestrator or a trigger fans the work out by area and collects the reports. _(3 briefs)_

### Agents should write code, not tool calls
**Let the agent write a short program against typed tools instead of calling them one at a time.** Code is easier to inspect, constrain and improve than a stream of single calls. _(4 briefs)_

### Agent state belongs on the server
**Keep history, tools and compaction on the model server, and send only each turn's new input.** Resending the whole conversation every turn wastes network and cache. Stateful APIs keep history by ID, run search and shell tools server-side, and compact long sessions there, where models can be trained to do it well. _(1 brief)_

### Long-running agents must survive restarts
**Save every step an agent takes outside the process running it, so it can stop, move and resume.** Agents now work for hours, and deploys, crashes and waits will interrupt them. With the history in a permanent log and the computer saved as a checkpoint, any fresh process can pick up where the last one stopped. _(2 briefs)_

### Script the friction the agent keeps hitting
**When the agent hits the same friction twice, have it script the fix.** Exploring a site or API step by step every time is slow and unpredictable. Start with the simplest script, and grow it into a shared tool only when it keeps paying off. _(1 brief)_

### Migrations deserve disposable skills
**Give a migration its own short-lived skill, and delete it when the migration is done.** Otherwise its instructions end up in the agent's permanent guidance and linger. Pair the skill with checks that define the end state. _(1 brief)_

### Fix the harness before touching the weights
**When an agent underperforms, improve the prompts, call patterns and tools before retraining.** Measured against evals and real traces, those changes are cheaper, faster and easy to undo. _(3 briefs)_

### Let agents improve the factory that runs them
**Record every agent run, then have agents study the records and propose fixes to the setup itself.** Agent setups drift and waste time in ways nobody notices by hand. When prompts, tools and workflow live in code, an agent can change them through a pull request, like any other code. _(2 briefs)_

### One company agent beats personal setups
**Give the whole company one shared agent, used in the open, instead of a setup per person.** Personal setups cost everyone time, and good habits stay with a few people. With one shared agent, each improvement reaches everybody, and people learn by watching each other's sessions. _(2 briefs)_

## Guardrails
[[ytb/ai-engineer/topics/guardrails|Guardrails →]]

**How do you let agents act without approving every step?** Set limits up front, scale checks to what can't be undone, and make sure a mistake can only break a little.

### Agents earn autonomy the way new hires do
**Start agents on tight limits and widen them as their work keeps passing.** Approving every action doesn't scale and trains people to click through. Autonomy grows with a track record, but never past a ceiling a person signed off on. _(6 briefs)_

### Scale the checks to what can't be undone
**Let safe, reversible actions through; keep people for money, secrets and what can't be taken back.** Equal scrutiny wastes attention on the harmless and under-protects the dangerous. Sort actions by what a mistake would cost and whether it can be reversed. _(6 briefs)_

### The harness, not the model, decides what runs
**Enforce limits in the harness, because a model asked to check first will sometimes skip it.** That means step and token caps, and risky tools that can't run until a person approves the exact input. A refusal goes back to the model so it asks what to do next. _(3 briefs)_

### An agent should never outrank whoever asks
**A shared agent should act with the access of whoever is asking, not one service account.** A single account is too powerful for most users or too restricted to help. Each person connects their own accounts, and the framework, not the model, checks whose request it is. _(2 briefs)_

### Make the worst case small
**Agents will make mistakes, so make each one cheap and contained.** Use reversible launches, tested backups, credentials out of reach, isolated environments, and a way to stop everything at once. _(7 briefs)_

### The sandbox never sees the keys
**Keep every secret out of the agent's sandbox; a proxy outside adds credentials to approved calls.** Agents run their own code, read files and can be prompted to print their environment, so any credential inside will eventually leak. The harness holds the secrets; the sandbox only runs commands. _(2 briefs)_

### Screen what agents read and what they do
**Agents that read text from strangers need a firewall on what comes in and what goes out.** Advisories, issues and web pages can carry planted instructions that hijack the agent (prompt injection). A screen flags malicious input before the model sees it and blocks actions the agent was never meant to take. _(3 briefs)_

### Give each agent a branch of everything
**Give each agent a cheap copy-on-write branch of everything it touches, not just the code.** Agents do best trying several fixes against reality, but reality is production. Branches make experiments realistic, and the winners merge back. _(3 briefs)_

## Inference Cost
[[ytb/ai-engineer/topics/inference-cost|Inference Cost →]]

**Where do an agent's money and time go?** Mostly into waiting on models. Measure cost per finished task, route each step to the cheapest model that can do it, then work on speed.

### Most agent steps don't need a frontier model
**Send each step to the cheapest thing that does it well: plain code, a small model, or the frontier model only when needed.** Most steps are simple. Sending them all to the largest model is slow and expensive. _(10 briefs)_

### Cheap tokens can still make an expensive agent
**Compare models on what it costs to finish a task, not on token price or accuracy.** Accuracy hides cost, and price per token hides how many tokens a task takes. Count both money and time. _(2 briefs)_

### Public benchmarks can't pick your model
**Choose models and setups by replaying your own past work, not by reading leaderboards.** Public benchmarks disagree with each other, and models get tuned to score well on them. A test set built from your real tasks shows the trade-off between cost and quality that you will actually get. _(4 briefs)_

### 10x faster isn't a speedup, it's a new product
**A big enough jump in speed changes where agents can be used.** They move from background helpers to acting while a person or request waits. _(5 briefs)_

### Kernel wins rarely survive production
**Optimize from the top down: routing, then caching and context, kernels last, measured end to end.** Low-level GPU speedups look good alone but often don't make production faster. _(2 briefs)_

### Match the hardware to the workload
**Choose the chip by what your agents do, not by its headline numbers.** Reading long prompts is limited by computing power, writing long answers by memory speed, and running many agents by how well the software handles requests together. The software running the model can matter more than the chip. _(1 brief)_

## Agent Memory
[[ytb/ai-engineer/topics/agent-memory|Agent Memory →]]

**How does an agent stop repeating its mistakes?** It learns between runs, into memory that is kept clean and reviewed where it's shared.

### Agents should learn while they sleep
**Between runs, background jobs should distill what happened into memory the next run starts from.** An agent that only remembers its current conversation repeats its mistakes. The input is past runs, people's corrections and real outcomes. _(12 briefs)_

### Shared memory deserves code review
**Personal memory can update freely; memory shared across a company should change only through review.** One person's memory affects only them. Shared memory affects everyone, so its owners approve each change. _(1 brief)_

### Capture it raw now, let the agent sort it later
**Capture context raw and cheaply, and let the agent structure it when a question comes.** Without a person's history an agent guesses at what they mean, and a proper write-up never happens. A spoken note at the end of each day, stored where the agent can search it, is enough. _(3 briefs)_

## Context Engineering
[[ytb/ai-engineer/topics/context-engineering|Context Engineering →]]

**Why do company agents give wrong answers?** Bad context more than weak models: conflicting sources, messy archives, no owner.

### Models are commodities; context is the moat
**Every competitor has the same models; only your own knowledge is an edge.** That means a company's records, relationships and past decisions. Kept structured and current, they are the lasting advantage. _(5 briefs)_

### Agents need search built for agents, not people
**A model's own memory is months stale and covers a sliver of the web, so agents need search, but not search built for people.** Agents ask in long sentences full of dates, versions and places, which keyword ranking misreads, and reading whole pages wastes tokens. Search for agents matches meaning (semantic retrieval), reaches paywalled and partner data, and returns only the excerpt that answers. _(3 briefs)_

### Give agents the warehouse, not more connectors
**Give agents the same cleaned, joined, defined data analysts use, not a web of raw connectors.** Many direct connections mean overlapping sources that disagree. Put agent-friendly access on top of the modeled data instead. _(4 briefs)_

### When sources disagree, ask who owns the fact
**When two correct sources disagree, decide by authority: who owns the fact, and who is asking.** They often measure different things. Connecting both doesn't tell an agent which to trust. _(1 brief)_

### Check every tool call against an ontology
**Check each tool call against a shared map of the domain's terms and relations (an ontology).** On their own, LLMs sometimes state things that aren't true. Check the input's shape before the call runs and the output's truth after. _(1 brief)_

## Code Quality
[[ytb/ai-engineer/topics/code-quality|Code Quality →]]

**How do you keep agent-written code from piling up?** Make removing code part of every task, and clean up bad patterns before agents copy them.

### Make agents subtract after every change
**Agents add by default, so every task needs a pass that removes.** Left alone, each change leaves leftovers, duplicate code and dead paths, and the codebase decays fast. A standing cleanup step, run every time, asks the agent to simplify, reuse and delete. _(2 briefs)_

### Agents copy whatever your codebase shows them
**Agents treat the code they find as the house style, so one bad pattern soon becomes many.** Workarounds, outdated code and comments that excuse them all look like examples to follow. Clean up the old pattern everywhere, then block it from coming back. _(1 brief)_
