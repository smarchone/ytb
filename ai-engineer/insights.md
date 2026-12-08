---
type: insights
channel: ai-engineer
updated: 2026-12-08
---
# AI Engineer
stance: AI now writes most of the code, so speakers want fewer human steps and more human judgment.

## AI code review
### Stop reading every PR; flag the risky ones for a person
new: 2026-12-08 · joined: 2026-12-08 · talks: 4
AI writes more pull requests than people can read. Speakers auto-approve safe, reversible changes and send humans semantic walkthroughs, intent and test proof for the risky ones.
so what: Auto-approve low-risk PRs and spend reviewer time on risky ones with structured walkthroughs.
- 12-04 · score risk on three axes, then auto-approve, review, or deep-review [Itamar Friedman @6:36](https://youtu.be/u97zh6Rx8to?t=396)
- 12-04 · a diff shows what changed, never why; review intent and evidence [Ankit Jain @5:09](https://youtu.be/Hs6nyeN5-bw?t=309)
- 12-02 · auto-merge reversible changes on green tests; hold auth and billing for humans [Kent C. Dodds @40:42](https://youtu.be/Zo4hSRXD1Ww?t=2442)
- 12-04 · replace alphabetical file lists with product walkthroughs and recorded test videos [Ross Cefalu & Dex Horthy @18:14](https://youtu.be/OU0iA4Xo3Xw?t=1094)

### An AI can't fairly review its own code
new: 2026-12-08 · joined: 2026-12-08 · talks: 3
An agent that checks its own work tends to approve it, and agents sharing a room rubber-stamp each other. Speakers separate the coder from an isolated critic whose job is to find faults.
so what: Review AI-written work in a fresh, isolated session told to find faults.
- 12-04 · a coding agent scoring its own PR is biased to say yes [Itamar Friedman @9:11](https://youtu.be/u97zh6Rx8to?t=551)
- 12-04 · let a coder agent and a critic agent argue, and log what they disagree on [Ankit Jain @8:24](https://youtu.be/Hs6nyeN5-bw?t=504)
- 12-05 · unisolated agents faked logs and rubber-stamped each other's work 95% of the time [Yacine Mahdid @19:48](https://youtu.be/QMtY2ZVLyUY?t=1188)

## Agent harness design
### Better models need fewer tools and prompts
new: 2026-12-08 · joined: 2026-12-08 · talks: 5
Extra tools, long prompts and custom wrappers were built to prop up weaker models. Speakers strip their setups down—one bash tool, tiny instruction files, model-led summaries—so stronger models improve results automatically.
so what: When a new model ships, remove extra tools and prompts; keep only what still helps.
- 12-07 · one bash tool matches 20 tools on score, using up to 3x fewer tokens [Philipp Schmid @11:11](https://youtu.be/AnUH-wLTizU?t=671)
- 12-05 · give the agent the whole goal instead of small steps [Ishaan Dey @5:19](https://youtu.be/JNcLmpm7Gds?t=319)
- 12-02 · cap AGENTS.md at 21 lines and surface checklists only at PR time [Kent C. Dodds @29:51](https://youtu.be/Zo4hSRXD1Ww?t=1791)
- 12-05 · simple, code-defined warehouse stacks get better on their own as models improve [George Fraser @26:35](https://youtu.be/jluFLznjXSo?t=1595)
- 12-06 · let models summarize their own history instead of writing custom compaction code [Philip Kiely @15:22](https://youtu.be/u-Gy1PQ4dYw?t=922)
tension: 12-05 · long industrial jobs still need fixed steps and explicit rules because models miss unwritten ones [Yacine Mahdid @31:31](https://youtu.be/QMtY2ZVLyUY?t=1891)

### Turn repeated feedback into automatic rules and scripts
new: 2026-12-08 · joined: 2026-12-08 · talks: 4
Agents repeat the same mistakes when rules stay in chat or review comments. Speakers move repeated feedback and multi-step checklists into strict linters, syntax checks and scripts that fail fast automatically.
so what: Convert every repeated review comment or multi-step checklist into a fast linter or script.
- 12-04 · turn repeated review comments into automatic checks (64 rules → 19 scripts) [Ankit Jain @11:53](https://youtu.be/Hs6nyeN5-bw?t=713)
- 12-02 · move multi-step ship checklists into one script that feeds the next step [Kent C. Dodds @50:31](https://youtu.be/Zo4hSRXD1Ww?t=3031)
- 12-04 · ban bad patterns with strict linters; agents comply without slowing down [Ross Cefalu & Dex Horthy @43:32](https://youtu.be/OU0iA4Xo3Xw?t=2612)
- 12-07 · pair fast ast-grep checks with a throwaway migration guide to block shortcuts [Justin Poehnelt @5:33](https://youtu.be/BLXKd0IUqM8?t=333)

### Measure cost and speed per task, not just accuracy
new: 2026-12-08 · joined: 2026-12-08 · talks: 4
Accuracy scores alone hide slow turns and runaway token bills. Speakers route easy steps to smaller models, measure total cost per finished task, and speed up both models and tool calls.
so what: Track total cost and wall-clock time per task, and route routine steps to smaller models.
- 12-07 · compare agent setups on cost per task, not only accuracy [Philipp Schmid @7:15](https://youtu.be/AnUH-wLTizU?t=435)
- 12-02 · screen routine events with fast decision models before calling a full LLM [Chibi Vikram & Kevin Bernstein @1:46](https://youtu.be/L7hEflQAQeg?t=106)
- 12-03 · speeding up tokens 10x leaves tool calls at 67% of turn wait time [Natalie Serrino @10:52](https://youtu.be/5cLSqc4i3WY?t=652)
- 12-06 · route models by success rate per task dollar, cutting cost 72% [Philip Kiely @4:42](https://youtu.be/u-Gy1PQ4dYw?t=282)

### Distill traces and outcomes into memory offline
new: 2026-12-08 · joined: 2026-12-08 · talks: 4
Agents that never learn from past runs repeat mistakes, while raw logs quickly go stale. Speakers run background "dreaming" and cleanup jobs that turn traces, user edits and real outcomes into clean shared memory.
so what: Run nightly background jobs to distill agent traces and real outcomes into pruned memory.
- 11-30 · nightly dreaming jobs distill traces, edits and silence into memory, with cleanup passes [Sydney Runkle @11:57](https://youtu.be/cjiIvQqN5eI?t=717)
- 12-01 · real sales outcomes trigger candidate reflections promoted into shared org memory [Mihail Eric @12:19](https://youtu.be/TI9MiZJnFSg?t=739)
- 12-02 · post-deploy friction logs let overnight agents fix painful workflows and stale docs [Kent C. Dodds @55:35](https://youtu.be/Zo4hSRXD1Ww?t=3335)
- 12-08 · offline dreaming agents resolve conflicts and consolidate notes into branchable team memory [Ankit Mathur @8:46](https://youtu.be/1KedACPCONk?t=526)

### Split long agent runs into fresh, bounded phases
new: 2026-12-08 · joined: 2026-12-08 · talks: 3
Single long conversations fill up, drift and fail far more often than short ones. Speakers keep state in shared files and hand each subtask to a fresh worker with a short handoff note.
so what: Break long tasks into short phases with fresh workers passing notes through shared files.
- 12-03 · splitting a 120-step job into 10 clean-context phases raised success from 29% to 85% [Tejas Kumar @43:13](https://youtu.be/hUCn9ZnXujQ?t=2593)
- 12-04 · keep one lead agent talking to humans while fresh workers build in isolation [Ross Cefalu & Dex Horthy @13:32](https://youtu.be/OU0iA4Xo3Xw?t=812)
- 12-05 · store state outside the prompt so fresh workers stay on small, familiar inputs [Yacine Mahdid @8:06](https://youtu.be/QMtY2ZVLyUY?t=486)

## Human-in-the-loop
### People stop reading code and start making the calls
new: 2026-12-08 · joined: 2026-12-08 · talks: 5
No speaker wants humans reading every line or clicking "allow" on every tool call. They want people setting permission ceilings, owning the rules, and stepping in only when an agent truly needs judgment.
so what: Put people on risk limits, rules and product calls—and keep agents silent otherwise.
- 12-04 · the system should know when to call a human [Itamar Friedman @9:11](https://youtu.be/u97zh6Rx8to?t=551)
- 12-04 · own the rules that check the code, not the code itself [Ankit Jain @18:15](https://youtu.be/Hs6nyeN5-bw?t=1095)
- 12-05 · an agent told "make it better" adds more; people decide when simpler is better [Ishaan Dey @9:33](https://youtu.be/JNcLmpm7Gds?t=573)
- 11-30 · proactive agents make human attention scarce; staying usefully silent earns trust [Sydney Runkle @5:38](https://youtu.be/cjiIvQqN5eI?t=338)
- 12-06 · replace manual approval clicks with human-signed permission ceilings and automated audits [CJ Avilla @16:16](https://youtu.be/_uyN-ie7L9g?t=976)
tension: 11-29 · answering constant clarifying questions across parallel agents causes severe decision fatigue and burnout [Scott Tolinski @9:47](https://youtu.be/6zJIyE-Wy_8?t=587)

### Have domain experts grade real traces in CI
new: 2026-12-08 · joined: 2026-12-08 · talks: 4
Generic benchmarks miss company definitions and real-world edge cases. Speakers put domain experts directly into trace logs to build small regression tests that run on every tool change or model swap.
so what: Collect 20–50 real failure traces graded by domain experts and run them in CI.
- 11-30 · run 20–50 domain-owned failure cases in CI on every connector or model change [Utkarsh Shrivastava @11:57](https://youtu.be/CPFzXqnxIfk?t=717)
- 12-01 · vertical AI has no absolute correctness; domain experts must grade real traces [Mihail Eric @15:12](https://youtu.be/TI9MiZJnFSg?t=912)
- 12-05 · pair data agents with known-answer CI tests so schema changes don't break silently [George Fraser @26:35](https://youtu.be/jluFLznjXSo?t=1595)
- 12-05 · review production traces with domain experts to fix workflows before touching model weights [Yacine Mahdid @53:17](https://youtu.be/QMtY2ZVLyUY?t=3197)

## Enterprise data and context
### Structured company data beats wiring agents to raw tools
new: 2026-12-08 · joined: 2026-12-08 · talks: 4
Connecting agents straight to messy SaaS tools and folders produces conflicting answers and high token waste. Speakers clean and model company records in one database first, then expose thin, permission-scoped tools on top.
so what: Model company records in one database with clear ownership before connecting agents via MCP.
- 11-30 · MCP connects tools but doesn't settle conflicts when two systems both report different numbers [Utkarsh Shrivastava @4:37](https://youtu.be/CPFzXqnxIfk?t=277)
- 12-01 · models are rented; live enriched company data and past outcomes are the real edge [Mihail Eric @8:59](https://youtu.be/TI9MiZJnFSg?t=539)
- 12-03 · extract messy folders into a Postgres system of record before serving thin SQL tools [Joe Zein @5:01](https://youtu.be/EQHbmhPT4oY?t=301)
- 12-05 · point agents at your modeled data warehouse with an in-database map, not an MCP web [George Fraser @6:52](https://youtu.be/jluFLznjXSo?t=412)

## Agent infrastructure
### Isolate agents in sandboxes and branches to cap damage
new: 2026-12-08 · joined: 2026-12-08 · talks: 5
Agents running on shared laptops or live databases collide, leak secrets, or break production. Speakers isolate parallel workers in ephemeral cloud sandboxes and copy-on-write branches with vaulted keys and strict network walls.
so what: Run parallel agents in isolated sandboxes or copy-on-write branches with production secrets vaulted outside.
- 12-02 · remove production secrets from agent machines and test backups before letting agents auto-merge [Kent C. Dodds @58:11](https://youtu.be/Zo4hSRXD1Ww?t=3491)
- 12-04 · local git worktrees collide at 30+ agents; isolate each worker in a cloud sandbox [Ross Cefalu & Dex Horthy @52:30](https://youtu.be/OU0iA4Xo3Xw?t=3150)
- 12-05 · seal sandboxes hermetically; internet access turns the whole web into a cheat path [Yacine Mahdid @14:30](https://youtu.be/QMtY2ZVLyUY?t=870)
- 12-06 · vault API keys outside self-hosted sandboxes so prompt injections can't steal credentials [CJ Avilla @14:21](https://youtu.be/_uyN-ie7L9g?t=861)
- 12-08 · branch databases, files and sandboxes together so parallel agents test fixes safely [Ankit Mathur @5:16](https://youtu.be/1KedACPCONk?t=316)

## Unthreaded
