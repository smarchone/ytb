---
type: brief
video: 4P4T9fvAsmA
url: https://youtu.be/4P4T9fvAsmA
title: "What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa"
speaker: "Jeffrey Pinner, Exa"
published: 2026-12-10
minutes: 12
cite: "[[ytb/ai-engineer/transcripts/2026-12-10-what-your-ai-doesn-t-know-the-latest-trends-in-agent-searche]]"
ideas: ["Agents need search built for agents, not people"]
---
# Agents need search built for long queries and short excerpts: it took a benchmark from 9% to 56%
Jeffrey Pinner, Exa · 12 min · [▶ watch](https://youtu.be/4P4T9fvAsmA)

**Context:** Agents now make a large share of web searches, but search was built for people typing three words. Pinner is CTO of Exa, which builds web search for agents.

**Questions**
- Why can't a frontier model answer from what it already knows?
- Why doesn't keyword web search work well for agents?
- What should a search result look like when an agent reads it?

**Pitch:** Models are four to eight months out of date at any moment and trained on about 50 trillion tokens of a 510-trillion-token indexed web, so real tasks need outside knowledge. Agents query in long, constrained sentences that keyword ranking misreads, much valuable data sits behind paywalls, and reading whole pages burns tokens. Exa answers with semantic retrieval (queries and pages embedded in one vector space), partnered and knowledge-graph data behind one API, and query-specific excerpts instead of pages. On Exa's ATLAS benchmark, agents went from 9% with model memory alone to 28% with keyword search to 56% with semantic search and extended data, at 28% lower cost.

## Claims
1. **Model memory alone can't serve real-world agent tasks.** Models are 4–8 months stale and trained on ~50T tokens versus ~510T on the indexed web; success falls off sharply for recent facts. [▶ 1:02](https://youtu.be/4P4T9fvAsmA?t=62)
2. **Agents search in full constrained sentences that keyword search misreads.** People type about three words; agent queries on Exa average 12 words, with 10% over 17, full of dates, versions and places. [▶ 5:36](https://youtu.be/4P4T9fvAsmA?t=336)
3. **Much of the valuable knowledge isn't on the open web.** News, people, financial and research data are paywalled, so crawlers never see them; partnered data closes that gap. [▶ 6:25](https://youtu.be/4P4T9fvAsmA?t=385)
4. **Search for agents should return the answering excerpt, not the page.** Pointing to a page costs about 16x more tokens than a query-specific excerpt. [▶ 9:38](https://youtu.be/4P4T9fvAsmA?t=578)
5. **Better knowledge access improves agents more than their fixed reasoning allows.** Semantic search plus extended data took ATLAS from 9% to 56% and cut cost 28%. [▶ 10:31](https://youtu.be/4P4T9fvAsmA?t=631)

## Concepts
- **parametric memory**: what a model knows from training, without lookups (#1)
- **ATLAS**: Exa's benchmark where agents find matching entities and fill in all their details; a row counts only if fully right (#1, #5)
- **semantic retrieval**: matching query and page meaning in a shared vector space, not keywords (#2, #5)

## How it works
```
crawl ─▶ semantic extraction ─▶ embed + index (+ partnered data, knowledge graph)
agent query ─▶ embed ─▶ nearest matches ─▶ query-specific excerpt ─▶ agent
```
Trade-off: one API hides where the knowledge came from. Failure mode: excerpts are only as good as the query that picks them.

## Evidence
- **#1 · own data:** agents with model memory only score about 9% on ATLAS [▶ 4:44](https://youtu.be/4P4T9fvAsmA?t=284)
- **#2 · own data:** mean agent query on Exa is about 12 words; about 10% are 17+ words [▶ 5:36](https://youtu.be/4P4T9fvAsmA?t=336)
- **#4 · demo:** the Nobel-for-lithium-batteries answer is ~500 characters of a Wikipedia page thousands long [▶ 9:38](https://youtu.be/4P4T9fvAsmA?t=578)
- **#5 · benchmark:** ATLAS rises from 9% (memory) to 28% (keyword search) to 56% (semantic + extended), with 28% lower cost [▶ 7:33](https://youtu.be/4P4T9fvAsmA?t=453)

## Takeaways
- A frontier model is always months behind the world, which means any task on current facts needs a search layer.
- Measure agent search on complete, correct rows, not on whether one result was relevant.
- Return excerpts to agents instead of pages, since reading cost scales with every search.
