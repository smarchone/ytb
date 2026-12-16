---
type: brief
video: 5jxA7FRxFso
url: https://youtu.be/5jxA7FRxFso
title: "Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS"
speaker: "Arundeep Nagaraj & Dan Kiuna, AWS"
published: 2026-12-16
minutes: 37
cite: "[[ytb/ai-engineer/transcripts/2026-12-16-build-your-first-kiro-crew-app-arundeep-nagaraj-dan-kiuna-aw]]"
ideas: ["Chat is the wrong screen for most work", "Point software factories at products you already have", "Ask agents for proof, not code"]
---
# Agent work that comes in queues and stages needs a board, not a chat window
Arundeep Nagaraj & Dan Kiuna, AWS · 37 min · [▶ watch](https://youtu.be/5jxA7FRxFso)

**Context:** Most agent tools show a list of sessions and a chat box. Nagaraj and Kiuna work on customer success for Kiro at AWS. In this workshop they build an app on Kiro Crew, its open-source agent workspace, that turns a backlog of issues into a board.

**Questions**
- When is chat the wrong way to work with agents?
- How can agents work through a backlog too big for the team?
- What should a person see before approving a fix?

**Pitch:** Chat makes you keep asking agents whether they are done, and older items get lost as the conversation grows. The speakers argue each kind of work needs its own screen: a list for tasks, a queue for tickets, a board for stages. Their example app sorts about 100 sample issues, shows the failing command for each bug, has a fixer and a reviewer agent loop until checks pass, and leaves the merge to a person. The app was itself built by prompting Kiro, and can be shared as a package.

## Claims
1. **Chat is the wrong interface for much agent work.** With hundreds of issues in progress you must keep asking for status, and old items drop out of context; a list, queue, board or pipeline shows it at a glance. [▶ 3:20](https://youtu.be/5jxA7FRxFso?t=200) [▶ 33:22](https://youtu.be/5jxA7FRxFso?t=2002)
2. **A backlog factory should sort issues first and bring people only the unclear ones.** Triage decides whether each is a bug, a feature request or a question for the maintainer, and agents carry on with the rest. [▶ 6:23](https://youtu.be/5jxA7FRxFso?t=383) [▶ 19:41](https://youtu.be/5jxA7FRxFso?t=1181)
3. **A bug card should show the real command and its failing output.** A reproducer agent adds both, so the maintainer can accept or reject the bug on evidence. [▶ 20:59](https://youtu.be/5jxA7FRxFso?t=1259) [▶ 22:53](https://youtu.be/5jxA7FRxFso?t=1373)
4. **A fixer and a reviewer agent should loop until the checks pass.** Several issues run in parallel, and the finished diff lands in a "ready to merge" lane. [▶ 32:10](https://youtu.be/5jxA7FRxFso?t=1930)
5. **The final merge should stay with a person by default.** The agent never merges in this app, though a team can add rules that allow it. [▶ 33:22](https://youtu.be/5jxA7FRxFso?t=2002)
6. **An agent workflow should be packaged as an app that teammates can install.** The package bundles skills, tools, schedules, memory and the screen itself, and is shared through a Git repo. [▶ 5:24](https://youtu.be/5jxA7FRxFso?t=324) [▶ 29:32](https://youtu.be/5jxA7FRxFso?t=1772)

## Concepts
- **Kiro Crew app**: an agent plugin plus schedules, memory and its own interface (#6)
- **backlog factory**: the workshop's app, which moves issues from triage to a reviewed fix (#2)
- **reproducer**: an agent that runs the reported bug and records the command and output (#3)

## How it works
```
issue ─▶ triage ─▶ needs you | reproducer ─▶ fixer ⇄ reviewer ─▶ ready to merge ─▶ person merges
```
Trade-off: each kind of work needs its own screen built and maintained. Failure mode: parallel agents queue up when the local machine runs short of memory.

## Evidence
- **#2 · own data:** Kiro Crew's own repo gets about 195 issues a day and runs a similar factory [▶ 5:24](https://youtu.be/5jxA7FRxFso?t=324)
- **#3 · demo:** After one prompt, the board's bug cards showed the failing command and its output [▶ 22:53](https://youtu.be/5jxA7FRxFso?t=1373)

## Takeaways
- Choose the screen from the shape of the work, which means chat becomes one option and not the default.
- Ask your agent to build the board it reports to.
- Give "needs a person" its own lane, so decisions don't hide among finished work.
