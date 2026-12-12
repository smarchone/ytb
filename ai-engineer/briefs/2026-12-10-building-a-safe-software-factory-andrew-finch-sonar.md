---
type: brief
video: c3Zw3I_aowU
url: https://youtu.be/c3Zw3I_aowU
title: "Building a Safe Software Factory — Andrew Finch, Sonar"
speaker: "Andrew Finch, Sonar"
published: 2026-12-10
minutes: 15
cite: "[[ytb/ai-engineer/transcripts/2026-12-10-building-a-safe-software-factory-andrew-finch-sonar]]"
ideas: ["Ask agents for proof, not code", "Scale the checks to what can't be undone", "Keep checking code after it merges", "Agents should learn while they sleep", "When building is free, judgment is the job"]
---
# A safe software factory stacks four verification loops and runs dim, not dark
Andrew Finch, Sonar · 15 min · [▶ watch](https://youtu.be/c3Zw3I_aowU)

**Context:** Coding agents automated the build step, so the bottleneck moved to review and trust. Finch is a staff engineer on Gitar, Sonar's AI code review product.

**Questions**
- Once agents write the code, where does confidence in it come from?
- What should a pull request check beyond tests and a code review?
- When can a PR merge without a person looking at it?
- What do engineers still do in a mostly automated factory?

**Pitch:** "Code is abundant, confidence is not." Finch proposes defense in depth through four loops. The PR loop widens review (functional validation against the ticket, cross-repo and cross-PR checks, security, end-to-end tests, a risk score) and gates the merge on recorded evidence, so low-risk PRs can be auto-approved or auto-merged. A post-deploy loop reads production signals and can widen or roll back rollouts; a maintenance loop rescans the codebase on a schedule and opens fix PRs; a knowledge loop feeds lessons from reviews and outages back to every agent. People stay for risky code, incidents, architecture and product intent.

## Claims
1. **Automation follows the bottleneck, which now sits at review.** Coding agents automated building, so review, then deploys, monitoring and triage are the next steps being automated. [▶ 2:35](https://youtu.be/c3Zw3I_aowU?t=155)
   > "Code is abundant, confidence is not."
2. **PR review should widen past tests and code review.** Check the PR against the ticket's ask, team rules, company knowledge, other repos, other open PRs, security and end-to-end behaviour, because catching problems before merge is still cheapest. [▶ 5:38](https://youtu.be/c3Zw3I_aowU?t=338)
3. **Merge gates should check recorded evidence, not just that tests passed.** Review findings, quality gates, vulnerabilities and risk level are written to the PR and checked against team criteria. [▶ 7:41](https://youtu.be/c3Zw3I_aowU?t=461)
4. **Risk-scored PRs let low-risk changes merge without a person.** Teams that gate well move to auto-approve and auto-merge for low-risk PRs, freeing reviewers for the risky ones. [▶ 8:28](https://youtu.be/c3Zw3I_aowU?t=508)
5. **Verification should continue after merge.** Post-deploy agents read logs, traces and metrics and can widen or roll back a rollout; scheduled scans catch new rules, new vulnerabilities and slow drift no single PR shows. [▶ 9:22](https://youtu.be/c3Zw3I_aowU?t=562)
6. **A curated knowledge loop makes every agent better the first time.** Docs, specs, decisions and lessons from past reviews and outages are collected, curated and fed into the coding and review agents, cutting review laps. [▶ 11:53](https://youtu.be/c3Zw3I_aowU?t=713)
7. **The factory runs dim, not dark.** Engineers audit risky code, verify evidence, handle rollbacks and incidents, review architecture and supply the why. [▶ 12:48](https://youtu.be/c3Zw3I_aowU?t=768)

## Concepts
- **software factory**: the whole development lifecycle with AI automating each step (#1)
- **functional validation**: checking whether a PR does what its ticket asked (#2)
- **merge gate**: the decision whether a PR may merge, made from evidence against team criteria (#3, #4)
- **maintenance loop**: scheduled whole-codebase scans that open remediation PRs (#5)

## How it works
```
ticket ─▶ agent PR ─▶ checks + risk score ─▶ merge gate (evidence) ─▶ deploy ─▶ post-deploy check ─▶ rollout/rollback
                     ▲ knowledge loop (reviews, outages, docs)        scheduled scans ─▶ remediation PRs
```
Trade-off: each loop adds compute and false positives to triage. Failure mode: post-deploy and agentic rollout are still early experiments.

## Takeaways
- Confidence, not code, is now the scarce output, which means investment belongs in checks rather than generation.
- Write review findings and gate results onto the PR, so the merge decision rests on evidence.
- Start auto-merging only the lowest-risk PR class, and widen as the gate earns trust.
- Feed outage and review lessons back to the coding agent so fewer problems reach review.
