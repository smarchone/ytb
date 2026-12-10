---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Cost and speed

Agents spend most of their money and time waiting on models. Speakers measure cost per finished task, send each step to the cheapest model that can do it, and only then work on raw speed.

## Most agent steps don't need a frontier model

Most steps in an agent's work are simple, and sending them all to the largest model is slow and expensive. The idea is to match each step to the cheapest thing that can do it well: plain code, a small fast model, or the frontier model only when needed.

- In UiPath's automations, fast decision models screen events in parallel and call a slower, tool-using agent only when there's enough evidence; customers who replaced LLM calls this way saw ~50x faster responses at 7.1x lower cost. ([[2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst|Vikram & Bernstein]] 3:13)
- For email routing, UiPath used a frontier model offline to refine the categories, then ran production on the small model alone. ([[2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst|Vikram & Bernstein]] 13:08)
- Processing private-equity archives, Soal Labs runs cheap deterministic tools before any LLM: exact hashing alone removes 25–35% of files and near-duplicate detection another 25–40%. ([[2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs|Zein]] 11:36)
- At Baseten, routing comes before any other optimization: a router that reads a cheap model's internal activations to predict task difficulty cut cost 72% with under a point of quality lost. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 10:48)
- At Glean, most AI steps (intent classification, expert routing, ranking, citation checks) pick from known options, so they moved to a decision model: ~8x lower latency on routing, follow-up suggestions on time in 99.2% of cases vs ~90% with no invalid outputs, and security recall from 31.5% to 90.2%; free-form output still goes to an LLM. ([[2026-11-27-stop-paying-llm-prices-for-yes-or-no-answers-chinmay-goyal-g|Goyal]] 14:46)
- Cloudflare trained its own small System 1 models for tool pruning, value extraction and log reading; in a demo the agent reached the same answer with one LLM call instead of six, 94% fewer LLM tokens and about half the time. ([[2026-11-27-why-cloudflare-became-a-neolab-michelle-chen-cloudflare|Chen]] 14:44)
- At ZoomInfo, a cheap judge decides alone when it is confident and hands the uncertain middle to an LLM judge; it was confident on about 7 of 10 steps and caught 74 of 82 bad accepts there. ([[2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo|Kennedy]] 7:59)

See also: Cheap tokens can still make an expensive agent

## Cheap tokens can still make an expensive agent

Accuracy alone hides how much an agent costs, and token prices hide how many tokens a task takes. The idea is to compare models and setups on what it costs, in money and time, to finish a task.

- Baseten's model routers compare success odds against expected cost per task, since a model with 10x cheaper tokens that uses 10x more of them costs the same. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 4:42)
- Training those routers, Baseten found single benchmark runs too random to separate real signal from luck, and averages several runs per task. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 6:47)
- Comparing harnesses that scored the same but cost differently, the next thing evals should measure is tokens per task. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 11:11)

## 10x faster isn't a speedup, it's a new product

Faster inference is usually treated as a convenience. The idea is that a large enough jump in speed changes what agents can be used for, moving them from background helpers into places where they act while a person or request is waiting.

- With coding-agent turns at one to two minutes (people switch tasks after about 10 seconds), Gimlet Labs pursues much faster inference; in a demo, a fast inline agent blocked an exploit that a slower one caught only after the app was taken over. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 14:00)
- Because faster tokens cost more energy per token, Gimlet splits a model across different chip types to get both speed and volume from the same power. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 8:04)
- In one measured agent turn, inference took 80% of the time and tool calls 18%; making inference 10x faster leaves tool calls at 67% of the wait. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 10:52)
- In a Workday prototype, a decision model fast and cheap enough to run on every keystroke (~20 ms, about $20 per million judgments) predicts the action rather than the sentence and opens the right card, like time off or a payslip, as the user types. ([[2026-11-28-autocomplete-for-actions-system-one-from-the-ui-to-the-db-sc|Roberts]] 7:10)
- Cloudflare's early bet on small models at the edge failed as models grew to trillions of parameters, but millisecond System 1 models make network latency matter again. ([[2026-11-27-why-cloudflare-became-a-neolab-michelle-chen-cloudflare|Chen]] 9:26)

## Kernel wins rarely survive production

Low-level GPU speedups look good in isolation but often don't make a production system faster. The idea is to optimize from the top: routing first, then caching and context handling, and kernels last, measured end to end.

- At Baseten, kernel speedups that won benchmarks rarely sped up production, because the real costs sat in batching, memory movement, launch gaps and CPU loops. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 18:06)
- For sub-agents, Baseten lets the model summarize its own context but only starts a fresh compacted session when the sub-agent will run long enough to make up for losing its cache. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 15:22)

See also: Fix the harness before touching the weights
