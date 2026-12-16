---
type: topic
channel: ai-engineer
updated: 2026-12-16
---
# Agent Memory

**How does an agent stop repeating its mistakes?** It learns between runs, into memory that is kept clean and reviewed where it's shared.

## Agents should learn while they sleep

**Between runs, background jobs should distill what happened into memory the next run starts from.** An agent that only remembers its current conversation repeats its mistakes. The input is past runs, people's corrections and real outcomes.

- **LangChain's proactive agents:** nightly jobs distill past runs, people's edits and rejections, real outcomes, and even a draft being ignored. Cleanup passes stop it over-learning from one-off feedback. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 11:57)
- **Monaco's sales agents:** real events like a booked meeting or a closed deal trigger candidate lessons. The best are ranked and periodically promoted into shared sales memory. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 12:19)
- **Solo codebase:** agents report what was painful after every deploy. Scheduled agents group the reports and fix the workflow overnight. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 55:35)
- **Databricks:** each agent proposes new memories on its own branch, and an offline agent merges back only what generalizes. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 8:46)
- **Anthropic's Pokémon agent:** a dreaming pass over transcripts fixed a misplaced landmark in memory that had trapped it at one spot. More dreaming tokens built a wiki that, with search, beat search alone on a company's documents. ([[2026-11-25-1-000-claude-agents-formalized-fermat-s-last-theorem-lance-m|Martin]] 13:44)
- **A software factory's records:** agents write every ruling into append-only records and never delete any. The notes grow into a garbage dump another model has to prune. ([[2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga|Yegge]] 10:28)
- **Sonar's knowledge loop:** docs, specs, business decisions and lessons from past reviews and outages are collected, curated and fed to every agent. Coding agents get it right sooner, so PRs need fewer review rounds. ([[2026-12-10-building-a-safe-software-factory-andrew-finch-sonar|Finch]] 11:53)
- **Factory's workstreams:** agents keep memory and versioned skills in a shared folder and mine teammates' PRs and review comments into them. Weekly jobs turn acted-on comments into review guidelines; daily jobs trace reverts and new errors to the PRs that caused them. ([[2026-12-12-earning-autonomy-from-missions-to-workstreams-luke-alvoeiro|Alvoeiro]] 9:49)
- **Composio's swarms:** a person tagged before an agent acts replies with corrections. These are logged and turned into skills, like the company's writing style. ([[2026-12-12-what-it-takes-to-run-a-company-on-agent-swarms-karan-vaidya|Vaidya]] 17:12)
- **Cognition engineer's Slack agent:** every session from the channel shares one file store going back months. An end-of-day pass links related threads and consolidates notes, so memory stays small and searchable. ([[2026-12-14-do-it-all-with-devin-charlie-meyer-giovanni-d-antonio-cognit|Meyer & D'Antonio]] 10:24)
- Against: **local AI in production:** memory kept in markdown files bloats and contradicts itself over time. Real learning means updating a model for each user, which big cloud providers won't do. ([[2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic|Osman]] 48:38)
- **PostHog's scouts:** about 90 scheduled agents each watch one thing, like CI or customers about to leave. They were mediocre until they got long-term memory, kept in plain markdown files, and now improve over their first days. ([[2026-12-15-our-agents-shipped-6-000-prs-now-they-build-features-alex-le|Lebedev]] 17:46)

See also: Shared memory deserves code review

## Shared memory deserves code review

**Personal memory can update freely; memory shared across a company should change only through review.** One person's memory affects only them. Shared memory affects everyone, so its owners approve each change.

- **LangChain's internal sales agent:** hundreds of employees use it. Personal memory updates freely; org memory and shared skills change only through PR review by the owning team, and org memory wins on conflict. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 20:12)

See also: Agents should learn while they sleep

## Capture it raw now, let the agent sort it later

**Capture context raw and cheaply, and let the agent structure it when a question comes.** Without a person's history an agent guesses at what they mean, and a proper write-up never happens. A spoken note at the end of each day, stored where the agent can search it, is enough.

- **Google DeepMind daily notes:** a spoken end-of-day note to Antigravity, kept as markdown. Six months of work were summarized for a performance review in minutes. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 11:45)
- **Codex computer history:** once switched on, it logs which apps and documents you use. The agent learns habits from it and can find what you were reading earlier; private apps can be excluded. ([[2026-11-17-new-ways-of-working-with-codex-dominik-kundel-charlie-guo-op|Kundel & Guo]] 15:04)
- **TypeSafe's wish list for agents:** every new call should be able to search all past sessions, with a cheap model picking what matters. Today's agents avoid this because changing the prompt wastes the model's cache. ([[2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai|Almeida]] 16:47)

See also: Agents should learn while they sleep
