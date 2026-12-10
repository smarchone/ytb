---
type: brief
video: 1KedACPCONk
url: https://youtu.be/1KedACPCONk
title: "The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databricks"
speaker: "Ankit Mathur, Databricks"
published: 2026-12-08
minutes: 17
cite: "[[ytb/ai-engineer/transcripts/2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct]]"
ideas: ["Give each agent a branch of everything", "Agents should learn while they sleep"]
---
# Parallel agent workforces need branchable databases, memories, and sandboxes to explore reality safely
Ankit Mathur, Databricks · 17 min · [▶ watch](https://youtu.be/1KedACPCONk)

**Context:** Agents do best exploring many fixes in parallel, but trying them on live production is too risky and tests go stale when agents merge constantly. Mathur builds agent infrastructure at Databricks.

**Questions**
- Why do agent teams need parallel copies of reality?
- What has to be branchable beyond the conversation?
- How does branching change human approval?

**Pitch:** Agents excel when they can explore many hypotheses in parallel and verify them against reality, just as chess engines search moves—but running experimental fixes on live production systems is too risky, and unit tests go stale the moment software factories merge tens of PRs a minute. Mathur argues agent infrastructure must make the entire working state branchable: not just conversation history, but databases, unstructured memories, file systems, and sandboxes. Built on Neon's copy-on-write Postgres branching and local-to-remote filesystem syncing, Databricks lets parallel agents test competing fixes on realistic isolated copies of data pipelines or security incidents and merge back only what works.

## Claims
1. **Agent teams surpass single-threaded agents by exploring a decision space in parallel against realistic worlds.** Like chess engines that simulate moves safely, frontier agent teams must test multiple competing hypotheses concurrently rather than working one thread at a time. [▶ 0:52](https://youtu.be/1KedACPCONk?t=52)
2. **High-velocity agent factories outgrow pre-merge unit tests and require simulating reality.** When agents merge tens of PRs a minute, branches go stale immediately, pushing verification toward post-merge checks and faithful production simulations. [▶ 3:29](https://youtu.be/1KedACPCONk?t=209)
3. **Branching the entire data platform unlocks hands-off automated fixes.** Branching tables, compute, and governance lets agents test 10 ambitious pipeline fixes in parallel—even modifying upstream code—without risking non-idempotent production writes or expensive reads. [▶ 5:16](https://youtu.be/1KedACPCONk?t=316)
4. **Agent teams need branchable, consolidated memory to avoid staleness and cross-contamination.** An offline "dreaming" agent distills conversations and ad hoc notes into shared memory, while branching lets individual agents propose speculative memories in isolation and merge back only what generalizes. [▶ 8:46](https://youtu.be/1KedACPCONk?t=526)
5. **Copy-on-write storage must extend beyond Postgres to file systems and sandboxes.** Agents rely heavily on local notes and scripts, so forked agents underperform without the parent's files; syncing a local cache with remote storage enables fast, isolated branchable sandboxes. [▶ 10:41](https://youtu.be/1KedACPCONk?t=641)
6. **Branching the full working state removes humans as an approval bottleneck in security investigations.** Parallel agents can fork an incident timeline—along with conversation, memory, files, and even the target service—to investigate competing theories autonomously without risking production damage. [▶ 15:19](https://youtu.be/1KedACPCONk?t=919)
   > "Take away the consequences of making a mistake a little bit. Branch the entire state so that you're not actually worrying about that same risk."

## Concepts
- **branchable infrastructure**: copy-on-write isolation applied across databases, conversation state, memory, file systems, and sandboxes so parallel agents share history without mutating each other (#3, #5)
- **dreaming (memory consolidation)**: an offline agent job that resolves conflicts and distills raw conversations and ad hoc notes into shared team memory (#4)
- **branchable sandbox**: a compute container paired with a local-to-remote synced file system so forked agents inherit the parent's notes and scripts with low branching latency (#5)

## How it works
```
parent state (Postgres + memory + files + service) ─▶ copy-on-write branch × N ─▶ parallel agents test hypotheses ─▶ verified fix / proposed memory ─▶ merge
                                                      offline dreaming agent ─▶ consolidates & resolves conflicts in shared memory
```
Trade-off: remote-only storage slows file-heavy agents, requiring a local/remote cache syncing layer. Failure mode: sharing mutable memory across parallel branches causes agents pursuing different goals to pollute each other and degrade quality.

## Evidence
- **#3 · own data:** Databricks branches tables, compute, and governance on its data platform so agents can test up to 10 pipeline-fix hypotheses in parallel instead of returning text theories for humans to apply [▶ 5:16](https://youtu.be/1KedACPCONk?t=316)
- **#4 · own data:** Databricks runs offline memory consolidation and Neon-backed branchable memory across its Slack agents and parallel data-platform investigators [▶ 8:46](https://youtu.be/1KedACPCONk?t=526)
- **#5 · own data:** Built a Postgres-native agent platform on Neon (separating compute from storage for copy-on-write branching) plus local/remote cache syncing for branchable sandboxes [▶ 10:41](https://youtu.be/1KedACPCONk?t=641)

## Takeaways
- Branching removes the cost of being wrong, **which** lets agents loop autonomously instead of waiting behind human approval gates.
- Forking only conversation history handicaps subagents, **which** means file systems, memories, and target services must branch together.
- **Run** an offline consolidation pass over shared agent memories to prune stale facts and resolve conflicts before teams recall them.
- **Test** competing incident or pipeline fixes in parallel copy-on-write branches before applying any change to production.
