---
type: brief
video: CPFzXqnxIfk
url: https://youtu.be/CPFzXqnxIfk
title: "Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix"
speaker: "Utkarsh Shrivastava, Netflix"
published: 2026-11-30
minutes: 28
cite: "[[ytb/ai-engineer/transcripts/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]"
ideas: ["Scale the checks to what can't be undone", "Make the worst case small", "Models are commodities; context is the moat", "Give agents the warehouse, not more connectors", "When sources disagree, ask who owns the fact", "Experts, not engineers, define good"]
---
# Connecting more MCP tools breaks enterprise AI until CI evals and three judges settle conflicts
Utkarsh Shrivastava, Netflix · 28 min · [▶ watch](https://youtu.be/CPFzXqnxIfk)

**Context:** Netflix rolled an internal agent suite out to 10,000+ employees. Adding more data connectors made answers less reliable, not more.

**Questions**
- Why do more connectors make an agent less reliable?
- Who decides which source is right when two disagree?
- What has to run in CI when models and connectors change?

**Pitch:** Rolling out an internal agentic suite to over 10,000 Netflix employees showed that connecting more data through MCP actually degrades reliability as tools disagree. Different connectors can both be right—such as analytics reporting average viewership while transactional systems report peak live traffic—leaving the agent to pick one confident, trust-eroding answer. Shrivastava argues MCP solves connection but not authority, so teams must layer platform-level RBAC, domain-owned regression evals in CI across every model, and three conflict judges: owners, evidence and intuition. The result is a joint court between platform and domain teams rather than reactive escalation debugging.

## Claims
1. **The AI model and harness are swappable; lasting enterprise value lives in skills, MCPs and company context.** The adopted AI tool is just the tip of the iceberg and changes faster than procurement cycles. [▶ 2:50](https://youtu.be/CPFzXqnxIfk?t=170)
2. **Every new MCP connector adds another way for an enterprise agent to choose wrong.** MCP lowers the cost of connecting systems, but does not detect or settle disagreements between overlapping tools. [▶ 4:37](https://youtu.be/CPFzXqnxIfk?t=277)
   > "MCP did solve the connection, but did not solve the disagreement."
3. **Enterprise tool collisions stem from three root causes: ambiguous terms, overlapping scope and missing ownership.** Company-specific definitions (like what "watched" means) cannot be solved by an LLM alone. [▶ 6:18](https://youtu.be/CPFzXqnxIfk?t=378)
4. **Platform-level RBAC is a practical starting fence, not a permanent fix.** Restricting connectors by role keeps early collisions down while rolling out, and can be relaxed later as routing matures. [▶ 9:11](https://youtu.be/CPFzXqnxIfk?t=551)
5. **Domain-owned regression evals must run in CI on every connector commit and model switch.** Starting with 20–50 real failure cases prevents silent routing regressions that otherwise become exponentially harder to debug. [▶ 11:57](https://youtu.be/CPFzXqnxIfk?t=717)
6. **Three judges resolve tool conflicts: owners, evidence and intuition.** Owners catch overlapping claims in pre-ship CI, evidence labels both answers instead of picking one by recency or tenure, and intuition uses the asker's role at runtime. [▶ 12:45](https://youtu.be/CPFzXqnxIfk?t=765)
7. **Evaluation and observability stakes jump sharply from reads to reversible writes to irreversible actions.** Updating a shared dashboard demands rollback trails; sending an org-wide email or updating an earnings deck cannot tolerate silent misrouting. [▶ 16:40](https://youtu.be/CPFzXqnxIfk?t=1000)
8. **Route transactional systems before analytics when both claim an entity.** Not all operational data reaches the warehouse, so querying OLTP first and handing off to OLAP covers more questions accurately. [▶ 23:30](https://youtu.be/CPFzXqnxIfk?t=1410)

## Concepts
- **three judges**: the conflict-resolution model—owners (pre-ship CI), evidence (labeling conflicting facts) and intuition (live role context) (#6)
- **silent choice**: an agent returning one confident answer from a recently added or tenured connector when another valid source disagrees (#2, #6)
- **OLAP vs. OLTP collision**: analytics warehouses and transactional systems both validly answering the same question with different definitions (#3, #8)
- **platform-level RBAC**: enforcing role-based access at the query entry layer first so domain teams initially see only their own connectors (#4)

## How it works
```
pre-ship: connector/skill PR + model matrix ─▶ domain CI evals (20-50 cases) + cross-domain platform evals ─▶ Owner judge (collision alert)
runtime:  user query ─▶ platform RBAC ─▶ router (OLTP-first ─▶ OLAP) ─▶ Intuition (role context) + Evidence (label both answers on conflict)
```
Trade-off: CI overlap gates and initial RBAC slow down connector onboarding, and retiring old connectors remains unsolved. Failure mode: shipping connectors without evals, causing silent misrouting and reactive log-diving after user escalations.

## Evidence
- **#2 · own data:** Across Netflix's 10,000+ employee agentic suite, asking "how many people watched Rousey vs. Carano?" returned 12.4M from analytics (card average) and then ~12M from a newly added transactional connector (peak live traffic)—both true, but eroding user trust [▶ 5:28](https://youtu.be/CPFzXqnxIfk?t=328)
- **#8 · own data:** Netflix built a default MCP layer over existing internal APIs rather than making every team write bespoke MCPs, and reversed routing from analytics-first to transactional-first after seeing warehouse gaps [▶ 23:30](https://youtu.be/CPFzXqnxIfk?t=1410)

## Takeaways
- Enterprise agent suites expose pre-existing data ownership ambiguity, **which** means MCP adoption is an organizational governance problem as much as a technical one.
- Returning one confident number when two systems legitimately disagree destroys trust faster than admitting ambiguity, **which** means labeling both sources is the safer fallback.
- **Start** with 20–50 curated failure cases in CI and run them on every skill commit and model swap before adding more connectors.
- **Use** the asker's role to disambiguate queries—asking interactively when unclear, or stating the chosen assumption in long-running agents.
