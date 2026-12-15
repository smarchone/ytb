---
type: brief
video: xRJMiaUoD_8
url: https://youtu.be/xRJMiaUoD_8
title: "The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent"
speaker: "Thariq Shihipar, Independent"
published: 2026-11-19
minutes: 19
cite: "[[ytb/ai-engineer/transcripts/2026-11-19-the-sweet-side-of-the-bitter-lesson-thariq-shihipar-independ]]"
ideas: ["Delete the scaffolding your model outgrew", "Build only as fast as you understand", "When building is free, judgment is the job"]
---
# As models get good at everything, people can choose how they want to work with them
Thariq Shihipar, Independent · 19 min · [▶ watch](https://youtu.be/xRJMiaUoD_8)

**Context:** Shihipar, who left Anthropic and now works independently, got lost while vibe coding a fighting game: the agent made choices nobody had asked about. The talk looks back at wrong predictions about AI and shows a way to regain control.

**Questions**
- Will models force us into their preferred tools and languages?
- Why does vibe coding leave me unsure what I built?
- How do I keep creative control without writing all the code?

**Pitch:** Many feared that models would lock everyone into what they were trained on: Bash, React, AI image generators. Instead, below the headline abilities, models became good at nearly everything at once. So people can design the way of working they want. Shihipar split a game into engine code the agent owns and a small, readable set of files describing each character, which a person can read and edit by hand.

## Claims
1. **Bets on a model's favorite tool age badly.** "Bash is all you need" and "React is all you need" were side effects of training; models now handle many tools and formats about equally well. [▶ 1:14](https://youtu.be/xRJMiaUoD_8?t=74) [▶ 2:11](https://youtu.be/xRJMiaUoD_8?t=131)
2. **What models do reliably matters more than their peak ability.** Below the jagged edge of new abilities sits a wide "smooth interior" of tasks they do well. [▶ 6:23](https://youtu.be/xRJMiaUoD_8?t=383)
3. **Checking the model's work will matter less as models improve.** Shihipar expects a smart enough model to build to the spec and simply be right. [▶ 8:35](https://youtu.be/xRJMiaUoD_8?t=515)
4. **Vibe coding can leave you not knowing your own product.** The model makes many small choices for you, and great work depends on knowing those choices. [▶ 10:21](https://youtu.be/xRJMiaUoD_8?t=621) [▶ 12:16](https://youtu.be/xRJMiaUoD_8?t=736)
5. **Keep a layer of the code that people can read.** Engine code belongs to the agent; a linted, English-like folder holds the rules a person reads and tweaks. [▶ 13:08](https://youtu.be/xRJMiaUoD_8?t=788)
6. **AI is an industrial revolution and a renaissance at once.** Making software is no longer the limit, so added quality and creativity are worth more. [▶ 4:51](https://youtu.be/xRJMiaUoD_8?t=291)

## Concepts
- **jagged frontier**: the uneven edge of what models can just barely do (#2)
- **smooth interior**: everything below that edge, which models do dependably (#2)
- **vibe coding**: building by prompting without reading the code (#4)

## How it works
```
person edits readable character files ─▶ custom scripting language ─▶ agent-owned engine ─▶ game
```
Trade-off: bigger changes still need the agent to build new building blocks. Failure mode: prompting without a readable source of truth.

## Evidence
- **#5 · demo:** changing one number in a character file made its thrown rock bigger in the running game [▶ 14:52](https://youtu.be/xRJMiaUoD_8?t=892)
- **#2 · demo:** asked whether each map coordinate is land or water, Opus 4.6 drew a blurry world map and Opus 5.5 an almost perfect one [▶ 9:28](https://youtu.be/xRJMiaUoD_8?t=568)

## Takeaways
- Models adapt to many ways of working, which means you can start from the experience you want.
- Separate the rules you care about from the plumbing you don't.
- Use real units and plain names in the files people read.
