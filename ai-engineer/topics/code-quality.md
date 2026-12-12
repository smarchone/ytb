---
type: topic
channel: ai-engineer
updated: 2026-12-12
---
# Code Quality

**How do you keep agent-written code from piling up?** Make removing code part of every task, and watch the size of each change.

## Make agents subtract after every change

**Agents add by default, so every task needs a pass that removes.** Left alone, each change leaves leftovers, duplicate code and dead paths, and the codebase decays fast. A standing cleanup step, run every time, asks the agent to simplify, reuse and delete.

- **Solo agent workflow:** the same follow-up prompt runs after every task: simplify, share what should be shared, delete dead code and leftovers from earlier attempts, name the shortcuts taken. Diff stats split into production and test code flag work far bigger than the ask. ([[2026-12-11-forget-agi-you-re-surrounded-by-low-hanging-fruit-lucas-meij|Meijer]] 1:57)
- **Kiro Crew:** a dedicated reviewer role teaches agents to remove code, against over-engineering. The roadmap gets the same rule, because saying yes is now cheap and too many features blur the product. ([[2026-12-11-ship-more-as-a-team-of-one-with-kiro-crew-doug-clauson-kiro|Clauson]] 14:22)

See also: Review findings must prove they matter
