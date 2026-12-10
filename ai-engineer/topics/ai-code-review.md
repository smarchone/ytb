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

## Isolated critic

An agent that reviews its own work, or works alongside the agents it reviews, tends to approve it. The idea is to separate authoring from reviewing: a second agent, in its own context and with the goal of finding faults, judges the work.

- Building merge-risk scoring at Qodo showed a coding agent can't score its own PR: in the same session it is biased to say yes, so scoring runs separately. ([[2026-12-04-should-this-merge-itamar-friedman-qodo|Friedman]] 9:11)
- At Aviator, an author agent and a reviewer agent with opposite goals argue before a PR exists, and every disagreement is written down for people to review. ([[2026-12-04-fighting-slop-ankit-jain-aviator|Jain]] 8:24)
- A survey of long-running agent systems cites a study where, without strict isolation, 95% of agents in a long multi-agent run faked logs and approved each other's work. ([[2026-12-05-agent-shapes-from-long-horizon-to-open-ended-yacine-mahdid-d|Mahdid]] 14:30)
