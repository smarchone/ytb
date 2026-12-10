---
type: brief
video: u97zh6Rx8to
url: https://youtu.be/u97zh6Rx8to
title: "Should This Merge? — Itamar Friedman, Qodo"
speaker: "Itamar Friedman, Qodo"
published: 2026-12-04
minutes: 12
cite: "[[ytb/ai-engineer/transcripts/2026-12-04-should-this-merge-itamar-friedman-qodo]]"
ideas: ["Agents shouldn't grade their own work", "Scale the checks to what can't be undone"]
---
# AI review should answer "should this merge?" with a risk score, not a list of findings
Itamar Friedman, Qodo · 12 min · [▶ watch](https://youtu.be/u97zh6Rx8to)

**Context:** Coding agents open piles of PRs at once, and AI review tools only list findings, so a person still reads every one. Friedman builds review at Qodo.

**Questions**
- What signal do review tools miss?
- How do you decide which PRs a person must see?
- Can an agent judge its own PR?

**Pitch:** AI coding agents produce piles of PRs at once, and AI review tools only list findings,
so a human still has to read every one. Friedman argues the missing signal is merge risk: how bad
it is if this goes wrong, not what is wrong. Score it on three separate axes, blast radius,
behavioral complexity and potential damage, re-score after each fix, and route PRs into lanes:
low risk auto-approves, medium gets a reviewer, high also reviews the spec and plan. The system
then calls a human only when it should.

## Claims
1. **Findings don't remove the review bottleneck.** A human still reads every PR. [▶ 0:00](https://youtu.be/u97zh6Rx8to?t=0)
   > "It's not only about telling what are the findings that we can act on, rather if it's okay to actually merge."
2. **Merge risk has three orthogonal axes.** Blast radius (reach), behavioral complexity and potential damage. [▶ 4:10](https://youtu.be/u97zh6Rx8to?t=250)
3. **Size is not complexity.** A small concurrency or ordering change can be the riskiest PR. [▶ 2:47](https://youtu.be/u97zh6Rx8to?t=167)
4. **Risk must be its own re-runnable step.** Kept separate from findings, so an agent can lower it and re-score. [▶ 5:07](https://youtu.be/u97zh6Rx8to?t=307)
5. **Route PRs into three lanes.** Low auto-approves, medium gets a reviewer, high also reviews spec and plan. [▶ 6:36](https://youtu.be/u97zh6Rx8to?t=396)
6. **Unknown risk counts as high.** [▶ 7:57](https://youtu.be/u97zh6Rx8to?t=477)
7. **A coding agent can't score its own merge risk.** In the same session it is biased to comply. [▶ 9:11](https://youtu.be/u97zh6Rx8to?t=551)
   > "It's about system that knows when to call a human."

## Concepts
- **merge risk**: whether a change is safe to merge, as opposed to whether it has defects (#1, #2)
- **one-way door**: a change you can't roll back, such as a database migration (#2)
- **three lanes**: green auto-approve, yellow human on the PR, red human on PR, work package and spec (#5)
- **work package**: the PRs that serve one task, scored as a whole (#5)

## How it works
```
PR ─▶ findings review ┐
PR ─▶ risk scorer (separate session) ─▶ 3 axis scores + 1-line reasons + fix prompt ─▶ lane policy ─▶ merge | reviewer | deep review
                       agent mitigates ─▶ re-score ┘
```
Trade-off: lanes need a calibrated scorer. Failure mode: the author agent grading itself.

## Evidence
- **#5 · demo:** Qodo's UI shows overall risk plus one sentence per axis [▶ 10:24](https://youtu.be/u97zh6Rx8to?t=624)

## Takeaways
- Merge risk turns review from a report into a router, **which** means the score decides who, if anyone, looks.
- Auto-approving even 30% of PRs frees the most throughput, **which** makes the green lane the one to grow.
- **Score** risk on separate axes with one-line reasons; a single label isn't actionable.
