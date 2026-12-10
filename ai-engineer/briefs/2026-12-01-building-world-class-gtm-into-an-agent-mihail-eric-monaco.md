---
type: brief
video: TI9MiZJnFSg
url: https://youtu.be/TI9MiZJnFSg
title: "Building World-Class GTM into an Agent — Mihail Eric, Monaco"
speaker: "Mihail Eric, Monaco"
published: 2026-12-01
minutes: 29
cite: "[[ytb/ai-engineer/transcripts/2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco]]"
ideas: ["Models are commodities; context is the moat", "Agents should learn while they sleep", "When building is free, judgment is the job", "Experts, not engineers, define good"]
---
# Vertical GTM agents win by encoding seller judgment in dynamic data, reflections and expert evals
Mihail Eric, Monaco · 29 min · [▶ watch](https://youtu.be/TI9MiZJnFSg)

**Context:** As software gets easier to build, go-to-market is one of the last edges, and automated outreach fails without sellers' judgment. Eric builds Monaco's sales agents.

**Questions**
- What does a vertical agent need beyond a model?
- How does sales memory keep improving?
- Who defines a correct answer in a domain like sales?

**Pitch:** As software becomes easier to build, go-to-market becomes one of the few remaining sources of advantage, yet automating outreach fails without the judgment of experienced sellers. Eric explains how Monaco encodes sales craft into a five-layer vertical harness: a dynamically enriched world model, sandboxed workspaces with custom MCP tools, an evolving user-and-org memory updated via "reflections," opinionated plus customer-built workflows, and expert-graded evals. Equally important is org design—dogfooding the product internally, sharing traces and MCP tools across sales and engineering, and embedding top sellers directly into the product team. Focused agents built on this stack—such as re-engagement and lookalike prospecting—deliver multiples of standard cold-outbound reply rates.

## Claims
1. **As software commoditizes, go-to-market is one of the few remaining sources of alpha.** World-class GTM combines deep market knowledge, buyer timing and judgment, repeatable workflows, and continuous adaptability. [▶ 3:59](https://youtu.be/TI9MiZJnFSg?t=239)
   > "In this world of increasingly commoditized software, go-to-market is one of the few remaining sources of alpha."
2. **A vertical AI harness needs live, dynamically enriched domain data—not just static records.** Combining a proprietary world model with ongoing enrichment from transcribed sales calls and emails keeps every customer's sales motion current. [▶ 8:59](https://youtu.be/TI9MiZJnFSg?t=539)
3. **Seeded user and org memory must evolve continuously through a two-step reflections loop.** Platform events like booked meetings or closed deals trigger candidate reflections that are ranked and periodically promoted into shared memory. [▶ 12:19](https://youtu.be/TI9MiZJnFSg?t=739)
4. **Combine opinionated built-in agents with a customer agent builder for niche workflows.** Encode universal GTM playbooks directly into your optimized harness, while letting customers author vertical-specific workflows you cannot foresee. [▶ 13:09](https://youtu.be/TI9MiZJnFSg?t=789)
5. **In vertical AI, agent correctness is always contextual and must be defined by domain experts.** Traces are the foundation, but only subject matter experts can judge whether a sales agent's output is actually good. [▶ 15:12](https://youtu.be/TI9MiZJnFSg?t=912)
   > "Agent correctness is always contextual. In the case of vertical AI, there is no absolute correctness."
6. **Encoding specific sales plays into focused multi-channel agents dramatically outperforms generic cold outbound.** Re-engaging ghosted warm leads and prospecting lookalikes of closed-won accounts convert far higher than cold sequences. [▶ 17:00](https://youtu.be/TI9MiZJnFSg?t=1020)
7. **Shipping vertical AI requires tight cultural and technical cross-pollination between domain experts and engineers.** Dogfooding the product, sharing MCP tools and trace dashboards, embedding a top seller as head of agent deployment, and giving sales equal roadmap votes turn domain craft into software. [▶ 19:44](https://youtu.be/TI9MiZJnFSg?t=1184)

## Concepts
- **world model**: Monaco's domain data layer combining static company/people records with dynamic enrichment from calls and emails (#2)
- **reflections**: an event-driven pipeline (similar to dreaming) that extracts candidate user and org learnings from platform outcomes and promotes them into memory (#3)
- **re-engagement agent**: an agent encoding timing and framing strategies to revive warm prospects who previously ghosted (#6)
- **lookalike agent**: an agent that turns a closed-won customer into targeted multi-channel outreach to peer accounts (#6)
- **Monaco for Monaco**: internal dogfooding where Monaco's own sales team is the first customer of its agent platform (#7)

## How it works
```
static data + live calls/emails ─▶ world model + custom MCP ─▶ micro-VM workspace ─▶ opinionated & custom GTM agents
platform events (meetings/closed-won) ─▶ reflections ─▶ ranked candidates ─▶ user & org memory ─┘
agent traces (Braintrust) ─▶ domain-expert evals (100+ tasks) ─▶ workflow & harness iteration
```
Trade-off: building a custom vertical harness, world model and MCP costs more upfront than wrapping a generic agent. Failure mode: letting seeded org memory go stale as a customer's sales motion shifts, or letting engineers grade vertical outputs without domain experts.

## Evidence
- **#2 · own data:** Monaco's world model holds ~30M company records and ~500M people records, enriched with thousands of transcribed sales calls and hundreds of thousands of emails per org [▶ 7:56](https://youtu.be/TI9MiZJnFSg?t=476)
- **#5 · own data:** Monaco runs expert-informed evaluations over 100+ sales-lifecycle agent tasks using traces in Braintrust and Judgment Labs [▶ 15:12](https://youtu.be/TI9MiZJnFSg?t=912)
- **#6 · own data:** Re-engagement agents reach 30%+ reply rates on warm leads (~10x cold average); lookalike agents reach ~5.8% cold reply rates vs. 2–3% best-case cold outbound, contributing to $15M closed deals [▶ 17:00](https://youtu.be/TI9MiZJnFSg?t=1020)

## Takeaways
- Generic agent architectures are easy to copy, **which** means defensibility in vertical AI comes from live domain data, evolving memory and expert-calibrated workflows.
- Putting non-technical domain experts inside the same trace tools and product decisions removes translation loss, **which** turns tacit craft into runnable software faster.
- **Instrument** agent traces from day one and give domain experts direct access to inspect and grade them.
- **Embed** top domain practitioners directly into the product org and pair opinionated core agents with a bring-your-own-workflow builder.
