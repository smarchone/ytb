---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Memory and learning

Agents that never learn repeat their mistakes, but raw logs go stale fast. Speakers have agents improve between runs: background jobs distill what happened into memory, and people improve the harness from traces and evals before anyone touches model weights.

## Agents should learn while they sleep

An agent that only remembers its current conversation repeats its mistakes. The idea is to learn between runs: background jobs review past runs, people's corrections and real outcomes, and distill them into memory the next run starts from.

- LangChain's proactive agents run nightly jobs that distill past runs, people's edits and rejections, real outcomes, and even silence when a draft is ignored, into memory, with cleanup passes so it doesn't over-learn from one-off feedback. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 11:57)
- At Monaco, real events like a booked meeting or a closed deal trigger candidate lessons, which are ranked and periodically promoted into shared sales memory. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 12:19)
- In the solo codebase, agents report what was painful after every deploy; scheduled agents then group the reports and fix the workflow overnight. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 55:35)
- At Databricks, an offline agent consolidates notes into shared memory while each agent proposes new memories on its own branch, and only what generalizes is merged back. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 8:46)
- At Anthropic, a dreaming pass over transcripts and notes fixed a misplaced landmark in a Pokémon agent's memory that had trapped it at the same spot, and more dreaming tokens built a wiki that, with search, beat search alone on a company's documents. ([[2026-11-25-1-000-claude-agents-formalized-fermat-s-last-theorem-lance-m|Martin]] 13:44)
- In a software factory, agents write every ruling into append-only records and never delete any, so the notes grow into a garbage dump another model has to prune. ([[2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga|Yegge]] 10:28)

See also: Shared memory deserves code review

## Shared memory deserves code review

Memory that one person's agent learns affects only that person; memory shared across a company affects everyone. The idea is to treat the two differently: personal memory updates freely, shared memory changes only through review by its owners.

- On LangChain's internal sales agent, used by hundreds of employees, personal memory updates freely, while org memory and shared skills change only through PR review by the owning team, and org memory wins on conflict. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 20:12)

See also: Agents should learn while they sleep

## Capture it raw now, let the agent sort it later

An agent that lacks a person's history guesses at what they mean, and writing that history up properly never happens. The idea is to capture context raw and cheaply, such as a spoken note at the end of each day, and store it where the agent can search it later, leaving the structuring to the agent when a question comes up.

- At Google DeepMind, a spoken end-of-day note to Antigravity, kept as markdown, let six months of work be summarized for a performance review in minutes. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 11:45)

See also: Agents should learn while they sleep

## Fix the harness before touching the weights

When an agent underperforms, the tempting fix is to retrain the model. The idea is to first improve everything around it, such as prompts, call patterns and tools, measured against evals and real traces, because those changes are cheaper, faster and easy to undo.

- Tuning a small decision model at UiPath, an automated search ran 14 hours against strong evals and found call patterns nobody would have guessed, raising ranking accuracy from 0.866 to 0.889, at LLM level. ([[2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst|Vikram & Bernstein]] 8:29)
- Looking across real deployments, weight updates prove hard to roll back when quality quietly collapses, so the advice is to fix the harness from production traces first. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 53:17)
- At Baseten, agents optimize GPU kernels only after profiling the whole workload, and keep just the changes that pass correctness and end-to-end speed checks. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 19:06)
- Against: in a benchmark of brute-force automated research, 153 runs across 18 models reached ~80% of the human record without inventing a single new method. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 23:40)

See also: Every new skill can break old behavior
