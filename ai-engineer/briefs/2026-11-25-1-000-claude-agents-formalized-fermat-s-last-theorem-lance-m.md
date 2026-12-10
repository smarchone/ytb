---
type: brief
video: wrfbI5eyLAI
url: https://youtu.be/wrfbI5eyLAI
title: "1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic"
speaker: "Lance Martin, Anthropic"
published: 2026-11-25
minutes: 19
cite: "[[ytb/ai-engineer/transcripts/2026-11-25-1-000-claude-agents-formalized-fermat-s-last-theorem-lance-m]]"
ideas: ["Delete the scaffolding your model outgrew", "Agents should learn while they sleep"]
---
# A thousand agents coordinate a long proof with only Git and a database, and dreaming fixes what agents misremember
Lance Martin, Anthropic · 19 min · [▶ watch](https://youtu.be/wrfbI5eyLAI)

**Context:** An earlier Claude formalization of Fermat's Last Theorem in Lean needed about a dozen agents, a proof-specific orchestration platform and a researcher's help. Martin, at Anthropic, reports a rerun with no domain harness, then turns to how Claude manages memory on long tasks.

**Questions**
- Can a large agent team solve a long-horizon problem without a domain-specific harness?
- How do agents coordinate when nobody tells them how?
- Why do stronger models get more out of the same memory store?
- How do you fix wrong memories and turn raw transcripts into usable knowledge?

**Pitch:** A thousand Claude agents, each in a sandbox with only Git and a SQL database, formalized
Fermat's Last Theorem in Lean over about 30 hours with no domain harness and no human steering.
Five minutes in, the lead agent created its own tables for announcements, assignments, notes and
landed work, and the team reassigned itself across the proof's 60 statements. Memory has a related
paradox: agents write it forward, one task at a time, but must read it back as a coherent whole.
Stronger models write fewer, more strategic memories, and "dreaming", an offline pass over transcripts
and notes, corrects poisoned memories and builds wikis that improve with more compute.

## Claims
1. **Large agent teams can solve long-horizon problems with minimal primitives.** A thousand agents with only Git and a database formalized the proof; the structure added was for safety and monitoring. [▶ 2:53](https://youtu.be/wrfbI5eyLAI?t=173)
2. **Strong agents build their own coordination primitives.** Unprompted, the lead agent created tables to announce, assign roles, share notes and mark landed work. [▶ 3:43](https://youtu.be/wrfbI5eyLAI?t=223)
3. **An agent team reorganizes itself as work progresses.** Agents reassigned themselves across statements and built task trees for the hardest parts. [▶ 4:31](https://youtu.be/wrfbI5eyLAI?t=271)
4. **Agent memory is written forwards but must be understood backwards.** Agents write greedily within a session, yet memory must be globally coherent and non-redundant, so daily memory and long-term knowledge should be split. [▶ 7:19](https://youtu.be/wrfbI5eyLAI?t=439)
   > "Life can only be understood backwards, but it must be lived forwards."
5. **Stronger models use the same memory store better.** Given only "a directory is available", they know when to write, when to read, and write more verifiable notes. [▶ 8:59](https://youtu.be/wrfbI5eyLAI?t=539)
6. **Better models have better salience about what to remember.** Their memory directories are smaller and strategic instead of indiscriminate logs. [▶ 10:57](https://youtu.be/wrfbI5eyLAI?t=657)
7. **Dreaming corrects poisoned memories.** Reflecting over transcripts and notes after the fact fixes a wrong memory that otherwise traps the agent in a loop. [▶ 13:44](https://youtu.be/wrfbI5eyLAI?t=824)
8. **Dreaming compute builds better knowledge representations.** Wikis built from a raw corpus get more useful as dreaming tokens grow, and dreaming fills placeholder gaps and adds an index. [▶ 15:27](https://youtu.be/wrfbI5eyLAI?t=927)

## Concepts
- **formalization**: rewriting a proof in Lean so every step is computer-checked (#1)
- **domain-specific harness**: scaffolding built for one problem, like a proof-graph platform, which this run dropped (#1)
- **coordination tables**: the announce, assignment, notes and landed tables the lead agent created (#2)
- **salience**: a model's sense of what is worth writing to memory (#5, #6)
- **dreaming**: an offline pass where Claude rereads transcripts and notes to correct, consolidate, or build representations like wikis and injected context (#4, #7, #8)
- **poisoned memory**: a wrong note that keeps steering future sessions into the same mistake (#7)

## How it works
```
1,000 sandboxes (1 lead + 999 helpers) ─▶ Git (Lean code) + SQL tables (announce · assign · notes · landed)
session ─▶ transcript + notes ─▶ dreaming ─▶ corrected notes · wiki · injected context ─▶ next session
```
Trade-off: dreaming costs extra compute, and benefit grows with how much is spent. Failure mode: without dreaming, a single wrong memory keeps causing the same regression.

## Evidence
- **#1 · demo:** about 30 hours, 60 statements, real-time monitoring of every tool call plus offline checks every 10 minutes [▶ 2:53](https://youtu.be/wrfbI5eyLAI?t=173)
- **#2 · demo:** the lead created the coordination tables about 5 minutes into the run, without being told to [▶ 3:43](https://youtu.be/wrfbI5eyLAI?t=223)
- **#5 · benchmark:** CL Bench, 40 sequential database questions with fresh sessions between them: Sonnet 4.6 barely gains from memory, larger and newer models gain more [▶ 9:48](https://youtu.be/wrfbI5eyLAI?t=588)
- **#6 · own data:** in Pokémon, Claude 3.7 Sonnet's memory directory is huge and unfocused, Fable 5's tight and strategic, and Fable 5 gets further in the game [▶ 10:57](https://youtu.be/wrfbI5eyLAI?t=657)
- **#7 · own data:** with a misplaced landmark in memory, raw memory regresses at the same spot; with dreaming, Claude passes it to the next level [▶ 14:35](https://youtu.be/wrfbI5eyLAI?t=875)
- **#8 · benchmark:** 25 questions on an acquired company's anonymized corpus: search alone scores 53%, the wiki improves with more dreaming tokens, and wiki plus search beats search alone [▶ 16:17](https://youtu.be/wrfbI5eyLAI?t=977)

## Takeaways
- Coordination is becoming something agents build for themselves, which means a harness can shrink to safety, monitoring and a few shared stores.
- Memory written during a task is myopic, which means it needs a separate consolidation step to stay coherent.
- Give a multi-agent team shared primitives like Git and a database and let the lead design the coordination.
- Schedule dreaming passes over transcripts and notes to correct wrong memories and fill gaps.
- Let agents build wikis over raw corpora and use them alongside search instead of search alone.
