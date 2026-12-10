---
type: brief
video: 5hhlNHRVxB4
url: https://youtu.be/5hhlNHRVxB4
title: "Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday"
speaker: "Scott Roberts, Workday"
published: 2026-11-28
minutes: 12
cite: "[[ytb/ai-engineer/transcripts/2026-11-28-autocomplete-for-actions-system-one-from-the-ui-to-the-db-sc]]"
ideas: ["Every new skill can break old behavior", "10x faster isn't a speedup, it's a new product"]
---
# A System One model fast enough to run per keystroke turns typing into actions and replaces the retrieval stack with a SQL filter
Scott Roberts, Workday · 12 min · [▶ watch](https://youtu.be/5hhlNHRVxB4)

**Context:** Workday's users mostly make quick requests (see my pay, book time off) or wade through piles of data, and an agentic loop pays for an LLM call at every step of both. Roberts, a principal engineer at Workday, experiments with the decision model Jev as a System One model in the UI and in the database.

**Questions**
- Why not run every step of an agent loop through an LLM?
- How is a decision model different from a classifier we already have?
- How can a UI help users finish a task instead of finishing their sentence?
- Can a decision model replace embeddings, a vector DB and a reranker for filtering records?

**Pitch:** Agent loops spend slow, expensive LLM reasoning on steps that are really just conditionals. A decision model like Jev answers those conditionals as probabilities over categories, works out of the box without a golden dataset or training, and is fast and cheap enough to run like a type-ahead. Workday uses it to pick the right action card while the user types, so "what was my pay last period" opens the payslip instead of a chat. In the database, Jev runs as a DuckDB function that scores every resume against a natural-language criterion, replacing the embed-retrieve-rerank pipeline: 117 records in 2.3 seconds for almost no cost.

## Claims
1. **An agent loop with an LLM at every step uses too much intelligence and the wrong tool.** Routing, deciding and judging don't need slow deliberate reasoning. [▶ 1:02](https://youtu.be/5hhlNHRVxB4?t=62)
2. **A System One model is a conditional with probabilities.** It returns a probability per category, and scoring is probability plus sort. [▶ 1:56](https://youtu.be/5hhlNHRVxB4?t=116)
3. **A decision model generalizes where a classifier needs training.** No golden dataset or retraining; added context shifts the answer in seconds. [▶ 2:48](https://youtu.be/5hhlNHRVxB4?t=168)
4. **Autocomplete should predict the action, not the question.** Guessing the sentence doesn't get the user to the answer; opening the right interface does. [▶ 4:40](https://youtu.be/5hhlNHRVxB4?t=280)
5. **A decision model cheap enough to run per keystroke can render UI as the user types.** Jev picks the intent card; the owning domain team decides how to fill it progressively. [▶ 7:10](https://youtu.be/5hhlNHRVxB4?t=430)
6. **Every new action card needs a collision eval before merge.** Cards must not steal each other's intents, and no-card requests fall through to chat. [▶ 8:06](https://youtu.be/5hhlNHRVxB4?t=486)
7. **A decision model inside the database replaces embeddings, vector search and reranking.** Score every row with a natural-language criterion in SQL and order by the score. [▶ 9:06](https://youtu.be/5hhlNHRVxB4?t=546)

## Concepts
- **System One model**: a fast, cheap decision model for intuitive steps, as opposed to slow deliberate LLM reasoning (#1, #2)
- **autocomplete for actions**: predicting what the user wants to do and showing the interface for it, not the rest of the sentence (#4, #5)
- **action card**: a UI panel for one intent (payslip, time off, meeting, person lookup) that Jev selects and a domain team fills (#5, #6)

## How it works
```
keystrokes ─▶ Jev scores intent per card ─▶ best card renders ─▶ domain team's questions fill it
SELECT ... jev_score(resume, 'criterion') ─▶ ORDER BY score ─▶ top matches
```
Trade-off: every row is scored, which works because each judgment costs almost nothing. Failure mode: cards with overlapping intents collide, hence the merge eval.

## Evidence
- **#3 · demo:** "is a fish a pet?" ~50/50; "in a bowl" yes; "on my plate" clearly not, each in ~20 ms [▶ 3:46](https://youtu.be/5hhlNHRVxB4?t=226)
- **#5 · demo:** time off, payslip, meeting booking and person lookup cards appear as the query is typed (synthetic data, not in production) [▶ 5:31](https://youtu.be/5hhlNHRVxB4?t=331)
- **#5 · own data:** about $20 per million judgments [▶ 7:10](https://youtu.be/5hhlNHRVxB4?t=430)
- **#6 · own data:** 96% accuracy across seven cards plus chat [▶ 8:06](https://youtu.be/5hhlNHRVxB4?t=486)
- **#7 · demo:** "qualified to do plumbing?" scores ML resumes full of "pipeline" very low, where lexical search would match; 117 records in 2.3 s wall time [▶ 10:51](https://youtu.be/5hhlNHRVxB4?t=651)

## Takeaways
- Most agent steps are conditionals, which means they can be answered by a decision model instead of an LLM turn.
- A judgment that costs almost nothing can run on every keystroke or every row, which means places once too slow or expensive for AI become usable.
- Look for every step in your pipeline that is too expensive or too slow and test a decision model there.
- Run a collision eval on new intents before merging them into a router.
