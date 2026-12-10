---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Inference Cost

**Where do an agent's money and time go?** Mostly into waiting on models. Measure cost per finished task, route each step to the cheapest model that can do it, then work on speed.

## Most agent steps don't need a frontier model

**Send each step to the cheapest thing that does it well: plain code, a small model, or the frontier model only when needed.** Most steps are simple. Sending them all to the largest model is slow and expensive.

- **UiPath automations:** fast decision models screen events in parallel and call a slower agent only on enough evidence. Customers who replaced LLM calls this way saw ~50x faster responses at 7.1x lower cost. ([[2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst|Vikram & Bernstein]] 3:13)
- **UiPath email routing:** a frontier model refined the categories offline. Production runs on the small model alone. ([[2026-12-02-your-automation-is-overthinking-it-chibi-vikram-kevin-bernst|Vikram & Bernstein]] 13:08)
- **Soal Labs PE archives:** cheap deterministic tools run before any LLM. Exact hashing removes 25–35% of files; near-duplicate detection another 25–40%. ([[2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs|Zein]] 11:36)
- **Baseten routing:** it comes before any other optimization. A router reading a cheap model's activations to predict difficulty cut cost 72% for under a point of quality. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 10:48)
- **Glean:** most AI steps pick from known options (intent, routing, ranking, citation checks), so they moved to a decision model. Routing latency fell ~8x, follow-ups landed on time 99.2% vs ~90%, and security recall rose from 31.5% to 90.2%. Free-form output still goes to an LLM. ([[2026-11-27-stop-paying-llm-prices-for-yes-or-no-answers-chinmay-goyal-g|Goyal]] 14:46)
- **Cloudflare's System 1 models:** small in-house models prune tools, extract values and read logs. In a demo the agent needed one LLM call instead of six, 94% fewer LLM tokens and about half the time. ([[2026-11-27-why-cloudflare-became-a-neolab-michelle-chen-cloudflare|Chen]] 14:44)
- **ZoomInfo judges:** a cheap judge decides alone when confident and hands the uncertain middle to an LLM judge. It was confident on about 7 of 10 steps and caught 74 of 82 bad accepts there. ([[2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo|Kennedy]] 7:59)

See also: Cheap tokens can still make an expensive agent

## Cheap tokens can still make an expensive agent

**Compare models on what it costs to finish a task, not on token price or accuracy.** Accuracy hides cost, and price per token hides how many tokens a task takes. Count both money and time.

- **Baseten routers:** they weigh success odds against expected cost per task. A model with 10x cheaper tokens that uses 10x more costs the same. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 4:42)
- **Training those routers:** single benchmark runs were too random to tell signal from luck. Baseten averages several runs per task. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 6:47)
- **Harnesses with equal scores, unequal cost:** the next thing evals should measure is tokens per task. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 11:11)

## 10x faster isn't a speedup, it's a new product

**A big enough jump in speed changes where agents can be used.** They move from background helpers to acting while a person or request waits.

- **Gimlet Labs:** coding-agent turns take one to two minutes, and people switch tasks after about 10 seconds. In a demo, a fast inline agent blocked an exploit that a slower one caught only after takeover. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 14:00)
- **Gimlet's chips:** faster tokens cost more energy each. Splitting a model across chip types gets both speed and volume from the same power. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 8:04)
- **One measured agent turn:** inference took 80% of the time, tool calls 18%. At 10x faster inference, tool calls become 67% of the wait. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 10:52)
- **Workday prototype:** a decision model runs on every keystroke (~20 ms, about $20 per million judgments). It predicts the action, not the sentence, and opens the right card, like time off or a payslip, as the user types. ([[2026-11-28-autocomplete-for-actions-system-one-from-the-ui-to-the-db-sc|Roberts]] 7:10)
- **Cloudflare at the edge:** its early bet on small edge models failed as models grew to trillions of parameters. Millisecond System 1 models make network latency matter again. ([[2026-11-27-why-cloudflare-became-a-neolab-michelle-chen-cloudflare|Chen]] 9:26)

## Kernel wins rarely survive production

**Optimize from the top down: routing, then caching and context, kernels last, measured end to end.** Low-level GPU speedups look good alone but often don't make production faster.

- **Baseten kernels:** benchmark-winning speedups rarely sped up production. The real costs sat in batching, memory movement, launch gaps and CPU loops. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 18:06)
- **Baseten sub-agents:** the model may summarize its own context, but a fresh compacted session starts only when the sub-agent will run long enough to make up for losing its cache. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 15:22)

See also: Fix the harness before touching the weights
