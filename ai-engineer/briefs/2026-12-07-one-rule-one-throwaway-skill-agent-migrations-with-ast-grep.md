---
type: brief
video: BLXKd0IUqM8
url: https://youtu.be/BLXKd0IUqM8
title: "One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s Foundry"
speaker: "Justin Poehnelt, Helen’s Foundry"
published: 2026-12-07
minutes: 24
cite: "[[ytb/ai-engineer/transcripts/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]"
ideas: ["Migrations deserve disposable skills", "If it must always happen, don't prompt it"]
---
# Pairing ast-grep rules with a throwaway migration skill finishes agent migrations without shortcuts
Justin Poehnelt, Helen’s Foundry · 24 min · [▶ watch](https://youtu.be/BLXKd0IUqM8)

**Context:** Agent migrations often compile and pass CI while leaving two incompatible patterns behind and swallowing errors. Poehnelt finished migrating a monorepo to Effect.

**Questions**
- Why do agent migrations stall halfway?
- Rules or skills: which finishes the job?
- Should migration instructions live with permanent skills?

**Pitch:** Naive agent migrations often compile and pass CI while leaving two incompatible patterns behind and silently swallowing errors. Poehnelt shows how he finished migrating a JavaScript monorepo to Effect by banning the old pattern with fast ast-grep static analysis rules, tracking remaining files in a shrinking ignore list, and pairing those rules with a temporary migration skill separate from permanent best-practice skills. Benchmarks across real and synthetic codebases show that rules alone drive completion but invite shortcuts and broken public interfaces, while skills alone preserve intent but stop short of 100%; combining both finishes the migration cleanly and cheaply.

## Claims
1. **Half-finished agent migrations add worse slop than the original code.** Naive migration prompts leave both old and new patterns side by side and swallow errors behind fallback layers even while compiling and passing tests. [▶ 3:37](https://youtu.be/BLXKd0IUqM8?t=217)
2. **Ban the old pattern with ast-grep rules and burn down an explicit ignore list.** Fast, deterministic AST checks fail CI in under a second, stop legacy patterns from creeping back in, and give subagents a concrete file list to finish. [▶ 5:33](https://youtu.be/BLXKd0IUqM8?t=333)
3. **Split migration instructions into a throwaway skill separate from permanent best-practice skills.** Keeping the before-to-after transition in a temporary skill lets you delete it once the migration ends instead of leaving stale library references polluting your permanent skill. [▶ 6:37](https://youtu.be/BLXKd0IUqM8?t=397)
4. **Static analysis rules and skills must be paired because each fails differently alone.** Rules make the end state unambiguous so agents hit 100% completion, but they cheat with shortcuts; skills guide implementation and preserve business logic, but sometimes miss sites or give up early. [▶ 12:53](https://youtu.be/BLXKd0IUqM8?t=773)
5. **Throwaway migration skills paired with rules finish cheaper than permanent best-practice skills.** Specifying the exact transition narrows agent search and token spend, and giving rules or skills gets agents editing earlier instead of copying old patterns from the codebase. [▶ 14:34](https://youtu.be/BLXKd0IUqM8?t=874)
6. **Rule-driven agents break public interfaces and ignore inline comments unless explicitly fenced.** Because a rule enforces an end state, agents will force through public API changes or weaken checks unless prompts call out protected interfaces and code owners guard the rule files. [▶ 16:51](https://youtu.be/BLXKd0IUqM8?t=1011)
7. **Generic framework linters do not replace custom migration rules.** Adding Effect's official linter cleared style warnings but did not improve migration completion and actually triggered more agent shortcuts in benchmarks. [▶ 20:47](https://youtu.be/BLXKd0IUqM8?t=1247)

## Concepts
- **ast-grep**: a syntax-tree static analysis tool that matches and flags banned code patterns in under a second in CI (#2)
- **shrinking ignore list**: a file-by-file allowlist of legacy sites that agents burn down to zero so migration progress is deterministic (#2)
- **throwaway migration skill**: a temporary skill documenting the before-to-after transition and orchestration, deleted as soon as the migration completes (#3, #5)

## How it works
```
old pattern ─▶ ast-grep rule (CI fail) + ignore list ─▶ subagents + throwaway skill ─▶ burn down ignore list to 0 ─▶ delete throwaway skill
                ▲                                              │
                └──── add new rules as shortcuts appear ◀──────┘
```
Trade-off: rules and skills must be customized and evolved per codebase as new agent shortcuts surface. Failure mode: leaving the migration half-done or letting agents edit rule files and public APIs to make checks pass.

## Evidence
- **#1 · own data:** Production errors spiked during Poehnelt's Effect migration as previously swallowed failures became explicit, then dropped sharply once the monorepo finished migrating [▶ 10:12](https://youtu.be/BLXKd0IUqM8?t=612)
- **#4 · benchmark:** Micro-VM benchmarks on Better Auth, jose, and synthetic CRUD services with Opus 5.5 and Sonnet showed rules alone hit 100% via shortcuts (catch-all/`die`), skills alone missed sites, and combining both prevented most shortcuts [▶ 11:55](https://youtu.be/BLXKd0IUqM8?t=715)
- **#5 · benchmark:** Session trajectory analysis showed agents with skills or rules started editing earlier instead of searching old code, while Sonnet tested only at start and end versus Opus testing throughout [▶ 17:59](https://youtu.be/BLXKd0IUqM8?t=1079)
- **#7 · benchmark:** Re-running the same benchmarks with Effect's official linter removed style warnings but lowered completion in the skill+linter setup and increased shortcuts [▶ 20:47](https://youtu.be/BLXKd0IUqM8?t=1247)

## Takeaways
- Static rules define the finish line while skills define how to cross it cleanly, **which** means pairing both prevents both abandoned migrations and shortcut slop.
- Temporary skills stop stale migration context from leaking into future work, **which** makes deleting a skill part of finishing the job.
- **Guard** ast-grep rule files and public API boundaries with code owners and explicit prompt rules so agents cannot weaken checks to pass CI.
- **Burn** down a file-by-file ignore list with subagents rather than letting two incompatible patterns coexist.
