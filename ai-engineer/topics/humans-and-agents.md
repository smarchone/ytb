---
type: topic
channel: ai-engineer
updated: 2026-12-10
---
# Humans and agents

When agents do the building, people's job shifts to judgment: what to build, what good looks like, and when to step in. Speakers also warn that always-on agents eat attention, so people have to protect it.

## Cheap building moves value to judgment

When agents make building cheap, producing software stops being the scarce part. The idea is that value moves to judgment: deciding what is worth building, what good looks like, and how to reach the people who need it.

- Shipping Antigravity, an agent asked to make something better kept adding more; the agent view improved by showing less, and it took human judgment to decide that. ([[2026-12-05-judgement-is-the-last-job-ishaan-dey-google-deepmind|Dey]] 9:33)
- Building sales agents at Monaco rests on a bet: as software gets easy to build, go-to-market (knowing the market, timing and buyers) is one of the few advantages left. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 3:59)

## Domain experts define what good looks like

In specialized work, whether an agent's output is good depends on knowledge only practitioners have. The idea is to put domain experts, not engineers, in charge of defining correctness: they write the evals, judge real traces and shape how the agent works.

- At Monaco, domain experts define what a good sales agent output is and encode specific plays; agents built that way reach 30%+ reply rates on warm leads, about 10x the cold average. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 17:00)
- Monaco also runs experts and engineers as one team: shared tools and traces, a top seller leading agent rollout, and sales with an equal vote on the roadmap. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 19:44)
- At Netflix, each domain owns 20–50 real failure cases that run in CI on every connector change and model switch, catching silent regressions. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 11:57)

## Attention is the scarce resource

Agents that work in the background hand results back to people, and every interruption costs attention. The idea is to treat human attention as the limited resource: fewer, better-timed interruptions, delivered where people already work, and limits on how much agent work one person juggles.

- LangChain's proactive agents queue routine output for bulk review in tools people already use, like Slack, and interrupt only when something is urgent. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 14:43)
- A survey of 4,000+ developers found 52% prompt past their planned stop time and that juggling parallel agents drains attention fast; the answer is structure, not willpower: fewer agents at once and none on the phone in downtime. ([[2026-11-29-i-m-more-productive-but-i-ve-never-felt-so-tired-scott-tolin|Tolinski]] 19:06)

## Voice front, agent in the background

Agents take minutes to finish, but a voice conversation can't pause for minutes. The idea is to split the two: a fast voice model keeps the conversation going and hands slow work to a reasoning model or a remote agent through tool calls, then narrates the progress that streams back.

- With Gemini's Live API, a voice session delegates to a background reasoning model or a managed agent in a sandbox and speaks its streamed updates; in blind comparisons people preferred the more fluid voice over the smarter one, though cascaded pipelines still win where each stage must be measured and controlled. ([[2026-12-09-afk-engineering-part-3-gemini-audio-live-api-thor-schaeff-go|Schaeff]] 19:31)

See also: Attention is the scarce resource
