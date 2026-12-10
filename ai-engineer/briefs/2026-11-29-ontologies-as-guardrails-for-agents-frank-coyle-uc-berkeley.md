---
type: brief
video: 438fSpJ-FjE
url: https://youtu.be/438fSpJ-FjE
title: "Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley"
speaker: "Frank Coyle, UC Berkeley"
published: 2026-11-29
minutes: 27
cite: "[[ytb/ai-engineer/transcripts/2026-11-29-ontologies-as-guardrails-for-agents-frank-coyle-uc-berkeley]]"
ideas: ["Check every tool call against an ontology"]
---
# Agents need logical constraints around a probabilistic core, and an ontology checked at the loop's tool steps supplies them
Frank Coyle, UC Berkeley · 27 min · [▶ watch](https://youtu.be/438fSpJ-FjE)

**Context:** An agent can make a well-formed tool call that still breaks the rules of its domain, because the model inside it doesn't store facts. Coyle, a UC Berkeley instructor who worked on expert systems, joins agentic AI with ontologies, the older lineage of formal shared definitions.

**Questions**
- Why do capable LLMs still need guardrails?
- Where in an agent loop can checks go?
- How do you start an ontology without inventing every term yourself?
- Which tools validate an agent's data against an ontology?

**Pitch:** LLMs reason in a probabilistic latent space and don't look up facts, so hallucination is part of the system; what makes them powerful, and worrying, is that they now control loops. Drawn as a data flow, an agent loop exposes points between steps where code can validate a tool call's input and the tool's output, and hooks like pre- and post-tool-use make those points available without changing the loop. The constraints come from an ontology: agree on terms first, borrow vocabulary from schema.org, FOAF, SKOS and PROV-O, then add RDFS and OWL rules that let a knowledge graph infer new facts. Pydantic, SHACL, SPARQL and SWRL then check form, shape, truth and policy: probabilistic reasoning inside, logical constraints outside.

## Claims
1. **Neurosymbolic AI puts probabilistic reasoning inside and logical constraints outside.** It joins the agentic AI lineage with the ontology lineage. [▶ 2:11](https://youtu.be/438fSpJ-FjE?t=131)
2. **Hallucinations are not a flaw of LLMs but part of a probabilistic system.** LLMs don't store facts; they decide in a latent space of embeddings. [▶ 4:11](https://youtu.be/438fSpJ-FjE?t=251)
3. **Control of loops is what makes LLMs powerful.** By Böhm and Jacopini, sequence, conditionals and loops are enough to compute anything computable. [▶ 5:56](https://youtu.be/438fSpJ-FjE?t=356)
4. **An agent loop drawn as a data flow shows where guardrails go.** Between steps, validate the shape of a tool's input before it runs and the semantics of its output after. [▶ 9:32](https://youtu.be/438fSpJ-FjE?t=572)
5. **Hooks are ready-made guardrail points.** Pre-tool-use, post-tool-use and prompt-submit events let checks run without editing the loop. [▶ 11:09](https://youtu.be/438fSpJ-FjE?t=669)
6. **An ontology starts with everyone agreeing on definitions.** The ladder runs taxonomy, ontology, knowledge graph, then guardrails. [▶ 13:43](https://youtu.be/438fSpJ-FjE?t=823)
   > "Is a hot dog a sandwich?"
7. **Borrow terms from existing ontologies before inventing your own.** schema.org, FOAF, SKOS and PROV-O already name most common concepts; naming is the hard part. [▶ 16:12](https://youtu.be/438fSpJ-FjE?t=972)
8. **RDFS and OWL let a knowledge graph infer facts nobody wrote down.** Domain and range, transitive, inverse and functional properties generate new triples, and relations can carry their own provenance. [▶ 20:59](https://youtu.be/438fSpJ-FjE?t=1259)
9. **A validation stack around the ontology checks form, shape, truth and policy.** Pydantic for well-formed data, SHACL for shape, SPARQL for whether a claim is true, SWRL for rules. [▶ 23:51](https://youtu.be/438fSpJ-FjE?t=1431)

## Concepts
- **ontology**: a formal specification of a shared conceptualization (Gruber): classes, attributes and relations that enable reasoning (#1, #6)
- **neurosymbolic AI**: LLM agents combined with formal logical systems (#1)
- **brain in a box**: the LLM as tokens in, tokens out; the surrounding code does everything else (#2, #4)
- **guardrail opportunity**: a point between loop steps, or a hook, where code can check what the LLM produced (#4, #5)
- **ontology ladder**: taxonomy (agreed glossary and synonyms) ─▶ ontology ─▶ knowledge graph (facts) ─▶ guardrails (#6)
- **ontology pick and roll**: pick terms from established ontologies, then build on them (#7)
- **knowledge graph**: the actual facts of a domain stored as triples (#6, #8)

## How it works
```
prompt ─▶ LLM ─▶ stop_reason = tool_use ─▶ [pre-tool check: Pydantic, SHACL] ─▶ tool runs
tool result ─▶ [post-tool check: SPARQL against the knowledge graph, SWRL rules] ─▶ back to LLM
ontology (borrowed terms + RDFS/OWL rules) ─▶ feeds both checks
```
Trade-off: the ontology takes up-front agreement on definitions. Failure mode: none shown; expert systems faded because expertise didn't scale.

## Evidence
- **#7 · demo:** OntoExplorer takes a domain description or documents and lists matching existing ontologies, e.g. 12 related FOAF terms [▶ 19:11](https://youtu.be/438fSpJ-FjE?t=1151)

## Takeaways
- An LLM is a brain in a box that now runs loops, which means the safety work lives in the code between its steps, not in the model.
- A valid tool call can still break domain rules, which means shape checks alone are not guardrails.
- Agree on a glossary and synonyms with your organization before building an ontology.
- Borrow terms from schema.org, FOAF, SKOS or PROV-O before naming your own.
- Attach checks to pre- and post-tool-use hooks instead of editing the agent loop.
