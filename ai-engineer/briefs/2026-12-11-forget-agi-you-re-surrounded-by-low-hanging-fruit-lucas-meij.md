---
type: brief
video: -ZQHi-OiED0
url: https://youtu.be/-ZQHi-OiED0
title: "Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer"
speaker: "Lucas Meijer"
published: 2026-12-11
minutes: 53
cite: "[[ytb/ai-engineer/transcripts/2026-12-11-forget-agi-you-re-surrounded-by-low-hanging-fruit-lucas-meij]]"
ideas: ["Make agents subtract after every change", "Agents shouldn't grade their own work", "Review findings must prove they matter", "Your attention is the bottleneck now", "Ask agents for proof, not code", "If it must always happen, don't prompt it", "Build the verifier before the agent"]
---
# Small habits that spare the operator's attention beat elaborate agent setups
Lucas Meijer · 53 min · [▶ watch](https://youtu.be/-ZQHi-OiED0)

**Context:** Coding agents produce more work than their operator has energy to read and judge. Meijer, who builds his own agent workspace tool (Agents in the Cloud) and works mostly solo, shows the small fixes he uses daily.

**Questions**
- How do you keep agent-written code from piling up into a mess?
- How do you stop agent reviews from inventing problems?
- How do you plan with an agent without reading walls of markdown?
- How should an agent hand its work back for evaluation?

**Pitch:** Skip the architecture-astronaut setups and solve the problems you actually have. Meijer fires the same cleanup prompt after every task, watches diff stats split by production and test code, and runs reviews in a fresh context where every finding must come with a proof a user can hit it. His planning skill states decisions biggest-first with details folded away, so he reads until he disagrees and replies "3B". Agents must stage their work for his evaluation, land their own changes, and take new ideas as parallel workspaces, and when results are bad he fixes the system: a design catalog the agent must use, an iOS simulator it can test on.

## Claims
1. **A fixed cleanup prompt after every task slows codebase decay.** The same follow-up asks the agent to simplify, share code, remove dead code and leftovers, and name its shortcuts. [▶ 1:57](https://youtu.be/-ZQHi-OiED0?t=117)
2. **Diff stats, split into production and test code, flag work that's out of scale.** +800 in tests may be fine; +800 in implementation for a small ask is a red flag. [▶ 3:00](https://youtu.be/-ZQHi-OiED0?t=180)
3. **Agent reviews should run in a fresh context.** The authoring agent stays on its own trajectory, so a new agent with empty context reviews. [▶ 4:47](https://youtu.be/-ZQHi-OiED0?t=287)
4. **Every review finding should come with proof a user can hit it.** An agent asked to find problems finds them, real or not; requiring an integration test or Playwright script stops fixes for fictional edge cases, at a cost in tokens and time. [▶ 5:47](https://youtu.be/-ZQHi-OiED0?t=347)
5. **Planning should state decisions, biggest first, not ask questions.** His LPlan skill turns each question into the recommended decision with rationale and alternatives folded away; replying "3B" accepts 1–2, swaps 3 and leaves the rest unread. [▶ 12:13](https://youtu.be/-ZQHi-OiED0?t=733)
6. **The agent should set up the operator's evaluation.** It opens the browser at the right lesson, or drives a terminal app into the settings screen, so he judges in seconds; like a simultaneous chess exhibition, the whole system serves the one player. [▶ 17:02](https://youtu.be/-ZQHi-OiED0?t=1022)
7. **After a bad result, fix the system rather than re-prompt.** That can be an AGENTS.md line, better `--help` output, or restricted freedom: a design catalog the agent must build UI from. [▶ 22:22](https://youtu.be/-ZQHi-OiED0?t=1342)
8. **Agents need ways to verify their own work.** Remote access to an iOS simulator on a Mac Mini let Linux cloud agents test the soft keyboard, and that recurring bug went away. [▶ 25:17](https://youtu.be/-ZQHi-OiED0?t=1517)
9. **Offloading small obligations preserves mental bandwidth.** A "land" prompt commits, rebases and deletes the workspace; a launch composer turns a noticed bug into a new agent workspace without leaving the current task. [▶ 31:50](https://youtu.be/-ZQHi-OiED0?t=1910)
10. **Agents can test the product as end users and report in narrated videos.** Told not to read source, a tester agent uses the product and files findings as videos with karaoke-style subtitles. [▶ 42:48](https://youtu.be/-ZQHi-OiED0?t=2568)

## Concepts
- **cognitive ergonomics**: shaping tools around the operator's limited attention and energy (#5, #6, #9)
- **LPlan**: Meijer's planning skill, a twist on an interview-style "grill me" skill (#5)
- **design catalog**: a single set of approved UI components the agent must use (#7)
- **launch composer**: a prompt box that spins up a new workspace with an agent already working (#9)

## Evidence
- **#6 · demo:** an agent turns a math-tutor parabola into a rainbow and opens the browser scrolled to that lesson; another drives the Pi coding agent into its settings via tmux send-keys [▶ 17:02](https://youtu.be/-ZQHi-OiED0?t=1022)
- **#8 · own data:** the iOS soft keyboard covering buttons stopped recurring once agents could test on a remote simulator [▶ 27:47](https://youtu.be/-ZQHi-OiED0?t=1667)
- **#10 · demo:** a narrated video shows a quantity button jumping from 1 to 11 to 111 lattes [▶ 44:36](https://youtu.be/-ZQHi-OiED0?t=2676)

## Takeaways
- Most agent friction is the operator's attention, which means the best tools are small habits, not grand architectures.
- Send the same cleanup prompt after every implementation task.
- Fix the system around the agent on the third or fourth repeat of a problem, not the first.
- Read others' skills, then rewrite them for your own work instead of copying them whole.
