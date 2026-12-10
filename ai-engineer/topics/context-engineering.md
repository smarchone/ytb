---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Context Engineering

Inside companies, agents fail less from weak models than from bad context: conflicting sources, messy archives, no owner. Speakers treat the company's own structured data as the asset and give agents the same modeled data people use.

## Models are commodities; context is the moat

Models, harnesses and skills are available to every competitor. What isn't is a company's own knowledge: its records, relationships and past decisions. The idea is that this context, kept structured and current, is the lasting advantage.

- Rolling out agents to 10,000+ Netflix employees showed the AI tool itself changes faster than procurement cycles; what lasts is the company's skills, connectors and context. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 2:50)
- Working with private-equity firms, a clean frontier model with no firm data flagged the same deal risk a senior partner thought was their own insight; what's left as an edge is the firm's own records and past judgments. ([[2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs|Zein]] 3:49)
- Monaco's sales agents rely on live data that keeps being enriched, ~30M company and ~500M people records plus sales calls and emails, rather than a static database. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 8:59)
- As AI starts producing charts and answers on demand, Fivetran's data-team customers are shifting from building dashboards to keeping the data agents rely on correct. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 1:04)

See also: Give agents the warehouse, not more connectors

## Give agents the warehouse, not more connectors

Wiring an agent straight into many business tools gives it overlapping sources that disagree. The idea is to give agents the same cleaned, joined and defined data that analysts use, with agent-friendly access on top, rather than a web of raw connectors.

- At Netflix, adding more connectors made answers less reliable: two of them returned 12.4M and ~12M for the same viewership question, and nothing settled which was right. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 4:37)
- Turning 20 years of private-equity folders into a system of record, Soal Labs gives agents permission-scoped tools that run typed SQL and return small, exact results, and sends every write through review. ([[2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs|Zein]] 23:26)
- At Fivetran, and at Ramp, Stripe and DoorDash, data agents use the same modeled warehouse analysts use, where systems are already joined and terms defined. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 4:06)
- In a 5-hour demo build, the agent's map of the data lived inside the warehouse, as a small table of plain-language descriptions next to text and vector indexes, instead of a bought context catalog or vector database. ([[2026-12-05-the-new-job-of-the-data-team-is-providing-context-to-ai-geor|Fraser]] 11:22)

See also: When sources disagree, ask who owns the fact

## When sources disagree, ask who owns the fact

Two internal sources can both be correct and still give different answers, because they measure different things. Connecting both doesn't tell an agent which to trust. The idea is to decide by authority: who owns the fact, what each source actually measures, and who is asking.

- At Netflix, tools disagreed because terms meant different things (what counts as "watched"), scopes overlapped and nobody owned the answer; owners now catch overlaps before shipping, both answers are shown with their source, and the asker's role decides at runtime. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 12:45)
- Netflix also reversed its routing to ask live systems before the analytics warehouse, since not all operational data reaches the warehouse. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 23:30)

## Check every tool call against an ontology

LLMs are probabilistic, so on their own they will sometimes state things that aren't true. The idea is to wrap them in logic: agree on a shared ontology of the domain's terms and relations, then check each tool call against it, the shape of its input before it runs and the truth of its output after.

- Teaching neurosymbolic agents at UC Berkeley, the loop is drawn as a data flow with hooks before and after each tool; there Pydantic checks form, SHACL shape, SPARQL queries on the knowledge graph truth, and SWRL rules policy, with terms borrowed from schema.org and FOAF rather than invented. ([[2026-11-29-ontologies-as-guardrails-for-agents-frank-coyle-uc-berkeley|Coyle]] 9:32)

See also: When sources disagree, ask who owns the fact
