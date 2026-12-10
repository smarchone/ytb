---
type: brief
video: jluFLznjXSo
url: https://youtu.be/jluFLznjXSo
title: "The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran"
speaker: "George Fraser, Fivetran"
published: 2026-12-05
minutes: 27
cite: "[[ytb/ai-engineer/transcripts/2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor]]"
ideas: ["Delete the scaffolding your model outgrew", "Models are commodities; context is the moat", "Give agents the warehouse, not more connectors"]
---
# Connect AI agents to your modeled data warehouse with an in-database map, not an MCP web
George Fraser, Fivetran · 27 min · [▶ watch](https://youtu.be/jluFLznjXSo)

**Context:** Agents can write SQL and throwaway analyses, so dashboards matter less, but agents still need trustworthy business context. Fraser runs Fivetran.

**Questions**
- What is the data team's job once agents do analysis?
- Should agents call SaaS tools or the warehouse?
- Do you need a separate context catalog or vector database?

**Pitch:** AI agents can already write SQL and generate short-lived analytical artifacts, making traditional human-built BI dashboards less central—but agents still need trustworthy business context to give right answers. Fraser argues that data teams should own AI context by reusing the same replicated, dbt-modeled data warehouse they built for human analysts rather than wiring agents directly to messy SaaS systems through an "MCP web." To help agents navigate without buying a separate context catalog or vector database, he proposes storing a lightweight metadata map inside an `AGENTS` schema and indexing unstructured text with the warehouse's built-in vector indexes. As demonstrated with an F1 analyst on BigQuery, this simple, code-defined pattern supports hybrid structured-plus-unstructured queries and improves automatically as models get smarter.

## Claims
1. **The data team's new job is supplying business context to AI, not building static dashboards.** AI can generate disposable charts and answers on demand, but only if grounded in reliable business data. [▶ 1:04](https://youtu.be/jluFLznjXSo?t=64)
2. **AI agents should consume the same modeled data warehouse built for humans.** Replicating systems of record into one warehouse and simplifying them with dbt enables cross-system joins and consistent business definitions for both people and agents. [▶ 4:06](https://youtu.be/jluFLznjXSo?t=246)
3. **Connecting agents directly to SaaS tools via an "MCP web" fails for analytics.** Source systems are messy, vendor query dialects (SOQL, JQL, Slack search) are weak, and cross-source joins are impossible; MCP is best reserved for taking actions or reading single fresh records. [▶ 6:52](https://youtu.be/jluFLznjXSo?t=412)
4. **Store the database map inside the database in an `AGENTS` schema instead of buying a context catalog.** A minimal `agents.root` table of markdown descriptions pointing to tables, columns, and joins gives agents a self-updating guide (like `AGENTS.md` for databases). [▶ 11:22](https://youtu.be/jluFLznjXSo?t=682)
   > "Metadata is a kind of data. Do you know where you could put that metadata about what's in your database? Also in your database."
5. **Agents and databases are mirror-image complements.** Agents interpret open-ended questions and explain answers but remember nothing deterministically, while databases do nothing except remember reliably. [▶ 12:19](https://youtu.be/jluFLznjXSo?t=739)
6. **Keep unstructured text and vector indexes inside the data warehouse.** Modern warehouses handle large text columns and built-in vector indexes, enabling hybrid SQL-plus-vector queries without a separate vector database. [▶ 14:07](https://youtu.be/jluFLznjXSo?t=847)
7. **Simple, code-defined context stacks get better automatically as models improve.** Keeping connectors, dbt models, metadata, and CI evals in code on standard components avoids over-engineered wrappers and lets agents maintain the pipeline themselves. [▶ 26:35](https://youtu.be/jluFLznjXSo?t=1595)

## Concepts
- **MCP web**: connecting an AI agent directly to each SaaS system of record via separate MCP servers instead of querying a centralized warehouse (#3)
- **AGENTS schema**: a lightweight database schema starting with an `agents.root` markdown table that maps normalized tables, columns, and joins for AI agents (#4)
- **hybrid query**: a single SQL query combining a structured filter (such as race year or document type) with a built-in vector search over unstructured text (#6)

## How it works
```
SaaS & unstructured sources ─▶ connectors ─▶ warehouse (normalized dbt tables + vector indexes + AGENTS schema)
                                                    ▲
Slack / Claude / autonomous agents ─▶ MCP ─▶ read agents.root ─▶ run hybrid SQL + vector queries (gated by CI evals)
```
Trade-off: replicated warehouse data has replication latency compared to live federated API calls. Failure mode: pointing an agent at raw tables without an `AGENTS` map or CI evals produces unreliable answers and silent regressions.

## Evidence
- **#2 · own data:** Ramp, Stripe (Kai), DoorDash (Vera), OpenAI, Anthropic, and Fivetran all connect internal data agents—including Fivetran's autonomous support agent—to their existing modeled data warehouses [▶ 2:02](https://youtu.be/jluFLznjXSo?t=122)
- **#4 · demo:** A 5-hour F1 analyst build (BigQuery, dbt vector indexes, 3-table `AGENTS` schema, Python CI evals) read `AGENTS` metadata and answered open-ended questions by combining structured telemetry with vector search over press conference transcripts [▶ 23:25](https://youtu.be/jluFLznjXSo?t=1405)

## Takeaways
- What makes business data legible to human analysts is the same thing that makes it legible to AI, **which** means existing warehouse and dbt investments double as the AI context layer.
- Separating structured data, unstructured text, and metadata across specialized tools breaks hybrid queries, **which** makes keeping all three in one warehouse simpler and more capable.
- **Add** an `AGENTS` schema (`agents.root` plus table, column, and join descriptions) to your existing data warehouse and point your agent's system prompt at it.
- **Pair** data agents with CI evals of known-answer questions so schema or model changes do not silently break analytical accuracy.
