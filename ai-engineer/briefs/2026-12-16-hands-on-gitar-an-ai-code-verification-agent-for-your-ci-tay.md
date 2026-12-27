---
type: brief
video: d9EXwn1Eshs
url: https://youtu.be/d9EXwn1Eshs
title: "Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar"
speaker: "Taylor Luttrell-Williams, Sonar"
published: 2026-12-16
minutes: 44
cite: "[[ytb/ai-engineer/transcripts/2026-12-16-hands-on-gitar-an-ai-code-verification-agent-for-your-ci-tay]]"
ideas: ["Reviewers must know the business rules", "Review findings must prove they matter", "Agents earn autonomy the way new hires do", "Green PRs can still break each other", "If it must always happen, don't prompt it"]
---
# Agent code can pass its tests and still break what the business intended
Taylor Luttrell-Williams, Sonar · 44 min · [▶ watch](https://youtu.be/d9EXwn1Eshs)

**Context:** Coding agents now open more pull requests than teams can review. Luttrell-Williams makes developer content at Sonar (the SonarQube makers) and walks through Gitar, Sonar's AI review agent for CI, on three PRs to a sample ticketing API.

**Questions**
- What does an AI reviewer catch that tests miss?
- How do you teach a reviewer rules that live in people's heads?
- When can a fix agent merge on its own?

**Pitch:** Agents write code faster than anyone can inspect it, so review queues grow and incidents rise with the rate of change. The talk argues the reviewer must check intent, not only correctness. In the demo, the default review catches a refund loophole that no test covered; a markdown file with the venue's all-in pricing rule lets it flag a fee added on top of the listed price; and with auto-apply and auto-merge on, it fixes a failing test and merges once CI is green. Merging stays gated by a GitHub rule that the tests must pass.

## Claims
1. **Agent output creates a review bottleneck and more incidents.** The same people face many more changes, and agents ignore conventions and architecture, so incidents scale with the rate of change. [▶ 5:20](https://youtu.be/d9EXwn1Eshs?t=320)
2. **A review agent should be tuned for signal, not volume.** Every false positive spends tokens and risks an unintended change. [▶ 8:57](https://youtu.be/d9EXwn1Eshs?t=537)
3. **An AI reviewer complements deterministic static analysis; it doesn't replace it.** Probabilistic review and rules-based checks catch different things. [▶ 17:44](https://youtu.be/d9EXwn1Eshs?t=1064)
4. **Code can be technically correct and still break the business intent.** The ticket-transfer PR let a buyer transfer a ticket, then cancel and get a refund, voiding the friend's ticket. [▶ 19:39](https://youtu.be/d9EXwn1Eshs?t=1179)
   > "not one that is necessarily an engineering defect, but rather an issue of intent"
5. **Business rules outside the agent's view must be written where the reviewer reads them.** Conventions living in a senior engineer's head or a wiki page go into a review folder; rules act as triggers that post a check on the PR. [▶ 23:30](https://youtu.be/d9EXwn1Eshs?t=1410) [▶ 27:31](https://youtu.be/d9EXwn1Eshs?t=1651)
6. **A fix agent can apply fixes and merge on its own once CI is green, if you opt in.** Auto-apply and auto-merge are set per PR or per repository, and merging is gated by a branch rule requiring the tests to pass. [▶ 35:58](https://youtu.be/d9EXwn1Eshs?t=2158) [▶ 38:08](https://youtu.be/d9EXwn1Eshs?t=2288)
7. **Changes must be checked across PRs and repositories.** Two in-flight PRs can each pass alone and break each other once merged, and a clean merge can break another repo; the risk grows as agents widen the codebase. [▶ 40:06](https://youtu.be/d9EXwn1Eshs?t=2406)

## Concepts
- **review context**: markdown files in the repo's review folder that tell the reviewer the team's business rules (#5)
- **rule**: a trigger: when a PR does X, the reviewer does Y, such as posting a price table (#5)
- **auto-apply / auto-merge**: settings that let the agent push its fix and merge without a person, once CI passes (#6)

## How it works
```
PR opened ─▶ review (diff, comments, CI logs, review context, rules) ─▶ findings on the PR
"gitar fix" or auto-apply ─▶ fix commit ─▶ CI green + required checks ─▶ auto-merge
```
Trade-off: every rule written down is one more thing to maintain. Failure mode: rules nobody wrote down still slip through.

## Evidence
- **#4 · demo:** the out-of-the-box review flagged that cancelling after a transfer also cancelled the transferred tickets [▶ 20:44](https://youtu.be/d9EXwn1Eshs?t=1244)
- **#5 · demo:** with an all-in pricing rule, the reviewer posted a price table showing endpoints that added the $3.50 fee on top of the listed price [▶ 27:31](https://youtu.be/d9EXwn1Eshs?t=1651)
- **#6 · demo:** CI diagnosis traced a failing test to a refactor that dropped the "already checked in" guard, so one QR ticket could be scanned again and again [▶ 35:06](https://youtu.be/d9EXwn1Eshs?t=2106)

## Takeaways
- Tests check what someone thought to test, which means intent needs its own reviewer.
- Write down the business rules that live in people's heads, where the review agent reads them.
- Turn on auto-merge only behind a branch rule that requires the tests to pass.
