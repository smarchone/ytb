---
type: brief
video: TvsF67C2F54
url: https://youtu.be/TvsF67C2F54
title: "How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic"
speaker: "Jarred Sumner, Anthropic"
published: 2026-11-24
minutes: 22
cite: "[[ytb/ai-engineer/transcripts/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]"
ideas: ["Build the verifier before the agent"]
---
# Tests that predate the project are what make millions of agent-written lines shippable
Jarred Sumner, Anthropic · 22 min · [▶ watch](https://youtu.be/TvsF67C2F54)

**Context:** Claude Code runs on Bun and spends much of its CPU time compiling JavaScript on the fly. Sumner, Bun's creator, had agents write an ahead-of-time compiler for Bun, a multi-million-line PR that went through five rewrites in about a month.

**Questions**
- How do you trust millions of lines of code that agents wrote?
- When is a rewrite in another language safe, and when isn't it?
- How do you run a project with 140 agents writing code at once?
- What does the human actually do all day?

**Pitch:** Half of a typical JavaScript app's CPU time goes to just-in-time compilation, so Claude
Code needed to use less memory and start faster. Rewriting it in Rust would have meant porting its
tests, and rewritten tests can't be trusted, so the team made JavaScript faster with an
ahead-of-time compiler instead. Sumner argues the testing plan decides the build plan: existing suites
from Bun, WebKit, test262 and others that agents couldn't have touched, plus JIT, AOT and type-stripped
runs that must agree, plus fuzzing. After five rewrites, the shipping version uses about 4x less memory
and starts about 2x faster, with the human's job mostly pushing the agents to aim higher.

## Claims
1. **How you can verify the code decides how you build it.** The approach to a large agent project follows from how you'll prove it works. [▶ 1:47](https://youtu.be/TvsF67C2F54?t=107)
2. **A language rewrite is safe only when the tests sit outside the language.** Bun's TypeScript tests ran against both the Zig and Rust versions; Claude Code's would have to be ported, so they made JavaScript faster instead. [▶ 3:38](https://youtu.be/TvsF67C2F54?t=218)
   > "As soon as you're rewriting the tests, then you can't really trust the tests anymore."
3. **Tests that predate the project are ones agents couldn't have gamed.** Existing suites from Bun, WebKit and others did most of the checking, and you still have to confirm the tests actually catch bugs. [▶ 6:22](https://youtu.be/TvsF67C2F54?t=382)
4. **Three builds that must agree make a compiler testable at scale.** Run an app with the JIT, AOT-compiled and with types stripped; if all three behave the same it works, and agent-written generators fuzz more cases. [▶ 8:16](https://youtu.be/TvsF67C2F54?t=496)
5. **Large agent projects should write in one batch, then fix.** During the writing phase run a single build instead of constant compiles, then hand fixing to long-lived subagents that keep the code in context. [▶ 9:07](https://youtu.be/TvsF67C2F54?t=547)
6. **Agent code can pass and still be slop.** One version guessed API usage from property names and planning produced 1,500 markdown files, so a human still has to read it. [▶ 10:49](https://youtu.be/TvsF67C2F54?t=649)
7. **For an unshipped large project, rewriting beats refactoring.** The compiler was rewritten five times, each time for memory, code quality or build time. [▶ 21:00](https://youtu.be/TvsF67C2F54?t=1260)
8. **Models underestimate what they can do and must be pushed.** They size up ideas, talk themselves out of them and invent rules, settling for tiny gains. [▶ 19:12](https://youtu.be/TvsF67C2F54?t=1152)
   > "If you don't act ambitiously, then the models will start having 0.1% improvements instead of 10% improvements."

## Concepts
- **AOT vs JIT**: compiling all code before it runs instead of on demand while it runs (#1, #4)
- **types as predictions**: the compiler treats TypeScript types as guesses to check, not facts (#4)
- **predating tests**: test suites written before the project, so agents couldn't have bent them (#2, #3)
- **batch, then fix**: write most code at once without builds, then converge with many fixing agents (#5)
- **hourly scorecard**: an agent posts key metrics every hour against the previous version so drift shows up (#3)

## How it works
```
TypeScript ─▶ AOT compiler (types as predictions) ─▶ proven monomorphic → field access, else runtime check
app ─▶ run as JIT · AOT · types stripped ─▶ outputs must agree ─▶ fuzzers generate more programs
```
Trade-off: compile time, which JavaScript users don't expect (50 s on one version was too slow). Failure mode: code heavy on eval or `new Function` falls back to the interpreter and runs slower than the JIT.

## Evidence
- **#3 · own data:** suites used: Bun's own tests plus WebKit's, test262 and Cloudflare's; Bun's test runner itself runs in AOT mode [▶ 7:24](https://youtu.be/TvsF67C2F54?t=444)
- **#5 · own data:** the third version had 140 agents writing all the code at the same time [▶ 11:40](https://youtu.be/TvsF67C2F54?t=700)
- **#6 · own data:** one version treated any object with a property named `archive` as possibly using `Bun.archive` [▶ 10:49](https://youtu.be/TvsF67C2F54?t=649)
- **#7 · own data:** v1 made Claude Code a gigabyte, v4 compiled in 50 s and ran to 900,000 lines, v5 builds in under 20 s with good code [▶ 12:46](https://youtu.be/TvsF67C2F54?t=766)
- **#7 · benchmark:** the result uses about 4x less memory and starts about 2x faster for Claude Code [▶ 4:38](https://youtu.be/TvsF67C2F54?t=278)
- **#7 · benchmark:** on JetStream 3, Bun AOT beats both JavaScriptCore's JIT and V8 in most tests; slower on eval-heavy uglify-js [▶ 18:11](https://youtu.be/TvsF67C2F54?t=1091)

## Takeaways
- The test suite, not the code, is the scarce asset in an agent project, which means a rewrite that also rewrites the tests has nothing left to trust.
- Pick the build approach only after deciding how you'll verify it, using tests the agents didn't write.
- Run the same program through independent paths that must agree, then fuzz them to find bugs.
- Re-measure continuously, for example with an hourly scorecard, so quality doesn't drift unnoticed.
- Ask leading questions and push agents to try harder when they settle for small wins.
