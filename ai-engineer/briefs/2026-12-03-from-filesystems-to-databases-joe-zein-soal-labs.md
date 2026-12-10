---
type: brief
video: EQHbmhPT4oY
url: https://youtu.be/EQHbmhPT4oY
title: "From Filesystems to Databases — Joe Zein, Soal Labs"
speaker: "Joe Zein, Soal Labs"
published: 2026-12-03
minutes: 27
cite: "[[ytb/ai-engineer/transcripts/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]"
ideas: ["Models are commodities; context is the moat", "Give agents the warehouse, not more connectors", "Most agent steps don't need a frontier model"]
---
# Turning messy enterprise folders into an AI-ready system of record requires an eight-stage Postgres pipeline, not just RAG or MCP connectors
Joe Zein, Soal Labs · 27 min · [▶ watch](https://youtu.be/EQHbmhPT4oY)

**Context:** Pointing agents at 20 years of messy private-equity folders through RAG or raw connectors gives inconsistent answers and burns tokens. Zein's Soal Labs builds the alternative.

**Questions**
- If models and harnesses are rented, what is a firm's lasting edge?
- How do you turn legacy archives into a system of record cheaply?
- How should agents read and write it?

**Pitch:** Connecting an AI agent to 20 years of messy private equity folders via RAG or raw MCP connectors produces inconsistent answers, missed relationships, and high token burn. Zein argues that models, harnesses, and skills are all rented commodities, so a firm's only durable edge is its structured institutional context—facts, relationships, and past judgment stored in a relational system of record. Soal Labs builds that asset with an eight-stage pipeline that exhausts cheap deterministic tools first (hashing, MinHash, PyMuPDF, OCR, spaCy, GLiNER) before escalating leftovers to LLMs, resolves entities with co-occurrence graphs and Splink, and stores everything in Postgres with mandatory provenance. Thin, permission-scoped MCP tools then serve compact SQL rows to any agent while confidence-gated human review keeps the database trustworthy.

## Claims
1. **Models, harnesses, tools, and skills are commoditized; institutional context is a firm's only durable edge.** A clean frontier model already reproduces generic investment reasoning, leaving a firm's own records, relationships, and past decisions as the only asset competitors cannot rent. [▶ 3:49](https://youtu.be/EQHbmhPT4oY?t=229)
   > "The bottom layer, which is your records, your relationships, who you know, the past decisions, why you made them, why you messed up is really the only thing that a competitor cannot rent."
2. **RAG, raw MCP connectors, personal second brains, and generic harnesses all fail without a shared system of record.** RAG can't aggregate across duplicates, MCP forces models to do slow runtime joins over half-empty CRMs, and markdown folders lack shared truth or permissions. [▶ 5:01](https://youtu.be/EQHbmhPT4oY?t=301)
3. **Institutional context has three traceable tiers—raw evidence, a resolved system of record, and derived judgment.** Passed deals, IC memos, financial model version diffs, and board packs capture firm judgment alongside numbers, provided every record traces back to its source document. [▶ 9:41](https://youtu.be/EQHbmhPT4oY?t=581)
4. **Extract legacy archives through an eight-stage cascade that runs cheap deterministic methods before touching an LLM.** Deduplicating with SHA-256 and MinHash/LSH, classifying with metadata rules, triaging PDFs with PyMuPDF/OCR, and tagging with spaCy and GLiNER leave only empty fields for typed LLM extraction. [▶ 11:36](https://youtu.be/EQHbmhPT4oY?t=696)
5. **Entity resolution combines blocking, co-occurrence graphs, statistical record linkage, and explicit human-review bands.** Splink learns field match probabilities via unsupervised EM using string similarity and NetworkX neighborhood overlap; scores above 0.95 auto-merge, 0.5–0.95 go to a human, and Leiden splits over-chained clusters. [▶ 20:43](https://youtu.be/EQHbmhPT4oY?t=1243)
6. **Store the system of record in Postgres and run graphs as an ephemeral compute step, not a second database.** Postgres provides transactions, row-level security, recursive CTEs for multi-hop queries, and SQL that LLMs write fluently, while NetworkX or igraph compute graph scores and write results back as rows. [▶ 22:33](https://youtu.be/EQHbmhPT4oY?t=1353)
7. **Serve agents through permission-scoped MCP tools backed by typed SQL, and route all writes through confidence-gated review.** Returning small, deterministic SQL rows prevents context flooding, while nightly batch APIs, intake UIs, and reviewed harness writes keep the archive current. [▶ 23:26](https://youtu.be/EQHbmhPT4oY?t=1406)

## Concepts
- **system of record**: a single relational database (Postgres) holding resolved domain entities—people, accounts, deals, industry, and metrics—with `NOT NULL` document provenance (#2, #3, #6)
- **extraction cascade**: a staged pipeline where each field is filled by the cheapest method (API map → spaCy → GLiNER → typed LLM tool call) and only leftovers escalate (#4)
- **co-occurrence graph**: a temporary NetworkX graph linking entities that appear in the same documents so neighborhood overlap (Jaccard / Adamic-Adar) can disambiguate ambiguous names (#5, #6)
- **confidence router**: a three-band policy where high-confidence outputs auto-accept with sampling, middle-band outputs go to human review, and low-confidence outputs re-extract (#5, #7)

## How it works
```
files + emails + CRMs ─▶ 1. crawl ─▶ 2. dedupe (SHA-256, MinHash/LSH) ─▶ 3. classify ─▶ 4. parse (PyMuPDF/VLM/OCR)
  ─▶ 5. extract cascade (spaCy → GLiNER → Pydantic LLM) ─▶ 6. resolve (blocking → NetworkX → Splink → Leiden)
  ─▶ 7. load into Postgres (provenance + RLS) ─▶ 8. scoped MCP SQL tools + reviewed writes + intake UIs
```
Trade-off: heavy upfront data engineering and human-in-the-loop review screens. Failure mode: skipping review or syncing a separate graph database creates silent errors and drift—and a tool right only 70% of the time gets 0% adoption.

## Evidence
- **#1 · own data:** Prompting a clean frontier model on a real credit deal with zero firm data immediately flagged customer concentration—the exact risk a senior credit MD thought was his unique instinct [▶ 2:54](https://youtu.be/EQHbmhPT4oY?t=174)
- **#4 · own data:** Exact SHA-256 hashing eliminates 25–35% of private equity archive files and MinHash/LSH near-deduplication removes another 25–40% with zero model calls [▶ 12:31](https://youtu.be/EQHbmhPT4oY?t=751)

## Takeaways
- Frontier models improve for every competitor equally, **which** means structured institutional context is the only layer that compounds exclusively for you.
- Running graph algorithms over projected Postgres tables avoids maintaining a second database, **which** keeps writes transactional and queries in SQL that agents already write well.
- **Exhaust** deterministic hashing, rules, OCR, and lightweight NER before calling an LLM on legacy document archives.
- **Make** human review part of the product with explicit confidence bands, and shift over time from excavating old files to capturing structure at intake.
