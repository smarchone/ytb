---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Human in the Loop

**What is left for people when agents build?** Judgment: what to build, what good looks like, and when to step in. And their attention needs protecting.

## When building is free, judgment is the job

**When agents make building cheap, value moves to judgment.** Producing software stops being scarce. What's left is deciding what's worth building, what good looks like, and how to reach the people who need it.

- **Antigravity's agent view:** an agent asked to make it better kept adding more. The view improved by showing less, and it took a person to decide that. ([[2026-12-05-judgement-is-the-last-job-ishaan-dey-google-deepmind|Dey]] 9:33)
- **Monaco's bet:** as software gets easy to build, go-to-market (knowing the market, timing and buyers) is one of the few advantages left. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 3:59)
- **AI-built apps that look generic:** taste only counts once you can describe it. Makers who lack words for what's wrong can't push a model past their own taste. ([[2026-11-26-execution-is-free-how-ambitious-are-you-jason-liu-openai|Liu]] 8:24)
- **Diffusion's demand factory:** working code is in glut, so engineers point agents at demand. Agents rank market questions, synthesize answers overnight and allocate scarce experiments like pricing tests; customers wanted margin and growth, not more software. ([[2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion|McCarthy]] 13:19)

See also: Experts, not engineers, define good

## Experts, not engineers, define good

**In specialized work, domain experts, not engineers, should define what correct means.** Only practitioners know whether the output is good. They write the evals, judge real traces and shape how the agent works.

- **Monaco's sales agents:** domain experts define good output and encode specific plays. Agents built that way reach 30%+ reply rates on warm leads, about 10x the cold average. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 17:00)
- **Monaco's team:** experts and engineers are one team, with shared tools and traces. A top seller leads agent rollout, and sales gets an equal vote on the roadmap. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 19:44)
- **Netflix domains:** each owns 20–50 real failure cases that run in CI on every connector change and model switch. They catch silent regressions. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 11:57)

## Your attention is the bottleneck now

**Treat human attention as the scarce resource agents spend.** Every handback interrupts someone. Interrupt less and at better times, deliver where people already work, and cap how much agent work one person juggles.

- **LangChain's proactive agents:** routine output queues for bulk review in tools people already use, like Slack. They interrupt only when something is urgent. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 14:43)
- **Survey of 4,000+ developers:** 52% prompt past their planned stop time, and parallel agents drain attention fast. The fix is structure, not willpower: fewer agents at once, none on the phone in downtime. ([[2026-11-29-i-m-more-productive-but-i-ve-never-felt-so-tired-scott-tolin|Tolinski]] 19:06)
- **A game's software factory:** 50–100 features a day outran the players, who asked for a slower pace and a roadmap because they couldn't play-test it all. More agents needed more humans. ([[2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga|Yegge]] 19:09)

## Let voice talk while agents work behind it

**A fast voice model keeps talking while slow agents work behind it.** Agents take minutes; a conversation can't pause that long. The voice model hands slow work off through tool calls and narrates the progress that streams back.

- **Gemini Live API:** a voice session delegates to a background reasoning model or a managed agent and speaks its streamed updates. In blind tests people preferred the more fluid voice over the smarter one; cascaded pipelines still win where each stage must be measured. ([[2026-12-09-afk-engineering-part-3-gemini-audio-live-api-thor-schaeff-go|Schaeff]] 19:31)

See also: Your attention is the bottleneck now

## Point software factories at products you already have

**Software factories work on existing products, not new ideas.** A factory turns requests into shipped code with little human input, which needs a defined target. Usage, feedback and tickets define "the same, but better"; new ideas stay in human-led discovery.

- **Diffusion:** new ideas stay out, because industrializing an unknown builds the wrong thing. Existing products go in, with usage, tickets and promised guarantees as the feedback loop; one takes about a week to stand up. ([[2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion|McCarthy]] 3:22)

See also: When building is free, judgment is the job
