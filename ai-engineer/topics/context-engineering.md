---
type: topic
channel: ai-engineer
updated: 2026-12-18
---
# Context Engineering

**Why do company agents give wrong answers?** Bad context more than weak models: conflicting sources, messy archives, no owner.

## Models are commodities; context is the moat

**Every competitor has the same models; only your own knowledge is an edge.** That means a company's records, relationships and past decisions. Kept structured and current, they are the lasting advantage.

- **Netflix, 10,000+ employees:** the AI tool itself changes faster than procurement cycles. What lasts is the company's skills, connectors and context. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 2:50)
- **Private-equity firms:** a clean frontier model with no firm data flagged the same deal risk a senior partner thought was their own insight. The edge left is the firm's records and past judgments. ([[2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs|Zein]] 3:49)
- **Monaco's sales agents:** they rely on live, constantly enriched data, ~30M companies and ~500M people plus sales calls and emails, not a static database. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 8:59)
- **Fivetran's customers:** as AI makes charts and answers on demand, data teams shift from building dashboards to keeping agents' data correct. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 1:04)
- **Cognition's model training:** the math is published, so the edge is proprietary data and knowing what good looks like. Its small SWE-2 Flash model starts from another lab's base model and adds that knowledge through extra training. ([[2026-12-14-do-it-all-with-devin-charlie-meyer-giovanni-d-antonio-cognit|Meyer & D'Antonio]] 36:23)

See also: Give agents the warehouse, not more connectors

## Agents need search built for agents, not people

**A model's own memory is months stale and covers a sliver of the web, so agents need search, but not search built for people.** Agents ask in long sentences full of dates, versions and places, which keyword ranking misreads, and reading whole pages wastes tokens. Search for agents matches meaning (semantic retrieval), reaches paywalled and partner data, and returns only the excerpt that answers.

- **Exa's ATLAS benchmark:** agents answering from model memory got about 9% of rows fully right; keyword search raised that to 28%. Semantic search plus partner data reached 56%, and excerpts instead of whole pages cut cost 28%. ([[2026-12-10-what-your-ai-doesn-t-know-the-latest-trends-in-agent-searche|Pinner]] 10:31)
- **A local model on a new GPU:** asked to change the fan colors, it failed, because the tools came out after its training. With a search engine connected, the same request worked. ([[2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic|Osman]] 32:56)
- **Exa for personal agents:** these agents ask about weather, places and restaurants, so Exa indexed over 200 million places. Highlights are excerpts copied from the page and picked by the query, so the agent should pack its query with detail. ([[2026-12-17-build-a-personal-agent-with-exa-search-jakub-hojsan-exa|Hojsan]] 13:35)

See also: Models are commodities; context is the moat

## Give agents the warehouse, not more connectors

**Give agents the same cleaned, joined, defined data analysts use, not a web of raw connectors.** Many direct connections mean overlapping sources that disagree. Put agent-friendly access on top of the modeled data instead.

- **Netflix connectors:** more connectors made answers less reliable. Two returned 12.4M and ~12M for the same viewership question, and nothing settled which was right. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 4:37)
- **Soal Labs, 20 years of PE folders:** agents get permission-scoped tools that run typed SQL and return small, exact results. Every write goes through review. ([[2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs|Zein]] 23:26)
- **Fivetran, Ramp, Stripe, DoorDash:** data agents use the same modeled warehouse analysts use, where systems are joined and terms defined. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 4:06)
- **5-hour demo build:** the agent's map of the data lived in the warehouse, a small table of plain-language descriptions next to text and vector indexes. No bought context catalog or vector database. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 11:22)
- Against: **OpenAI's Codex team:** for one person's daily work, direct links to Slack, Drive and code pay off. The agent works out which file or colleague a vague request means. ([[2026-11-17-new-ways-of-working-with-codex-dominik-kundel-charlie-guo-op|Kundel & Guo]] 7:17)

See also: When sources disagree, ask who owns the fact

## When sources disagree, ask who owns the fact

**When two correct sources disagree, decide by authority: who owns the fact, and who is asking.** They often measure different things. Connecting both doesn't tell an agent which to trust.

- **Netflix definitions:** tools disagreed because terms differed (what counts as "watched"), scopes overlapped and nobody owned the answer. Owners now catch overlaps before shipping, both answers show their source, and the asker's role decides. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 12:45)
- **Netflix routing:** reversed to ask live systems before the analytics warehouse, since not all operational data reaches the warehouse. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 23:30)

## Check every tool call against an ontology

**Check each tool call against a shared map of the domain's terms and relations (an ontology).** On their own, LLMs sometimes state things that aren't true. Check the input's shape before the call runs and the output's truth after.

- **UC Berkeley neurosymbolic course:** the loop is a data flow with hooks before and after each tool. Pydantic checks form, SHACL shape, SPARQL truth on the knowledge graph, and SWRL rules policy. Terms come from schema.org and FOAF, not invented. ([[2026-11-29-ontologies-as-guardrails-for-agents-frank-coyle-uc-berkeley|Coyle]] 9:32)

See also: When sources disagree, ask who owns the fact
