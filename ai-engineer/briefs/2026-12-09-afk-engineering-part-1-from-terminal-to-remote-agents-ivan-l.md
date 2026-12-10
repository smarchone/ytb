---
type: brief
video: GURwzKssTnk
url: https://youtu.be/GURwzKssTnk
title: "AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind"
speaker: "Ivan Leo, Google DeepMind"
published: 2026-12-09
minutes: 29
cite: "[[ytb/ai-engineer/transcripts/2026-12-09-afk-engineering-part-1-from-terminal-to-remote-agents-ivan-l]]"
ideas: ["Delete the scaffolding your model outgrew", "Script the friction the agent keeps hitting", "If it must always happen, don't prompt it", "Ask agents for proof, not code", "Capture it raw now, let the agent sort it later"]
---
# Agents produce "slop" when their definition of good differs from yours, so codify taste into context, checks and tools
Ivan Leo, Google DeepMind · 29 min · [▶ watch](https://youtu.be/GURwzKssTnk)

**Context:** Coding agents now run for a day or more across code, browsers and production logs, yet people still paste context and correct the same things by hand. Leo built agent harnesses at Manus and now runs five to ten Antigravity agents at a time at Google DeepMind.

**Questions**
- Why do capable models still produce code you won't accept?
- How should prompting change now that models can work for hours?
- How do you turn daily corrections into a system?
- How do personal tools grow out of agent work?

**Pitch:** Leo argues that most "slop" isn't a capability gap: the model's definition of good differs from yours. The fix is to invest in process: dump raw context the agent can query later, give it context and a definition of good instead of step-by-step instructions, and have it prove its work. Repeated corrections become lints and hooks that fire before the agent reports done, and repeated friction becomes tools, starting as a bash script and growing into a shared CLI. In six months of this he has had agents reverse-engineer internal APIs, export bank statements with one command, book a DMV appointment, and convert slides with a verified round trip he never read the code for.

## Claims
1. **Agent "slop" usually means the model's definition of good differs from yours, not that it can't do the work.** A model that writes nested Python loops when you want Go-like code is misaligned, not incapable. [▶ 1:59](https://youtu.be/GURwzKssTnk?t=119)
2. **Agents should show proof that their work runs rather than ask you to read it.** Models can now run linters, drive Chrome, record user flows and back-test on historical data. [▶ 2:46](https://youtu.be/GURwzKssTnk?t=166)
3. **Agents explore first, then write scripts when you want determinism.** After clicking through bank sites with browser use, the agent wrote CLIs that go from login to export in seconds. [▶ 4:47](https://youtu.be/GURwzKssTnk?t=287)
4. **Raw context dumped daily lets an agent answer questions about months-old work.** A spoken end-of-day note into markdown, every day, let six months of work be summarized for a performance review in minutes. [▶ 11:45](https://youtu.be/GURwzKssTnk?t=705)
5. **Prompts should give context and a definition of good, not step-by-step edits.** File-and-folder instructions suited weaker models; now you state the checks, evidence and outcome you want and let the model find the path. [▶ 14:59](https://youtu.be/GURwzKssTnk?t=899)
6. **Repeated corrections belong in lints and hooks that fire before the agent says it is done.** Deterministic rules run in under 50 ms at the end of every turn, so you stop reminding the model. [▶ 19:13](https://youtu.be/GURwzKssTnk?t=1153)
7. **Tools should grow from friction: spot it, pick the simplest mechanism, then grow it.** A bash helper for switching worktree previews became a repo CLI the whole team's agents use. [▶ 20:15](https://youtu.be/GURwzKssTnk?t=1215)
8. **Restrictions written for older models should be re-checked as models improve.** Recurring retrospectives reveal which limits are no longer needed. [▶ 26:23](https://youtu.be/GURwzKssTnk?t=1583)

## Concepts
- **definition of good**: the checks, evidence and style that make output acceptable to you, stated up front (#1, #5)
- **raw context**: unprocessed notes, threads and transcripts stored where the agent can search them later (#4)
- **automation**: a prompt Antigravity runs on a schedule, such as a daily audit of corrections and blockers (#6)

## Evidence
- **#2 · demo:** a PPTX ↔ HTML slide converter is verified by the agent opening both in Chrome and checking a one-to-one round trip; Leo uses it for nearly all his talks without reading its code [▶ 22:53](https://youtu.be/GURwzKssTnk?t=1373)
- **#3 · own data:** one command now exports six months of CSVs from all his bank sites, via agent-written CLIs that pull logins from 1Password [▶ 18:24](https://youtu.be/GURwzKssTnk?t=1104)
- **#4 · own data:** from six months of daily threads and spoken notes, Antigravity wrote his performance review summary in minutes [▶ 11:45](https://youtu.be/GURwzKssTnk?t=705)
- **#5 · demo:** pasting raw request logs let the agent reverse-engineer SAP Concur's API into a CLI for flights and expenses using the browser cookie [▶ 14:05](https://youtu.be/GURwzKssTnk?t=845)

## Takeaways
- Slop is a spec problem, which means fixing it is codifying your taste, not switching models.
- Talk to your agent at the end of each day and keep the transcript.
- Ask the agent daily what it needed from you and where you corrected it, then turn the repeats into lints or scripts.
- Start every tool as a bash script you can audit; promote it to a CLI only when the friction repeats.
