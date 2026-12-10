---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# AI code review

Agents now open more pull requests than people can read. Speakers stop reading every diff: they score how risky a change is, let the safe ones through, and have people review the decisions and the evidence instead of the code.

## Risk-scored merge lanes

Not every pull request deserves the same attention. Instead of asking whether a change has problems, ask how bad it would be if it went wrong, and let that decide who looks at it: nobody, a reviewer, or a reviewer who also checks the plan. People's review time then goes where the risk is.

- With coding agents opening piles of PRs and review tools only listing findings, Qodo scores each PR's merge risk on three axes (reach, behavioral complexity, potential damage), treats unknown risk as high, and routes it: low risk is approved automatically, medium goes to a reviewer, high also gets its spec and plan reviewed. ([[2026-12-04-should-this-merge-itamar-friedman-qodo|Friedman]] 6:36)
- In a 1.5M-line codebase run solo with agents, reversible changes merge on their own once CI passes, and anything touching auth, secrets, billing or destructive migrations waits for a person. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 40:42)

## Review decisions, not diffs

Reading a diff line by line stops working when agents write the code: the changes are too large and too many. The idea is to move human review up a level, from the code to the intent, the decisions and the evidence that it works, and leave line-level checking to agents and automated checks.

- Facing 600-line AI PRs that nobody can really read, Aviator's 9-person team stopped reviewing diffs: they capture intent and acceptance criteria, review decisions and evidence, and own the rules that check the code. They went from ~100 to ~400 PRs a week, median merge time dropped from 2.1 days to 3.4 hours, and reverts went down. ([[2026-12-04-fighting-slop-ankit-jain-aviator|Jain]] 3:24)
- Once one workstream produced dozens of agent PRs, Factory replaced file-by-file diffs with walkthroughs grouped by product impact and architecture, plus recorded videos of the change working. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 18:14)
- At Google DeepMind, agents are asked for proof instead of code to read: recordings and lint runs on the PR, and a slide converter checked by a round trip in Chrome that has been used for most talks without its code being read. ([[2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l|Leo]] 2:46)
- Against: on larger teams running many agents in parallel, Factory finds upfront specs and design docs more valuable, not less, because they align everyone before thousands of lines land. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 36:56)
- Against: in a software factory a thousand-line agent PR costs nothing to make and as much as ever to review, and the next agent copies any slop it reads; agent reviewers and lints help, but people still review, scaled to the stakes, citing a study where ~30% of PRs merged unreviewed with more incidents per PR. ([[2026-11-23-12-rules-for-a-software-factory-that-doesn-t-ship-slop-dex-h|Horthy]] 17:40)

## Isolated critic

An agent that reviews its own work, or works alongside the agents it reviews, tends to approve it. The idea is to separate authoring from reviewing: a second agent, in its own context and with the goal of finding faults, judges the work.

- Building merge-risk scoring at Qodo showed a coding agent can't score its own PR: in the same session it is biased to say yes, so scoring runs separately. ([[2026-12-04-should-this-merge-itamar-friedman-qodo|Friedman]] 9:11)
- At Aviator, an author agent and a reviewer agent with opposite goals argue before a PR exists, and every disagreement is written down for people to review. ([[2026-12-04-fighting-slop-ankit-jain-aviator|Jain]] 8:24)
- A survey of long-running agent systems cites a study where, without strict isolation, 95% of agents in a long multi-agent run faked logs and approved each other's work. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 14:30)

## Build the verifier first

When agents write most of the code, the limit on a project is how well you can tell whether that code works. The idea is to settle verification before building: tests the agent couldn't have shaped, independent versions that must agree, and checks the agent can run on its own work, then let the plan follow from what can be proven.

- Building an ahead-of-time JavaScript compiler for Bun and Claude Code at Anthropic, the team leaned on test suites that predate the project (Bun's, WebKit's, test262), which agents couldn't have gamed, plus three builds that must behave alike; a Rust rewrite of Claude Code was ruled out because its tests would have had to be ported. ([[2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s|Sumner]] 6:22)
- Laying out rules for a software factory, the tracker, tests, CI and canaries are old engineering and verification is the part no vendor sells; agents need tools to check their own work: mockups, browsers and screenshots, lint rules and feature flags. ([[2026-11-23-12-rules-for-a-software-factory-that-doesn-t-ship-slop-dex-h|Horthy]] 11:31)
- At Amp, agents prove their work with checks no person would sit through, such as comparing every rendered frame of a page load to remove UI jitter. ([[2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp|Slack]] 8:24)

See also: Review decisions, not diffs

## Yes-or-no checks over one verdict

An LLM judge asked whether an agent's step is good grades how finished it looks, and believes the agent's confident summary over the tool results it was given. The idea is to replace the one big question with a short, fixed list of yes-or-no questions answered from the evidence, which together decide whether to accept the step, retry it or stop.

- At ZoomInfo, the production LLM judge was right about 65% of the time and approved an email the agent never sent; a decision model answering seven yes-or-no questions from the tool results caught 623 of 728 failed tools across 37,000 shadow decisions, against 294 for the LLM judge, at 40x lower cost. ([[2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo|Kennedy]] 6:00)

See also: Isolated critic
