## 2026-12-08 · +4 videos · backfill
### [I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind](https://youtu.be/AnUH-wLTizU) · 16 min
Coding agents grew 10-20 dedicated tools and long system prompts to help weaker models.
Schmid rebuilds his harness every six months and this time gave the agent a single bash tool. On
his ~350-task eval it scores the same as structured-tool harnesses at about half the cost, because
stronger models chain many commands in one call, often writing one Python script for every edit.
Accuracy-only evals hide this, so he argues for measuring tokens per task, and for deleting the
harness before the model makes it obsolete.

### [Judgement Is the Last Job — Ishaan Dey, Google DeepMind](https://youtu.be/JNcLmpm7Gds) · 14 min
Building is now so cheap that the risk is accepting whatever an agent makes first. From
shipping Antigravity, Dey draws three lessons. Rebuild product decisions that encoded a weaker
model's limits, like queuing small instructions instead of handing over full intent. Give users
room to build their own tools, because their plugins feed back into the core: agent swarms started
as one. And protect human judgment, because an agent asked to make something "better" adds more,
when better often means simpler.

### [Should This Merge? — Itamar Friedman, Qodo](https://youtu.be/u97zh6Rx8to) · 12 min
AI coding agents produce piles of PRs at once, and AI review tools only list findings,
so a human still has to read every one. Friedman argues the missing signal is merge risk: how bad
it is if this goes wrong, not what is wrong. Score it on three separate axes, blast radius,
behavioral complexity and potential damage, re-score after each fix, and route PRs into lanes:
low risk auto-approves, medium gets a reviewer, high also reviews the spec and plan. The system
then calls a human only when it should.

### [Fighting Slop — Ankit Jain, Aviator](https://youtu.be/Hs6nyeN5-bw) · 24 min
AI now writes 600-line PRs that nobody can really review, and AI bots already catch
most bugs. Jain argues review was never about bugs: it's how a team keeps a shared model of the
system. So stop reading diffs. Let agents argue before the PR, compile repeated comments into
checks, and have humans review only the decisions and the captured evidence. His 9-person team
merged 4x the PRs, in 3.4 hours instead of 2.1 days, with fewer reverts.

**Insights:** new › Stop reading every PR; flag the risky ones for a person (2 talks) ·
new › An AI can't fairly review its own code (2) · new › Better models need fewer tools and prompts (2) ·
new › People stop reading code and start making the calls (3)
