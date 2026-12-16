---
type: topic
channel: ai-engineer
updated: 2026-12-16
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
- **Local AI in production:** traces from a frontier model can seed the tests and training data for a small one. Airbnb reportedly matched frontier quality with a 2-billion-parameter model at 1% of the cost. ([[2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic|Osman]] 37:06)
- **OpenAI's Codex team:** the top reasoning setting often adds cost and overthinking. Run a mid-level model and let it call stronger helpers for hard parts and cheaper ones for tedious work. ([[2026-11-17-new-ways-of-working-with-codex-dominik-kundel-charlie-guo-op|Kundel & Guo]] 51:04)
- **TypeSafe's Jev:** software should call a small decision model the way it calls any function. That puts judgment inside the program instead of in a chatbot beside it. ([[2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai|Almeida]] 10:33)
- **Tracetoon's PR writer:** plain code builds a short evidence brief from the logs, a mid-size model writes, and two small models review. On 20 PRs, cost fell roughly 31–41% and quality rose slightly. ([[2026-12-15-warning-this-pull-request-contains-graphic-content-stephen-c|Chin & Chin]] 15:46)

See also: Cheap tokens can still make an expensive agent

## Cheap tokens can still make an expensive agent

**Compare models on what it costs to finish a task, not on token price or accuracy.** Accuracy hides cost, and price per token hides how many tokens a task takes. Count both money and time.

- **Baseten routers:** they weigh success odds against expected cost per task. A model with 10x cheaper tokens that uses 10x more costs the same. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 4:42)
- **Training those routers:** single benchmark runs were too random to tell signal from luck. Baseten averages several runs per task. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 6:47)
- **Harnesses with equal scores, unequal cost:** the next thing evals should measure is tokens per task. ([[2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid|Schmid]] 11:11)

## Public benchmarks can't pick your model

**Choose models and setups by replaying your own past work, not by reading leaderboards.** Public benchmarks disagree with each other, and models get tuned to score well on them. A test set built from your real tasks shows the trade-off between cost and quality that you will actually get.

- **Open versus closed models:** one benchmark puts closed models over 30% ahead, another puts open ones slightly in front. Your own traces and corrections are a better test. ([[2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic|Osman]] 7:27)
- **Warp's factory platform:** real past tasks are replayed against other models, harnesses or skill sets, then plotted by cost and quality. The same test shows whether removing a skill helps. ([[2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd|Lloyd]] 15:51)
- **The pelican-on-a-bicycle test:** it was a quick personal way to compare models until it became famous. Then a lab showed off every animal on every vehicle, and it stopped telling models apart. ([[2026-11-17-2026-in-llms-simon-willison|Willison]] 4:02)
- **PostHog's scouts:** each agent gets its own checklist of what a good run looks like, then models compete on it. For sales outreach, extra-high effort barely beat medium, and a smaller model fell short. ([[2026-12-15-our-agents-shipped-6-000-prs-now-they-build-features-alex-le|Lebedev]] 26:02)

See also: Cheap tokens can still make an expensive agent

## 10x faster isn't a speedup, it's a new product

**A big enough jump in speed changes where agents can be used.** They move from background helpers to acting while a person or request waits.

- **Gimlet Labs:** coding-agent turns take one to two minutes, and people switch tasks after about 10 seconds. In a demo, a fast inline agent blocked an exploit that a slower one caught only after takeover. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 14:00)
- **Gimlet's chips:** faster tokens cost more energy each. Splitting a model across chip types gets both speed and volume from the same power. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 8:04)
- **One measured agent turn:** inference took 80% of the time, tool calls 18%. At 10x faster inference, tool calls become 67% of the wait. ([[2026-12-03-what-will-you-build-when-ai-is-10x-faster-natalie-serrino-gi|Serrino]] 10:52)
- **Workday prototype:** a decision model runs on every keystroke (~20 ms, about $20 per million judgments). It predicts the action, not the sentence, and opens the right card, like time off or a payslip, as the user types. ([[2026-11-28-autocomplete-for-actions-system-one-from-the-ui-to-the-db-sc|Roberts]] 7:10)
- **Cloudflare at the edge:** its early bet on small edge models failed as models grew to trillions of parameters. Millisecond System 1 models make network latency matter again. ([[2026-11-27-why-cloudflare-became-a-neolab-michelle-chen-cloudflare|Chen]] 9:26)
- Against: **local coding agents:** most of the wait is on shell commands and tool results, not tokens. Even one older GPU is fast enough to be useful. ([[2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic|Osman]] 7:27)
- **Codex Ultrafast:** eight times the speed at six times the cost brings back quick creative back-and-forth on a live page. It barely helps when builds and tests take most of the time. ([[2026-11-17-new-ways-of-working-with-codex-dominik-kundel-charlie-guo-op|Kundel & Guo]] 21:51)

## Kernel wins rarely survive production

**Optimize from the top down: routing, then caching and context, kernels last, measured end to end.** Low-level GPU speedups look good alone but often don't make production faster.

- **Baseten kernels:** benchmark-winning speedups rarely sped up production. The real costs sat in batching, memory movement, launch gaps and CPU loops. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 18:06)
- **Baseten sub-agents:** the model may summarize its own context, but a fresh compacted session starts only when the sub-agent will run long enough to make up for losing its cache. ([[2026-12-06-inference-engineering-for-coding-agents-philip-kiely-baseten|Kiely]] 15:22)
- **A 100x faster tokenizer:** the whole request got only 1.1% faster. Every stage of the pipeline needs tuning, because one fast part barely moves the total. ([[2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic|Osman]] 28:25)

See also: Fix the harness before touching the weights

## Match the hardware to the workload

**Choose the chip by what your agents do, not by its headline numbers.** Reading long prompts is limited by computing power, writing long answers by memory speed, and running many agents by how well the software handles requests together. The software running the model can matter more than the chip.

- **Local machines compared:** with 50 requests at once, an RTX Pro 6000 reached almost 1,300 tokens a second, while the others worked through them one at a time. The gap was in software as well as hardware. ([[2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic|Osman]] 22:59)

See also: Kernel wins rarely survive production
