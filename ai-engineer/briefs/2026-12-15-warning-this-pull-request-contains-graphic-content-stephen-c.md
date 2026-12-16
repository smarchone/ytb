---
type: brief
video: 8DEN90VhnRo
url: https://youtu.be/8DEN90VhnRo
title: "Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin"
speaker: "Stephen Chin, Neo4j, Cassandra Chin"
published: 2026-12-15
minutes: 26
cite: "[[ytb/ai-engineer/transcripts/2026-12-15-warning-this-pull-request-contains-graphic-content-stephen-c]]"
ideas: ["Ask agents for proof, not code", "Agents shouldn't grade their own work", "Most agent steps don't need a frontier model"]
---
# Pull requests written from the agent's logs are more accurate, and cheaper, than ones written from its memory
Stephen Chin, Neo4j, Cassandra Chin · 26 min · [▶ watch](https://youtu.be/8DEN90VhnRo)

**Context:** Agents write confident pull request (PR) descriptions that claim tests and changes that never happened. Cassandra Chin built Tracetoon, an open-source tool that writes PR descriptions (and comics) from agent logs. Stephen Chin of Neo4j added Relate, Neo4j's new embedded graph database, announced in this talk.

**Questions**
- Why do AI-written PR descriptions get the facts wrong?
- When does a passing test count as evidence?
- How can cheaper models write and check PRs without losing accuracy?

**Pitch:** A coding agent asked to describe its work relies on a context that has been compressed many times, so it invents or misorders what happened. Tracetoon goes back to the recorded session logs, drafts the description from them, and has a separate reviewer check each claim. That was accurate but costly. Building a small evidence brief first, with ordinary code and a graph linking each change to its reason and its tests, let cheap models do the reviewing. On 20 PRs, quality rose slightly and cost fell by roughly a third.

## Claims
1. **AI-written PR descriptions go wrong because the agent writes from compressed memory.** The longer the session, the more its context is compacted, and the more it forgets and invents. [▶ 2:13](https://youtu.be/8DEN90VhnRo?t=133)
2. **A passing test is evidence only if it ran on the final code.** PRs often cite checks that ran before the last change. [▶ 7:15](https://youtu.be/8DEN90VhnRo?t=435)
3. **An accurate PR description needs a separate review step.** Even a top model with the right context makes factual errors and overstatements in one pass, and the reviewer can slip too. [▶ 8:55](https://youtu.be/8DEN90VhnRo?t=535) [▶ 9:46](https://youtu.be/8DEN90VhnRo?t=586)
4. **Good evidence lets cheaper models do the checking.** A graph links each change to its reason and its tests, so the model reads a short brief instead of raw logs. [▶ 13:09](https://youtu.be/8DEN90VhnRo?t=789)
5. **PR writing needs a mid-size model; reviewing can use small ones.** Small models write stiff bulleted lists, but two run well in parallel as reviewers, one for accuracy and one for completeness. [▶ 10:40](https://youtu.be/8DEN90VhnRo?t=640) [▶ 15:46](https://youtu.be/8DEN90VhnRo?t=946)
6. **Evidence gathering should be plain code, not a model.** Collecting logs and building the brief runs in memory, fast and the same way every time, with no tokens spent. [▶ 17:35](https://youtu.be/8DEN90VhnRo?t=1055)

## Concepts
- **trace**: the recorded log of an agent session: prompts, commands, edits and results (#1)
- **evidence brief**: the small set of linked facts a PR writer needs, pulled from the traces (#4)
- **graph neighborhood**: the facts directly connected to one change, such as its code, reason and checks (#4)

## How it works
```
session logs for the branch ─▶ graph (change · reason · check) ─▶ evidence brief ─▶ mid-size writer
draft ─▶ 2 small reviewers in parallel (accuracy, completeness) ─▶ PR
```
Trade-off: finding this setup took heavy token spend up front. Failure mode: reviewers can misread the order of runs, such as two checks that ran at the same time.

## Evidence
- **#2 · demo:** In the project's own PR #8, the final description ties 71 passing tests to the submitted code [▶ 18:30](https://youtu.be/8DEN90VhnRo?t=1110)
- **#4 · benchmark:** On 20 PRs, with several models and repeated runs, the graph version scored 2 points higher on Claude and 4.4 on Codex, out of 100 [▶ 19:35](https://youtu.be/8DEN90VhnRo?t=1175)
- **#5 · benchmark:** The same test cut PR cost by roughly 31–41%, depending on the model [▶ 19:35](https://youtu.be/8DEN90VhnRo?t=1175)

## Takeaways
- An agent's account of its own work is a recollection, which means the log is the only real witness.
- Rerun every check after the last edit, before the PR claims it passed.
- Prepare the facts with code first, then try a smaller model.
- Check a project's contribution rules before adding generated images to a PR.
