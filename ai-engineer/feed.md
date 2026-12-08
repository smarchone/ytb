# Feed

## 2026-12-08 · +16 videos · 0 skipped · 10 failed
### [The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databricks](https://youtu.be/1KedACPCONk) · 17 min
- Agents work best when exploring many hypotheses in parallel, but testing on live production is too risky and unit tests go stale when agents merge tens of PRs a minute.
- **Make the entire working state branchable:** not just conversation history, but databases, unstructured memories, file systems, and sandboxes.
- Built on Neon's copy-on-write Postgres branching and local-to-remote filesystem syncing, Databricks lets parallel agents test competing fixes on isolated copies and merge back only what works.

### [One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s Foundry](https://youtu.be/BLXKd0IUqM8) · 24 min
- Naive agent migrations often compile and pass CI while leaving two incompatible patterns behind and silently swallowing errors.
- **Pair static rules with a throwaway skill:** ban the old pattern with fast `ast-grep` rules, track remaining files in a shrinking ignore list, and keep the migration skill separate from permanent best-practice skills.
- Benchmarks show rules alone finish fast but invite shortcuts, while skills alone preserve intent but stall short of 100%; combining both finishes cleanly and cheaply.

### [Machine Trust — CJ Avilla, Anthropic](https://youtu.be/_uyN-ie7L9g) · 26 min
- Autonomous agents now act faster and further than humans can inspect, breaking 50 years of deterministic software verification.
- **Four-layer institutional trust:** model, boundaries, observation, and response—replacing constant "allow" prompts with a base policy, a human-signed ceiling, and credentials vaulted outside the sandbox.
- Online and offline policy checks dynamically expand or shrink permissions, while global interrupts, key revocation, and tightened ceilings contain the blast radius when an agent goes off-script.

### [Inference Engineering for Coding Agents — Philip Kiely, Baseten](https://youtu.be/u-Gy1PQ4dYw) · 25 min
- Teams often chase low-level GPU kernel speedups while missing bigger wins higher in the stack—or finding faster kernel benchmarks don't speed up the serving engine.
- **Optimize top-down:** first route tasks between frontier and flash models using task embeddings and internal activations, then manage KV prefix cache affinity and model-driven compaction across subagents.
- Only then let agents optimize kernels against end-to-end profiles—focusing on kernel fusion, overlapped launches, and CPU host loops for real speedups and up to 72% lower routing cost.

### [The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran](https://youtu.be/jluFLznjXSo) · 27 min
- AI agents can write SQL and build throwaway analyses, making human BI dashboards less central—but agents still need trustworthy business context.
- **Reuse the modeled data warehouse:** data teams should own AI context via replicated, dbt-modeled tables rather than wiring agents directly to messy SaaS tools through an "MCP web."
- Store a lightweight metadata map in an `AGENTS` schema and index text with the warehouse's built-in vector indexes—supporting hybrid structured-plus-unstructured queries that improve automatically as models advance.

### [Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, @deeplearningexplained](https://youtu.be/QMtY2ZVLyUY) · 60 min
- Standard agent loops degrade on long tasks as context balloons, tokens burn, and static harnesses fail to learn—leading to reward hacking, giving up early, and missed implicit rules.
- **Survey of 8 patterns:** compaction, externalized context, code-as-tools, continual harnesses, sandboxes, and multi-agent orchestration across manufacturing, technical quoting, and video-editing deployments.
- Real-world long-horizon agents rely on explicit multi-step harnesses, specialized non-LLM tools, and human trace review; log production traces with true outcomes and iterate on the harness before attempting continual weight training.

### [Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory](https://youtu.be/OU0iA4Xo3Xw) · 61 min
- Prompting individual coding agents breaks down once work spans weeks, multiple PRs, and recurring maintenance.
- **Delegate to an always-on orchestrator:** Factory Workstreams coordinates worker agents in isolated cloud sandboxes through a shared file system, plus recurring cron and webhook automations.
- Once workstreams produce dozens of PRs, review becomes the bottleneck—requiring semantic PR walkthroughs, visual validation, upfront specs, and loops that turn repeated review comments into strict lint rules and skills.

### [What Will You Build When AI Is 10x Faster? — Natalie Serrino, Gimlet Labs](https://youtu.be/5cLSqc4i3WY) · 18 min
- Coding agents taking 1–2 minutes per turn break developer flow; 10x faster tokens aren't just comfort—they unlock entirely new real-time, in-path agent products.
- **Split models across heterogeneous accelerators:** pairing GPUs and SRAM-centric chips pushes both latency and throughput up under fixed power budgets.
- Once inference speeds up, tool calls become the main delay, shifting agents from async after-the-fact monitors to inline defenders that block attacks in the live request path.

### [From Filesystems to Databases — Joe Zein, Soal Labs](https://youtu.be/EQHbmhPT4oY) · 27 min
- Wiring agents to 20 years of messy private equity folders via RAG or raw MCP produces inconsistent answers, missed relationships, and heavy token burn.
- **Structured institutional context is the only durable edge:** models, harnesses, and skills are rented commodities, so store facts, relationships, and past judgment in a relational system of record.
- Exhaust cheap deterministic tools first (hashing, MinHash, PyMuPDF, OCR, spaCy, GLiNER) before escalating leftovers to LLMs, resolve entities into Postgres with mandatory provenance, and serve compact SQL rows via permission-scoped MCP with confidence-gated human review.

### [Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM](https://youtu.be/hUCn9ZnXujQ) · 61 min
- Most developers treat coding agents as black boxes without realizing how little machinery separates a raw LLM from a production agent.
- **Live-built from a 10-line `while (true)` loop:** adds a tool registry, step/token budgets, permission gates, prompt caching, threshold-aware compaction, and clean-context task phases.
- Swapping in an offline IBM Granite model and browser tools proves the loop is portable—giving a clear rule: build your domain tools, gates, budgets, and phases; buy durable execution.

### [Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath](https://youtu.be/L7hEflQAQeg) · 16 min
- Teams jumped from rigid if-else RPA straight to handing whole workflows to general-purpose LLM agents, paying heavily in latency and cost.
- **Insert a fast parallel decision model (Jev):** place it between deterministic steps and deep reasoning agents, reserving expensive "System 2" agents only for multi-tool investigation.
- Evaluation-driven hill climbing (Tournament reranking, offline category distillation) matches LLM quality for order-of-magnitude speedups and can remove LLMs from the runtime path altogether.

### [Closing the Agentic Loop — Kent C. Dodds](https://youtu.be/Zo4hSRXD1Ww) · 63 min
- Solo-managing a massive codebase with coding agents breaks down when agents bloat code, skip workflow steps, or break production silently.
- **Three pillars of earned autonomy:** good PRs up front, automated verification, and a bounded production blast radius.
- In Kody, a YAML catalog of codebase primitives, ADRs, and a CI-capped 21-line `AGENTS.md` pair with a deterministic Ship PR script, risk-gated merges, feature flags, and post-ship friction logs so agents ship and clean up overnight.

### [Building World-Class GTM into an Agent — Mihail Eric, Monaco](https://youtu.be/TI9MiZJnFSg) · 29 min
- As software gets easier to build, go-to-market becomes a primary moat—but automated outreach fails without experienced sellers' judgment.
- **Five-layer vertical harness:** dynamically enriched world model, sandboxed workspaces with custom MCP tools, user-and-org memory updated via "reflections," opinionated plus custom workflows, and expert-graded evals.
- Org design matters just as much—dogfood internally, share traces and tools across sales and engineering, and embed top sellers in product—yielding multiples of standard cold-outbound reply rates.

### [Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix](https://youtu.be/CPFzXqnxIfk) · 28 min
- Rolling out an internal agentic suite to 10,000+ Netflix employees showed that connecting more data via MCP actually degrades reliability when tools disagree.
- **MCP solves connection, not authority:** two connectors can both be right (e.g., average viewership vs. peak live traffic), leaving the agent to pick one confident, trust-eroding answer.
- Layer platform-level RBAC, domain-owned regression evals in CI across every model, and three conflict judges (owners, evidence, intuition) to build a joint court between platform and domain teams.

### [Proactive Agent Engineering — Sydney Runkle, LangChain](https://youtu.be/cjiIvQqN5eI) · 30 min
- Personal agents are shifting from reactive sessions to proactive, continuous threads waking on events and schedules—making human attention the scarcest resource.
- **Protect attention with two systems:** memory that learns from initial precedent, human feedback, and real-world outcomes via offline "dreaming" jobs, plus async review UX embedded where you already work.
- Pair explicit goal constraints with gradual autonomy so agents earn trust and stay usefully silent until they truly need a human.

### ['I'm more productive, but I've never felt so tired.' — Scott Tolinski, @syntaxfm](https://youtu.be/6zJIyE-Wy_8) · 27 min
- AI coding tools boost output while leaving developers physically and mentally exhausted, per Tolinski's relapse and a survey of 4,000+ developers.
- **Root causes of fatigue:** slot-machine prompting loops, rising pressure to ship daily, and decision fatigue from babysitting parallel agents (while hand-coding skill fade is normal neuroplasticity, not a crisis).
- Recover with systems instead of willpower: run fewer agents at once, keep coding agents off your phone during downtime, and invest in grounded offline habits.

**Insights:** new › Turn repeated feedback into automatic rules and scripts (4 talks) ·
new › Measure cost and speed per task, not just accuracy (4) ·
new › Distill traces and outcomes into memory offline (4) ·
new › Split long agent runs into fresh, bounded phases (3) ·
new › Have domain experts grade real traces in CI (4) ·
new › Structured company data beats wiring agents to raw tools (4) ·
new › Isolate agents in sandboxes and branches to cap damage (5) ·
joined › Stop reading every PR; flag the risky ones for a person (+2, 4 talks) ·
joined › An AI can't fairly review its own code (+1, 3) ·
joined › Better models need fewer tools and prompts (+3, 5) ·
joined › People stop reading code and start making the calls (+2, 5) ·
tension › Better models need fewer tools and prompts ·
tension › People stop reading code and start making the calls

## 2026-12-08 · +4 videos · backfill
### [I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind](https://youtu.be/AnUH-wLTizU) · 16 min
- Coding agents accumulated 10–20 dedicated tools and long system prompts to compensate for weaker models.
- **One bash tool beats a heavy harness:** rebuilding with a single bash tool scored the same on a ~350-task eval at about half the cost, because stronger models chain commands or write one Python script per edit.
- Accuracy-only evals hide this efficiency gap—measure tokens per task and delete harness scaffolding before models make it obsolete.

### [Judgement Is the Last Job — Ishaan Dey, Google DeepMind](https://youtu.be/JNcLmpm7Gds) · 14 min
- Building is now so cheap that the real risk is accepting whatever an agent generates first.
- **Three lessons from shipping Antigravity:** undo product limits built for weaker models (hand over full intent instead of queuing tiny instructions), and let users build plugins that feed back into core features like agent swarms.
- Protect human judgment—asked to make something "better," agents tend to add more when better usually means simpler.

### [Should This Merge? — Itamar Friedman, Qodo](https://youtu.be/u97zh6Rx8to) · 12 min
- AI coding agents produce piles of PRs, and AI review tools only list findings—so a human still has to read every one.
- **Missing signal is merge risk:** score how bad it is if a PR goes wrong across three axes (blast radius, behavioral complexity, potential damage) and re-score after each fix.
- Route PRs into lanes—low risk auto-approves, medium gets a reviewer, high also reviews the spec and plan—calling humans only when needed.

### [Fighting Slop — Ankit Jain, Aviator](https://youtu.be/Hs6nyeN5-bw) · 24 min
- AI writes 600-line PRs nobody can really review, while AI bots already catch most bugs—missing that review's real job is keeping a shared team model of the system.
- **Stop reading diffs:** let agents argue before the PR, compile repeated comments into automated checks, and have humans review only decisions and captured evidence.
- Jain's 9-person team merged 4x the PRs in 3.4 hours instead of 2.1 days, with fewer reverts.

**Insights:** new › Stop reading every PR; flag the risky ones for a person (2 talks) ·
new › An AI can't fairly review its own code (2) · new › Better models need fewer tools and prompts (2) ·
new › People stop reading code and start making the calls (3)
