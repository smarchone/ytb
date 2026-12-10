---
type: brief
video: K5_ST-kMrvY
url: https://youtu.be/K5_ST-kMrvY
title: "Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean"
speaker: "Chinmay Goyal, Glean"
published: 2026-11-27
minutes: 16
cite: "[[ytb/ai-engineer/transcripts/2026-11-27-stop-paying-llm-prices-for-yes-or-no-answers-chinmay-goyal-g]]"
ideas: ["Most agent steps don't need a frontier model"]
---
# Most AI product steps are bounded decisions, and a decision model beats a general LLM on them for latency, validity and recall
Chinmay Goyal, Glean · 16 min · [▶ watch](https://youtu.be/K5_ST-kMrvY)

**Context:** AI products pay full LLM cost and latency for steps that only pick from a fixed set: classify, route, rank, check. Goyal, an engineer on Glean Assistant, moved several of these steps to Jev, TypeSafe's decision model.

**Questions**
- Which steps in an AI product don't need generation?
- How does a decision model compare to a general LLM or a fine-tuned classifier?
- What changes when outputs are probabilities instead of text?
- When should you use a decision model, an LLM, or fine-tuning?

**Pitch:** Most steps in an AI product are bounded decisions, not generation, yet teams pay LLM prices for them. Glean tried general LLMs, open models, fine-tuned open models and a decision model that returns a choice with probabilities instead of text, and needs only a prompt change when labels change. Rolled out through golden evals, weeks of internal use and A/B tests, the decision model cut expert-routing latency about 8x, delivered follow-up suggestions on time 99.2% of the time with zero invalid outputs, made citation judging reproducible, and raised a security classifier's recall from 31.5% to 90.2%. The rule: if the output can be listed in advance, use a decision model.

## Claims
1. **Most AI product steps are bounded decisions, not generation.** Intent classification, routing, ranking and citation checks pick from known options, yet were paid for at full LLM cost and latency. [▶ 0:01](https://youtu.be/K5_ST-kMrvY?t=1)
2. **A decision model is the best no-training option for classification.** It gets close to a fine-tuned model with no data collection, training or hosting, and a changed taxonomy needs only a prompt edit. [▶ 3:25](https://youtu.be/K5_ST-kMrvY?t=205)
3. **Expert routing is where a decision model justifies added complexity.** It gave higher precision at about 8x lower latency than a general LLM, worth the infrastructure change. [▶ 5:05](https://youtu.be/K5_ST-kMrvY?t=305)
4. **Ranking under a hard time limit favors a decision model.** Follow-up suggestions must land in 1.5-2 seconds; the decision model made it far more often and never produced an invalid output. [▶ 6:54](https://youtu.be/K5_ST-kMrvY?t=414)
5. **Probabilities over options let thresholds tune themselves per deployment.** Instead of yes or no, each option gets a score, and self-learning systems adjust thresholds to each customer's usage. [▶ 8:37](https://youtu.be/K5_ST-kMrvY?t=517)
6. **A decision model makes LLM-as-judge reproducible.** Citation checks gave the same answer across runs, so experiments no longer need repeating, which speeds every engineer. [▶ 10:24](https://youtu.be/K5_ST-kMrvY?t=624)
7. **Replacing self-hosted security classifiers with a decision model raised recall and cut cost.** It removed per-customer GPU classifiers in a single-tenant setup and the engineers maintaining them. [▶ 12:58](https://youtu.be/K5_ST-kMrvY?t=778)
8. **Use a decision model whenever the output can be listed in advance.** Free-form output needs an LLM; fine-tune only when labels are stable and volume high, which is rare. [▶ 14:46](https://youtu.be/K5_ST-kMrvY?t=886)

## Concepts
- **bounded decision**: a step whose answer is one of a set of options known in advance (#1, #8)
- **decision model**: a model that returns a choice with probabilities over the options and no generated text; here Jev (#1, #5)
- **self-tuning thresholds**: per-customer cutoffs on option probabilities, adjusted automatically from usage (#5)

## How it works
```
query + context + candidate options ─▶ decision model ─▶ probability per option
probabilities ─▶ per-deployment threshold (self-tuned) ─▶ choice
```
Trade-off: no generated text, so free-form needs an LLM or a hybrid. Failure mode: integrating it can require significant infrastructure changes.

## Evidence
- **#2 · benchmark:** on Glean's test bed, nearly double base Llama's quality and about 90% of fine-tuned Llama's [▶ 3:25](https://youtu.be/K5_ST-kMrvY?t=205)
- **#3 · benchmark:** test bed with N experts: higher precision at almost 8x lower latency than a general LLM [▶ 5:05](https://youtu.be/K5_ST-kMrvY?t=305)
- **#4 · own data:** suggestions within the time limit in 99.2% of cases vs about 90% with a general LLM [▶ 6:54](https://youtu.be/K5_ST-kMrvY?t=414)
- **#4 · own data:** zero invalid outputs vs about 10% failing guardrails (wrong language, rule violations) with a general LLM, with prompts kept as similar as possible [▶ 7:46](https://youtu.be/K5_ST-kMrvY?t=466)
- **#6 · own data:** across 28-30 citation cases, only one run differed [▶ 11:18](https://youtu.be/K5_ST-kMrvY?t=678)
- **#7 · own data:** first-phase security recall from 31.5% (BERT classifier) to 90.2%, with more than 50% savings including engineering time [▶ 13:46](https://youtu.be/K5_ST-kMrvY?t=826)

## Takeaways
- A yes-or-no step doesn't need a generator, which means LLM cost and latency there is pure overhead.
- A reproducible judge removes the need for repeated eval runs, which means eval speedups compound across every engineer.
- Ask of each AI step whether its output can be listed in advance; if so, try a decision model.
- Fine-tune only when labels are stable and volume is high.
- Soak model changes internally and A/B test them before they reach customers.
