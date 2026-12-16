---
type: brief
video: bQp756z71R0
url: https://youtu.be/bQp756z71R0
title: "Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog"
speaker: "Alex Lebedev, PostHog"
published: 2026-12-15
minutes: 58
cite: "[[ytb/ai-engineer/transcripts/2026-12-15-our-agents-shipped-6-000-prs-now-they-build-features-alex-le]]"
ideas: ["Point software factories at products you already have", "Your attention is the bottleneck now", "When building is free, judgment is the job", "Agents should learn while they sleep", "Public benchmarks can't pick your model", "Keep checking code after it merges", "Agents shouldn't grade their own work", "Agents earn autonomy the way new hires do"]
---
# Finding the few problems worth fixing is harder, and worth more, than generating the fixes
Alex Lebedev, PostHog · 58 min · [▶ watch](https://youtu.be/bQp756z71R0)

**Context:** PostHog collects product data: errors, session recordings, analytics, experiments. Lebedev works on its "self-driving" product, where background agents read that data, report problems and open pull requests (PRs). PostHog runs it on itself and sells it.

**Questions**
- How can agents find what to fix before a customer files a ticket?
- How do you stop thousands of agents from burying people in reports?
- How do you pick a model for each background agent?
- How do you know an agent's fix really worked?

**Pitch:** Agents can write fixes cheaply, but a flood of PRs and reports just moves the work to whoever reads them. PostHog's agents watch product data for real user pain, group related signals, research whether a problem is worth fixing, and rank what is left so people see a short list. Scheduled agents called scouts look for problems nobody reported, and improve through memory and benchmarks. After each merge, a follow-up check confirms the problem is gone. People still press merge, and about half of customers want only the report, not the code.

## Claims
1. **Product data can tell agents what to fix before anyone files a ticket.** Errors, session recordings, support messages and issues all feed one pipeline that confirms a problem against real user behavior. [▶ 7:45](https://youtu.be/bQp756z71R0?t=465)
2. **Skipping what doesn't matter is harder than generating fixes.** The pipeline waits 15 minutes to group duplicates, drops what isn't worth fixing, and ranks the rest with a small model trained on what people open, act on and fix. [▶ 8:48](https://youtu.be/bQp756z71R0?t=528) [▶ 31:04](https://youtu.be/bQp756z71R0?t=1864)
3. **The report is often worth more than the PR.** Once a problem is confirmed, fixing it is easy with anyone's agent, and some problems, like a customer about to leave, have no code fix. [▶ 10:54](https://youtu.be/bQp756z71R0?t=654) [▶ 18:57](https://youtu.be/bQp756z71R0?t=1137)
4. **Scheduled agents became useful only once they had long-term memory.** Without it they repeat the same errors and waste money; with it they adjust over their first days. Memory is just markdown files. [▶ 17:46](https://youtu.be/bQp756z71R0?t=1066) [▶ 42:30](https://youtu.be/bQp756z71R0?t=2550)
5. **Each agent's model should be picked by benchmark, not by feel.** Rubrics define what a good run looks like for that one job, then variants are tried side by side. A cheap model that seemed ideal failed. [▶ 20:20](https://youtu.be/bQp756z71R0?t=1220) [▶ 26:02](https://youtu.be/bQp756z71R0?t=1562)
6. **A merged fix needs a follow-up check that the problem went away.** The agent may have chased the wrong cause, so the system looks again after the merge and reopens the work if needed. [▶ 36:00](https://youtu.be/bQp756z71R0?t=2160)
7. **Writing, reviewing and validating code should be three isolated jobs.** A model can't review code it wrote, or validate findings it raised; the review and validation stages use models from different vendors. [▶ 50:35](https://youtu.be/bQp756z71R0?t=3035)
8. **Agents should prepare the merge, but a person should press it.** One PR was found, written, reviewed and approved with no human involved. It worked, and the team then blocked that path. [▶ 43:26](https://youtu.be/bQp756z71R0?t=2606) [▶ 44:19](https://youtu.be/bQp756z71R0?t=2659)

## Concepts
- **self-driving**: PostHog's pipeline from product signal to report or ready-to-merge PR (#1)
- **scout**: an agent that runs on a schedule and does one specific job, with no trigger needed (#4)
- **rubric**: a list of checks that defines a good run for one agent (#5)
- **follow-up check**: a cheap test after the merge that the original problem stopped (#6)

## How it works
```
signals + scouts ─▶ clean, safety check ─▶ group (15 min) ─▶ research: worth fixing? ─▶ rank ─▶ report or PR
person merges ─▶ follow-up check ─▶ close or try again
```
Trade-off: isolated review stages and constant scouting cost a lot of tokens. Failure mode: too many reports, and people stop reading all of them.

## Evidence
- **#1 · own data:** An empty "role" field was blocking 150–200 sign-ups a day; agents found and fixed it without a support ticket [▶ 14:25](https://youtu.be/bQp756z71R0?t=865)
- **#2 · own data:** The top 20% of ranked reports held 58% of those PostHog's own team opened, against 20% for random picks; customers' results were a little lower [▶ 28:42](https://youtu.be/bQp756z71R0?t=1722)
- **#3 · own data:** At least half of customers use only the reports [▶ 18:57](https://youtu.be/bQp756z71R0?t=1137)
- **#4 · own data:** About 90 scouts run inside PostHog [▶ 15:31](https://youtu.be/bQp756z71R0?t=931). One spotted secret keys leaking in CI logs; another verified it, and it was fixed in about 40 minutes [▶ 23:36](https://youtu.be/bQp756z71R0?t=1416)
- **#5 · demo:** For a sales-outreach scout, medium and extra-high effort on the larger model scored about the same, and the smaller model did clearly worse [▶ 27:04](https://youtu.be/bQp756z71R0?t=1624)
- **#7 · own data:** Fewer than 10% of review findings survive as real bugs. More than 15,000 PRs merged this way without a serious incident [▶ 50:35](https://youtu.be/bQp756z71R0?t=3035) [▶ 51:39](https://youtu.be/bQp756z71R0?t=3099)
- **#5 · own data:** PostHog tests its code reviewer on 33 past incidents, asking how many it would have stopped [▶ 48:47](https://youtu.be/bQp756z71R0?t=2927)

## Takeaways
- Code is cheap, which means the scarce product is a short list of real problems.
- Wait a few minutes before acting on a bug report, so ten complaints become one fix.
- Build a review benchmark from the PRs that caused your own incidents.
- Run a cheap check before starting an agent, so a scheduled run with nothing new costs nothing.
