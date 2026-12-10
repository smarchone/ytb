---
type: brief
video: OU0iA4Xo3Xw
url: https://youtu.be/OU0iA4Xo3Xw
title: "Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory"
speaker: "Ross Cefalu, Dex Horthy, Factory"
published: 2026-12-04
minutes: 61
cite: "[[ytb/ai-engineer/transcripts/2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto]]"
ideas: ["Long sessions rot: hand off to fresh workers", "If it must always happen, don't prompt it", "Ask agents for proof, not code", "Stop reading diffs; review the decisions", "Make the worst case small"]
---
# Delegating to an orchestrator scales agent output but makes PR review and shared context the real work
Ross Cefalu, Dex Horthy, Factory · 61 min · [▶ watch](https://youtu.be/OU0iA4Xo3Xw)

**Context:** Prompting one coding agent at a time breaks down once work spans weeks, many PRs and recurring upkeep. Cefalu and Horthy show Factory's workstreams.

**Questions**
- How do you delegate weeks of work to agents?
- What keeps long agent projects coherent?
- What becomes the bottleneck once agents ship dozens of PRs?

**Pitch:** Prompting individual coding agents breaks down once work spans weeks, multiple PRs, and recurring maintenance. Cefalu and Horthy demonstrate Factory Workstreams, where a human converses with an always-on orchestrator that delegates implementation to worker agents in isolated cloud sandboxes, coordinates them through a shared file system, and triggers recurring cron or webhook automations. Once a workstream starts producing dozens of PRs, code review becomes the primary bottleneck—so teams need semantic PR walkthroughs, visual validation, upfront specs, and automated loops that turn repeated review comments into strict lint rules and skills.

## Claims
1. **An orchestrator agent should delegate all implementation work rather than doing it itself.** Keeping the orchestrator free gives humans an always-on partner to steer without interrupting active worker sessions. [▶ 13:32](https://youtu.be/OU0iA4Xo3Xw?t=812)
2. **A shared file system keeps long-running agent projects coherent.** When goals are subjective rather than a single metric, storing plans, specs, handoffs, and team preferences in a shared workspace prevents agents from drifting over weeks. [▶ 16:07](https://youtu.be/OU0iA4Xo3Xw?t=967)
3. **High-volume delegation makes PR review the primary bottleneck.** Reviewing dozens of agent-authored PRs requires semantic diffs, architectural walkthroughs, and visual validation videos instead of alphanumeric file diffs. [▶ 18:14](https://youtu.be/OU0iA4Xo3Xw?t=1094)
4. **Cron and webhook automations turn repeated prompts into self-maintaining loops.** Scheduled and event-driven triggers let workstreams triage bugs, resolve merge conflicts, merge approved PRs, and reconcile specs with code automatically. [▶ 19:22](https://youtu.be/OU0iA4Xo3Xw?t=1162)
5. **Upfront specs and PRDs become more valuable on larger teams.** When dozens of engineers run parallel agents, shared requirements and design docs align everyone before thousands of lines of code land. [▶ 36:56](https://youtu.be/OU0iA4Xo3Xw?t=2216)
6. **Repeated code-review feedback should be codified into lint rules and skills.** Strict linters—such as banning React `useEffect` via Oxlint—enforce codebase hygiene automatically because agents work around strict rules without hurting velocity. [▶ 43:32](https://youtu.be/OU0iA4Xo3Xw?t=2612)
   > "You can get very opinionated without worrying about developer velocity... the agents get a rule, they try to run something, the lint says you can't and they write it in a better way."
7. **Local git worktrees do not scale to large parallel agent swarms.** Running 30–50 agents on one workstation causes port collisions, out-of-memory crashes, and noisy performance measurements; ephemeral cloud sandboxes isolate each worker cleanly. [▶ 52:30](https://youtu.be/OU0iA4Xo3Xw?t=3150)

## Concepts
- **orchestrator**: a top-level agent that plans, spawns, messages, and interrupts worker agents while staying responsive to the human (#1)
- **shared folder**: a collaborative file system of specs, plans, handoffs, and review preferences read and updated by humans and agents alike (#2)
- **semantic diff**: an AI-grouped PR walkthrough organized by product change and code architecture rather than alphabetical file paths (#3)
- **Oxlint**: a fast Rust-based TypeScript linter used to enforce opinionated codebase rules automatically on agent output (#6)

## How it works
```
human ─▶ orchestrator ─▶ worker agents (ephemeral cloud sandboxes) ─▶ PRs + semantic walkthroughs
              ▲                    │                                         │
              └── shared folder + cron/webhook automations ◀── review patterns ─▶ skills & lint rules
```
Trade-off: delegating through an orchestrator adds an indirection hop when a human wants a tight back-and-forth with one worker. Failure mode: shipping workstreams without review throttling or walkthroughs floods repos with unmerged draft PRs and thrashes CI bots.

## Evidence
- **#2 · demo:** A two-week live workstream managed PRDs, technical design docs, 22 merged PRs, 5 draft PRs, and a 2-open-PR cap to avoid thrashing CI review bots [▶ 26:01](https://youtu.be/OU0iA4Xo3Xw?t=1561)
- **#3 · demo:** PR walkthrough view grouped changes into product impact, code architecture, semantic diffs, and a cloud-recorded validation video [▶ 40:11](https://youtu.be/OU0iA4Xo3Xw?t=2411)
- **#6 · own data:** Factory banned `useEffect` hooks across its entire codebase via an Oxlint rule; agents complied automatically without slowing delivery [▶ 45:06](https://youtu.be/OU0iA4Xo3Xw?t=2706)
- **#7 · own data:** A week-long workstream rewriting 100,000 lines of Go to TypeScript ran parallel Kubernetes service stacks cleanly in isolated cloud sandboxes [▶ 52:30](https://youtu.be/OU0iA4Xo3Xw?t=3150)

## Takeaways
- Strict lint rules no longer tax developer speed when agents write the code, **which** means teams can enforce opinionated architecture via linters instead of repeating PR comments.
- Reviewing AI-generated PRs is an information-architecture problem, **which** means reordering diffs by domain and attaching runtime proof beats reading raw alphabetical diffs.
- **Cap** concurrent open PRs and attach cron or webhook automations to handle merge conflicts and spec drift automatically.
- **Isolate** parallel agents in ephemeral cloud sandboxes rather than local git worktrees once tasks need services, compilers, or performance benchmarks.
