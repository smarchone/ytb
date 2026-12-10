---
type: index
channel: ai-engineer
updated: 2026-12-10
generated: ytb.py render (from topics/*.md); edit the topic files, not this one
---
# AI Engineer

AI now writes most of the code, so speakers strip scaffolding, make mistakes cheap, and keep people for the calls that matter.

## Agent harness design
[[ytb/ai-engineer/topics/agent-harness-design|Agent harness design →]]

The harness is everything around the model: its tools, prompts, loop and checks. As models improve, speakers keep it small, delete parts the model no longer needs, and turn what must always happen into scripts and rules rather than instructions.

### Less scaffolding for stronger models
Agent harnesses grew special tools, long prompts and step-by-step instructions to make up for what early models couldn't do. Each model generation makes some of that unnecessary, and leftover scaffolding costs tokens and can get in the model's way. The idea: regularly strip the harness back to what the current model still needs. _(9 briefs)_

### Turn repeated feedback into checks
Agents don't remember review comments or chat instructions between runs, so the same mistakes come back. The idea is to move anything that must always hold out of prose and into code: linters, static checks and scripts that run every time and fail fast. _(5 briefs)_

### Throwaway migration skill
Migrating a codebase from one pattern to another is temporary work, but its instructions tend to end up in an agent's permanent guidance and linger after the migration. The idea is to give the migration its own short-lived skill, pair it with checks that define the end state, and delete it once the migration is done. _(1 brief)_

### Fresh workers per phase
A single long agent session accumulates context until the model loses track and quality drops. The idea is to break long work into bounded phases, give each to a fresh worker with a clean context, and keep what must carry over in shared files rather than in the conversation. _(3 briefs)_

### A harness is a small loop
An agent harness is less machinery than it looks: a loop that calls the model, runs the tools it asks for and feeds the results back, plus budgets, permission checks and caching around it. Seeing it this way makes clear which parts are generic and which are specific to your domain. _(2 briefs)_

### Code as the tool interface
Instead of calling tools one at a time, the agent writes a short program against typed tools and runs it. Code is easier to inspect, constrain and improve than a stream of individual calls. _(2 briefs)_

### Grow tools from repeated friction
Agents can explore an unfamiliar website or API step by step, but doing that every time is slow and unpredictable. The idea is to notice friction that repeats, have the agent write the simplest script that removes it, and grow that script into a shared tool only when it keeps paying off. _(1 brief)_

### Regression evals for tools and skills
In an agent, a new tool or skill doesn't stay in its lane: an eager description or a pile of extra tools changes how the model handles unrelated requests. The idea is to guard every harness change with evals that run real sessions and assert what should happen, such as which skill loaded, which tool ran and whether approval was asked. _(2 briefs)_

## Inference cost and speed
[[ytb/ai-engineer/topics/inference-cost-and-speed|Inference cost and speed →]]

Agents spend most of their money and time waiting on models. Speakers measure cost per finished task, send each step to the cheapest model that can do it, and only then work on raw speed.

### Route each step to the cheapest model
Most steps in an agent's work are simple, and sending them all to the largest model is slow and expensive. The idea is to match each step to the cheapest thing that can do it well: plain code, a small fast model, or the frontier model only when needed. _(6 briefs)_

### Measure cost per finished task
Accuracy alone hides how much an agent costs, and token prices hide how many tokens a task takes. The idea is to compare models and setups on what it costs, in money and time, to finish a task. _(2 briefs)_

### Speed changes what agents can do
Faster inference is usually treated as a convenience. The idea is that a large enough jump in speed changes what agents can be used for, moving them from background helpers into places where they act while a person or request is waiting. _(3 briefs)_

### Optimize the system before kernels
Low-level GPU speedups look good in isolation but often don't make a production system faster. The idea is to optimize from the top: routing first, then caching and context handling, and kernels last, measured end to end. _(1 brief)_

## Agent safety and infrastructure
[[ytb/ai-engineer/topics/agent-safety-and-infrastructure|Agent safety and infrastructure →]]

Agents now act faster than anyone can approve each step. Speakers stop asking for approval on every action: they set limits up front, make mistakes cheap to undo, and give agents isolated copies of the world to work in.

### Bounded autonomy
Asking a person to approve every agent action doesn't scale and trains people to click through. The idea is to set limits up front, a floor and a ceiling on what the agent may do, and to widen or narrow them based on what monitoring shows. _(6 briefs)_

### Cap the blast radius
Agents will make mistakes; the question is how much one can break. The idea is to make mistakes cheap and contained: reversible launches, protected and tested backups, credentials out of reach, isolated environments, and a way to stop everything at once. _(5 briefs)_

### Branch the whole working state
Agents get the most done when they can try several fixes at once and check them against reality, but reality is production. The idea is to give each agent a cheap copy-on-write branch of everything it touches, so experiments are realistic and the winners can be merged back. _(1 brief)_

### Act with the asker's permissions
A shared agent that runs on one service account is either too powerful for most of the people using it or too restricted to be useful. The idea is for the agent to act with the access of whoever is asking: each person connects their own accounts, and the framework, not the model, checks whose request it is before any tool runs. _(1 brief)_

### Secrets stay outside the sandbox
Agents run code they wrote themselves, read files persistently and can be told by a prompt to print their environment, so any credential inside their sandbox will eventually leak. The idea is to keep secrets out entirely: the harness holds them, the sandbox only runs commands, and outbound calls pass a proxy that adds the real credential for approved destinations. _(2 briefs)_

## AI code review
[[ytb/ai-engineer/topics/ai-code-review|AI code review →]]

Agents now open more pull requests than people can read. Speakers stop reading every diff: they score how risky a change is, let the safe ones through, and have people review the decisions and the evidence instead of the code.

### Risk-scored merge lanes
Not every pull request deserves the same attention. Instead of asking whether a change has problems, ask how bad it would be if it went wrong, and let that decide who looks at it: nobody, a reviewer, or a reviewer who also checks the plan. People's review time then goes where the risk is. _(2 briefs)_

### Review decisions, not diffs
Reading a diff line by line stops working when agents write the code: the changes are too large and too many. The idea is to move human review up a level, from the code to the intent, the decisions and the evidence that it works, and leave line-level checking to agents and automated checks. _(4 briefs)_

### Isolated critic
An agent that reviews its own work, or works alongside the agents it reviews, tends to approve it. The idea is to separate authoring from reviewing: a second agent, in its own context and with the goal of finding faults, judges the work. _(3 briefs)_

### Build the verifier first
When agents write most of the code, the limit on a project is how well you can tell whether that code works. The idea is to settle verification before building: tests the agent couldn't have shaped, independent versions that must agree, and checks the agent can run on its own work, then let the plan follow from what can be proven. _(3 briefs)_

### Yes-or-no checks over one verdict
An LLM judge asked whether an agent's step is good grades how finished it looks, and believes the agent's confident summary over the tool results it was given. The idea is to replace the one big question with a short, fixed list of yes-or-no questions answered from the evidence, which together decide whether to accept the step, retry it or stop. _(1 brief)_

## Humans and agents
[[ytb/ai-engineer/topics/humans-and-agents|Humans and agents →]]

When agents do the building, people's job shifts to judgment: what to build, what good looks like, and when to step in. Speakers also warn that always-on agents eat attention, so people have to protect it.

### Cheap building moves value to judgment
When agents make building cheap, producing software stops being the scarce part. The idea is that value moves to judgment: deciding what is worth building, what good looks like, and how to reach the people who need it. _(4 briefs)_

### Domain experts define what good looks like
In specialized work, whether an agent's output is good depends on knowledge only practitioners have. The idea is to put domain experts, not engineers, in charge of defining correctness: they write the evals, judge real traces and shape how the agent works. _(2 briefs)_

### Attention is the scarce resource
Agents that work in the background hand results back to people, and every interruption costs attention. The idea is to treat human attention as the limited resource: fewer, better-timed interruptions, delivered where people already work, and limits on how much agent work one person juggles. _(3 briefs)_

### Voice front, agent in the background
Agents take minutes to finish, but a voice conversation can't pause for minutes. The idea is to split the two: a fast voice model keeps the conversation going and hands slow work to a reasoning model or a remote agent through tool calls, then narrates the progress that streams back. _(1 brief)_

### Software factories for brownfield work
A software factory turns requests into shipped code with little human input, which works only when the target is already defined. The idea is to point factories at existing products, where usage, feedback and support tickets say what "the same, but faster, cheaper, safer" means, and keep new ideas in human-led discovery until it is clear what to build. _(1 brief)_

## Memory and learning
[[ytb/ai-engineer/topics/memory-and-learning|Memory and learning →]]

Agents that never learn repeat their mistakes, but raw logs go stale fast. Speakers have agents improve between runs: background jobs distill what happened into memory, and people improve the harness from traces and evals before anyone touches model weights.

### Offline dreaming memory
An agent that only remembers its current conversation repeats its mistakes. The idea is to learn between runs: background jobs review past runs, people's corrections and real outcomes, and distill them into memory the next run starts from. _(6 briefs)_

### Governed org memory
Memory that one person's agent learns affects only that person; memory shared across a company affects everyone. The idea is to treat the two differently: personal memory updates freely, shared memory changes only through review by its owners. _(1 brief)_

### Improve the harness, not the weights
When an agent underperforms, the tempting fix is to retrain the model. The idea is to first improve everything around it, such as prompts, call patterns and tools, measured against evals and real traces, because those changes are cheaper, faster and easy to undo. _(3 briefs)_

### Dump raw context for later recall
An agent that lacks a person's history guesses at what they mean, and writing that history up properly never happens. The idea is to capture context raw and cheaply, such as a spoken note at the end of each day, and store it where the agent can search it later, leaving the structuring to the agent when a question comes up. _(1 brief)_

## Enterprise context
[[ytb/ai-engineer/topics/enterprise-context|Enterprise context →]]

Inside companies, agents fail less from weak models than from bad context: conflicting sources, messy archives, no owner. Speakers treat the company's own structured data as the asset and give agents the same modeled data people use.

### Context is the moat
Models, harnesses and skills are available to every competitor. What isn't is a company's own knowledge: its records, relationships and past decisions. The idea is that this context, kept structured and current, is the lasting advantage. _(4 briefs)_

### Agents on the modeled warehouse
Wiring an agent straight into many business tools gives it overlapping sources that disagree. The idea is to give agents the same cleaned, joined and defined data that analysts use, with agent-friendly access on top, rather than a web of raw connectors. _(3 briefs)_

### Resolve source conflicts by authority
Two internal sources can both be correct and still give different answers, because they measure different things. Connecting both doesn't tell an agent which to trust. The idea is to decide by authority: who owns the fact, what each source actually measures, and who is asking. _(1 brief)_

### Ontology checks at tool steps
LLMs are probabilistic, so on their own they will sometimes state things that aren't true. The idea is to wrap them in logic: agree on a shared ontology of the domain's terms and relations, then check each tool call against it, the shape of its input before it runs and the truth of its output after. _(1 brief)_
