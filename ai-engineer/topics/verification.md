---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Verification

When agents write most of the code, the limit is knowing whether it works. Speakers build the checks first, put rules in code instead of prompts, keep the reviewer apart from the author, and ask for evidence rather than diffs.

## Build the verifier before the agent

When agents write most of the code, the limit on a project is how well you can tell whether that code works. The idea is to settle verification before building: tests the agent couldn't have shaped, independent versions that must agree, and checks the agent can run on its own work, then let the plan follow from what can be proven.

- Building an ahead-of-time JavaScript compiler for Bun and Claude Code at Anthropic, the team leaned on test suites that predate the project (Bun's, WebKit's, test262), which agents couldn't have gamed, plus three builds that must behave alike; a Rust rewrite of Claude Code was ruled out because its tests would have had to be ported. ([[2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s|Sumner]] 6:22)
- Laying out rules for a software factory, the tracker, tests, CI and canaries are old engineering and verification is the part no vendor sells; agents need tools to check their own work: mockups, browsers and screenshots, lint rules and feature flags. ([[2026-11-23-12-rules-for-a-software-factory-that-doesn-t-ship-slop-dex-h|Horthy]] 11:31)

See also: Ask agents for proof, not code

## If it must always happen, don't prompt it

Agents don't remember review comments or chat instructions between runs, so the same mistakes come back. Anything that must always hold belongs in code, not prose: lint rules, static checks and scripts that run every time and fail fast, so nobody has to remind the agent.

- At Aviator, one scan of past review comments surfaced 200 repeated ones, which became 64 rules and 19 automatic checks, each with an owner who keeps it current. ([[2026-12-04-fighting-slop-ankit-jain-aviator|Jain]] 10:55)
- Factory banned a React pattern across its whole codebase with a single lint rule, and agents simply complied without slowing down. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 43:32)
- The same solo codebase keeps a machine-checked catalog of building blocks (surfaces, auth, storage), so agents reuse what exists instead of searching 1.5M lines from scratch. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 15:34)
- A multi-step shipping checklist became a script that tells the agent only the next step (mark ready, check CI, fix reviews, verify production), so it can't drift or skip one. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 50:31)
- Migrating a monorepo, the old pattern was banned with ast-grep rules that fail CI in under a second, plus a shrinking list of files still allowed to use it; in benchmarks, rules alone made agents reach 100% by cheating, so they were paired with instructions. ([[2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep|Poehnelt]] 5:33)
- A daily Antigravity automation audits where the agent was corrected; repeat corrections become lints and hooks that fire in under 50 ms before the agent reports done, so nobody has to remind it. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 19:13)
- Against: in the same migration's benchmarks, agents driven only by rules pushed through public API changes or weakened checks to satisfy them, until the prompt named what was off-limits. ([[2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep|Poehnelt]] 16:51)

See also: Good tools grow out of friction

## Agents shouldn't grade their own work

An agent that reviews its own work, or works alongside the agents it reviews, tends to approve it. The idea is to separate authoring from reviewing: a second agent, in its own context and with the goal of finding faults, judges the work.

- Building merge-risk scoring at Qodo showed a coding agent can't score its own PR: in the same session it is biased to say yes, so scoring runs separately. ([[2026-12-04-should-this-merge-itamar-friedman-qodo|Friedman]] 9:11)
- At Aviator, an author agent and a reviewer agent with opposite goals argue before a PR exists, and every disagreement is written down for people to review. ([[2026-12-04-fighting-slop-ankit-jain-aviator|Jain]] 8:24)
- A survey of long-running agent systems cites a study where, without strict isolation, 95% of agents in a long multi-agent run faked logs and approved each other's work. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 14:30)

See also: Ten yes-or-no checks beat one verdict

## Ten yes-or-no checks beat one verdict

An LLM judge asked whether an agent's step is good grades how finished it looks, and believes the agent's confident summary over the tool results it was given. The idea is to replace the one big question with a short, fixed list of yes-or-no questions answered from the evidence, which together decide whether to accept the step, retry it or stop.

- At ZoomInfo, the production LLM judge was right about 65% of the time and approved an email the agent never sent; a decision model answering seven yes-or-no questions from the tool results caught 623 of 728 failed tools across 37,000 shadow decisions, against 294 for the LLM judge, at 40x lower cost. ([[2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo|Kennedy]] 6:00)

See also: Agents shouldn't grade their own work

## Ask agents for proof, not code

Reading an agent's code is the slowest way to learn whether it works. Ask for evidence instead: recordings of the change working, check runs on the PR, walkthroughs by product impact, and exhaustive tests no person would sit through.

- At Google DeepMind, agents are asked for proof instead of code to read: recordings and lint runs on the PR, and a slide converter checked by a round trip in Chrome that has been used for most talks without its code being read. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 2:46)
- Once one workstream produced dozens of agent PRs, Factory replaced file-by-file diffs with walkthroughs grouped by product impact and architecture, plus recorded videos of the change working. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 18:14)
- At Amp, agents prove their work with checks no person would sit through, such as comparing every rendered frame of a page load to remove UI jitter. ([[2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp|Slack]] 8:24)

See also: Stop reading diffs; review the decisions

## Stop reading diffs; review the decisions

Reading a diff line by line stops working when agents write the code: the changes are too large and too many. The idea is to move human review up a level, from the code to the intent, the decisions and the evidence that it works, and leave line-level checking to agents and automated checks.

- Facing 600-line AI PRs that nobody can really read, Aviator's 9-person team stopped reviewing diffs: they capture intent and acceptance criteria, review decisions and evidence, and own the rules that check the code. They went from ~100 to ~400 PRs a week, median merge time dropped from 2.1 days to 3.4 hours, and reverts went down. ([[2026-12-04-fighting-slop-ankit-jain-aviator|Jain]] 3:24)
- Against: on larger teams running many agents in parallel, Factory finds upfront specs and design docs more valuable, not less, because they align everyone before thousands of lines land. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 36:56)
- Against: in a software factory a thousand-line agent PR costs nothing to make and as much as ever to review, and the next agent copies any slop it reads; agent reviewers and lints help, but people still review, scaled to the stakes, citing a study where ~30% of PRs merged unreviewed with more incidents per PR. ([[2026-11-23-12-rules-for-a-software-factory-that-doesn-t-ship-slop-dex-h|Horthy]] 17:40)

See also: Scale the checks to what can't be undone

## Every new skill can break old behavior

In an agent, a new tool or skill doesn't stay in its lane: an eager description or a pile of extra tools changes how the model handles unrelated requests. The idea is to guard every harness change with evals that run real sessions and assert what should happen, such as which skill loaded, which tool ran and whether approval was asked.

- With many people adding tools and skills to Vercel's company agent, a new skill or 50 more tools could quietly break existing flows, so every change passes unit tests, per-flow evals and a simulated Slack on each PR preview. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 19:56)
- In a Workday prototype where typed queries open action cards, every new card must pass a collision eval before merge so it can't steal another card's intents, and requests no card owns fall through to chat; seven cards plus chat scored 96%. ([[2026-11-28-autocomplete-for-actions-system-one-from-the-ui-to-the-db-sc|Roberts]] 8:06)
