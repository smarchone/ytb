---
type: topic
channel: ai-engineer
updated: 2026-12-18
---
# Human in the Loop

**What is left for people when agents build?** Judgment: what to build, what good looks like, and when to step in. And their attention needs protecting.

## When building is free, judgment is the job

**When agents make building cheap, value moves to judgment.** Producing software stops being scarce. What's left is deciding what's worth building, what good looks like, and how to reach the people who need it.

- **Antigravity's agent view:** an agent asked to make it better kept adding more. The view improved by showing less, and it took a person to decide that. ([[2026-12-05-judgement-is-the-last-job-ishaan-dey-google-deepmind|Dey]] 9:33)
- **Monaco's bet:** as software gets easy to build, go-to-market (knowing the market, timing and buyers) is one of the few advantages left. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 3:59)
- **AI-built apps that look generic:** taste only counts once you can describe it. Makers who lack words for what's wrong can't push a model past their own taste. ([[2026-11-26-execution-is-free-how-ambitious-are-you-jason-liu-openai|Liu]] 8:24)
- **Diffusion's demand factory:** working code is in glut, so engineers point agents at demand. Agents rank market questions, synthesize answers overnight and allocate scarce experiments like pricing tests; customers wanted margin and growth, not more software. ([[2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion|McCarthy]] 13:19)
- **Sonar's safe factory:** it runs dim, not dark. People audit risky code, check the evidence, handle rollbacks and incidents, review architecture and supply the product's why. ([[2026-12-10-building-a-safe-software-factory-andrew-finch-sonar|Finch]] 12:48)
- **Cognition engineer's Slack agent:** it takes the bug work and status updates. The engineer keeps code quality, product direction and "should we build this?", which agents still judge poorly. ([[2026-12-14-do-it-all-with-devin-charlie-meyer-giovanni-d-antonio-cognit|Meyer & D'Antonio]] 6:25)
- **Pi's maker, a year of agent sessions:** agents chase the goal, not a design you will still like later. Knowing when to push back is the key skill, and experienced engineers get clearly better results from the same tool. ([[2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache|Ronacher]] 7:58)
- **Cognition's engineering pods:** any ticket that can be described goes to an agent, so passing tickets along adds little. Teams of two or three now own customer reports, product decisions and testing too. ([[2026-11-18-40x-more-merged-prs-with-2-7x-the-engineers-walden-yan-cpo-c|Yan]] 2:44)
- **After leaving Anthropic, one builder's view:** software is having an industrial revolution and a renaissance at once. Making it is no longer the limit, so each extra bit of quality and creativity is worth more. ([[2026-11-19-the-sweet-side-of-the-bitter-lesson-thariq-shihipar-independ|Shihipar]] 4:51)
- Against: **a vibe-coded strategy game:** it looked right but was dull. Told only to make it more fun, Claude worked for 12 hours, simulated a thousand battles and succeeded, so taste may not stay a human edge. ([[2026-11-17-2026-in-llms-simon-willison|Willison]] 15:55)
- **PostHog's self-driving product:** at least half of its customers take only the reports and leave the PRs. Once a real problem is found and confirmed, any agent can fix it. ([[2026-12-15-our-agents-shipped-6-000-prs-now-they-build-features-alex-le|Lebedev]] 18:57)

See also: Experts, not engineers, define good

## Build only as fast as you understand

**Keep a version of the work you can actually follow, and don't let agents run ahead of it.** Agents make many small choices without asking, so you can end up not knowing your own product. You don't have to read all the code, but you need one readable layer or summary that you do read.

- **A vibe-coded fighting game:** its maker no longer knew what each character did. The agent now owns the engine, while a small folder of plain, English-like files holds the rules a person reads and edits by hand. ([[2026-11-19-the-sweet-side-of-the-bitter-lesson-thariq-shihipar-independ|Shihipar]] 13:08)
- **Pi's maker, rarely reading code now:** the agent writes a short summary page before its final checks, about 70% of the way through. That leaves time to understand the work and change its direction. ([[2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache|Ronacher]] 9:38)

See also: Stop reading diffs; review the decisions

## Experts, not engineers, define good

**In specialized work, domain experts, not engineers, should define what correct means.** Only practitioners know whether the output is good. They write the evals, judge real traces and shape how the agent works.

- **Monaco's sales agents:** domain experts define good output and encode specific plays. Agents built that way reach 30%+ reply rates on warm leads, about 10x the cold average. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 17:00)
- **Monaco's team:** experts and engineers are one team, with shared tools and traces. A top seller leads agent rollout, and sales gets an equal vote on the roadmap. ([[2026-12-01-building-world-class-gtm-into-an-agent-mihail-eric-monaco|Eric]] 19:44)
- **Netflix domains:** each owns 20–50 real failure cases that run in CI on every connector change and model switch. They catch silent regressions. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 11:57)

## Your attention is the bottleneck now

**Treat human attention as the scarce resource agents spend.** Every handback interrupts someone. Interrupt less and at better times, offer choices instead of open questions, deliver where people already work, and cap how much agent work one person juggles.

- **LangChain's proactive agents:** routine output queues for bulk review in tools people already use, like Slack. They interrupt only when something is urgent. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 14:43)
- **Survey of 4,000+ developers:** 52% prompt past their planned stop time, and parallel agents drain attention fast. The fix is structure, not willpower: fewer agents at once, none on the phone in downtime. ([[2026-11-29-i-m-more-productive-but-i-ve-never-felt-so-tired-scott-tolin|Tolinski]] 19:06)
- **A game's software factory:** 50–100 features a day outran the players, who asked for a slower pace and a roadmap because they couldn't play-test it all. More agents needed more humans. ([[2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga|Yegge]] 19:09)
- **Kiro Crew:** each step that took a person out of a job raised sessions per developer: parallel sessions (2–3), memory and schedules on always-on remote machines (10–20), an assembly-line pipeline (20–40), and an orchestrator agent that watches and unsticks the rest (50+). ([[2026-12-11-ship-more-as-a-team-of-one-with-kiro-crew-doug-clauson-kiro|Clauson]] 7:28)
- **Solo agent workflow:** a planning skill states decisions biggest-first with details folded, so a reply like "3B" accepts what came before and leaves the rest unread. A one-word land prompt commits and cleans up, and a noticed bug becomes a new agent workspace without breaking focus. ([[2026-12-11-forget-agi-you-re-surrounded-by-low-hanging-fruit-lucas-meij|Meijer]] 12:13)
- **Composio's security swarm:** it pages a stack's owner only for suspicious activity. Anything merely worth a look waits in a queue published each morning, so nobody is woken for it. ([[2026-12-12-what-it-takes-to-run-a-company-on-agent-swarms-karan-vaidya|Vaidya]] 7:08)
- **Cognition engineer's Slack agent:** the job had become relaying messages between bug reports, PRs and customers. Now each kind of message gets its outcome defined once; the agent fixes, verifies in production and replies to whoever asked. ([[2026-12-14-do-it-all-with-devin-charlie-meyer-giovanni-d-antonio-cognit|Meyer & D'Antonio]] 4:19)
- **Tessl's shared factory:** everyone felt out of the loop once it was on, so daily summaries now go to engineering, sales and support. Agents that need a decision should offer options A, B or C, because open questions are hard to answer. ([[2026-12-14-multiplayer-software-factories-patrick-debois-tessl|Debois]] 16:41)
- **Pi's maker, a year of agent sessions:** 141 projects started, but only 10–15 worked on regularly. Agent hours soared while daily prompts stayed flat. ([[2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache|Ronacher]] 6:08)
- **A developer's year with agents:** the work feels harder, not easier. Agents took the restful tasks, like tidying tests, so only demanding work is left. ([[2026-11-17-2026-in-llms-simon-willison|Willison]] 17:02)
- **OpenAI's Codex team:** an agent watched a Slack channel for late changes, answered a colleague and published docs at midnight on a Sunday. Nobody had to stay up for it. ([[2026-11-17-new-ways-of-working-with-codex-dominik-kundel-charlie-guo-op|Kundel & Guo]] 8:19)
- **PostHog's agent inbox:** customers sent hundreds of reports stopped reading them. Duplicates are now grouped for 15 minutes and a small model ranks the rest; its top 20% holds 58% of the reports PostHog's team opens. ([[2026-12-15-our-agents-shipped-6-000-prs-now-they-build-features-alex-le|Lebedev]] 28:42)
- **Exa's personal agent design:** a monitor on email and calendar asks, for each new event, whether it matters to this user given its memory. Agents like Instinct text at most once or twice a day unless something is urgent. ([[2026-12-17-build-a-personal-agent-with-exa-search-jakub-hojsan-exa|Hojsan]] 59:45)

## Let voice talk while agents work behind it

**A fast voice model keeps talking while slow agents work behind it.** Agents take minutes; a conversation can't pause that long. The voice model hands slow work off through tool calls and narrates the progress that streams back.

- **Gemini Live API:** a voice session delegates to a background reasoning model or a managed agent and speaks its streamed updates. In blind tests people preferred the more fluid voice over the smarter one; cascaded pipelines still win where each stage must be measured. ([[2026-12-09-afk-engineering-part-3-gemini-audio-live-api-thor-schaeff-go|Schaeff]] 19:31)
- **Codex voice:** it works best as a control panel, not dictation. One spoken request can check a review, pull Slack messages and open a new thread, all in the background. ([[2026-11-17-new-ways-of-working-with-codex-dominik-kundel-charlie-guo-op|Kundel & Guo]] 45:10)

See also: Your attention is the bottleneck now

## Point software factories at products you already have

**Software factories work on existing products, not new ideas.** A factory turns requests into shipped code with little human input, which needs a defined target. Usage, feedback and tickets define "the same, but better"; new ideas stay in human-led discovery.

- **Diffusion:** new ideas stay out, because industrializing an unknown builds the wrong thing. Existing products go in, with usage, tickets and promised guarantees as the feedback loop; one takes about a week to stand up. ([[2026-11-26-stop-building-software-factories-justin-mccarthy-diffusion|McCarthy]] 3:22)
- **Factory's signals:** bug reports in Slack, failing CI, error spikes and orphan tickets each feed a workstream that triages them against its goal and writes a spec. Naming your signals comes first; 52% of Factory's PRs now arrive this way. ([[2026-12-12-earning-autonomy-from-missions-to-workstreams-luke-alvoeiro|Alvoeiro]] 14:22)
- **Omnigent's open-source repo:** each reported issue starts an agent that tries to reproduce it. A second agent turns the reproduction into a fix and a PR, and maintainers approve. ([[2026-12-13-agentic-code-review-with-omnigent-elise-gonzales-bradford-ch|Gonzales & Chang]] 58:56)
- **ArtCraft's Photoshop clone:** a famous app is a ready-made target the model already knows. Agents built a working approximation in about 24 hours; matching every feature is slower, at just over 60% so far. ([[2026-11-16-how-i-cloned-adobe-with-ai-brandon-thomas-artcraft|Thomas]] 9:54)
- **PostHog on its own product:** errors, session recordings and support messages feed one pipeline. It found an empty form field blocking 150–200 sign-ups a day and fixed it before anyone filed a ticket. ([[2026-12-15-our-agents-shipped-6-000-prs-now-they-build-features-alex-le|Lebedev]] 14:25)
- **Kiro Crew's own repo:** about 195 issues arrive a day, more than the team can read. Agents sort bugs from feature requests, work on the clear ones and flag the rest for a person. ([[2026-12-16-build-your-first-kiro-crew-app-arundeep-nagaraj-dan-kiuna-aw|Nagaraj & Kiuna]] 5:24)

See also: When building is free, judgment is the job

## Give agents jobs, not tasks

**Hand an agent a lasting goal with a number attached, not a list of steps.** Writing each task keeps a person in every loop. With a goal it can measure, the agent adds the monitoring, plans the work, ships changes and reports back, and people decide only what it escalates.

- **Cognition's GPU tuning:** told only to raise throughput on new Nvidia chips, an agent found eight or nine improvements in about a week. An engineer approved the best ones. ([[2026-11-18-40x-more-merged-prs-with-2-7x-the-engineers-walden-yan-cpo-c|Yan]] 10:40)
- **Cognition's Android app:** an agent was told to keep it level with the iOS app. It built a working app in 44 days, most days without a human message; it had not shipped yet. ([[2026-11-18-40x-more-merged-prs-with-2-7x-the-engineers-walden-yan-cpo-c|Yan]] 12:26)
- **Finding a beep in 40 boxes:** given the goal and five devices as microphones, a model wrote software that located an old detector to within 41 cm. Stating the goal and supplying the tools was the human part. ([[2026-11-17-2026-in-llms-simon-willison|Willison]] 10:00)

See also: Agents earn autonomy the way new hires do

## Let everyone ship through the engineers' factory

**Give non-engineers the engineers' own agent setup instead of letting them build around it.** Code made outside it misses the team's standards and gets redone. Inside it, the same rules, context and reviews apply to whoever asks.

- **Shared company factories:** product owners tired of waiting vibe-coded features themselves, and engineers couldn't merge them. Sending the request through the shared factory applies engineering standards from the start. ([[2026-12-14-multiplayer-software-factories-patrick-debois-tessl|Debois]] 14:44)
- **Cognition engineer's Slack agent:** a business lead reported a broken payment button and the agent began investigating at once. Non-technical colleagues also adjust a live preview in the thread, under the engineer's standards. ([[2026-12-14-do-it-all-with-devin-charlie-meyer-giovanni-d-antonio-cognit|Meyer & D'Antonio]] 15:26)

See also: When building is free, judgment is the job

## A software factory needs its own engineers

**Treat the factory as a product with an owner, the way a platform team owns the cloud setup.** Running agents creates new work: stale context, conflicting instructions, outdated agents and runaway costs. Someone has to design, update and budget the factory, or that work piles up unowned.

- **Tessl's shared factory:** five tickets were filed about the factory itself, and nobody knew who owned them. A factory engineer role is emerging; next on Tessl's list are cost budgets per feature and scheduled upkeep of context and skills. ([[2026-12-14-multiplayer-software-factories-patrick-debois-tessl|Debois]] 23:01)
- **Warp's factory platform:** improving the system is becoming a core engineering skill. Evals, benchmarks and A/B tests are the new debuggers and profilers. ([[2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd|Lloyd]] 6:37)

See also: Your attention is the bottleneck now

## Chat is the wrong screen for most work

**Give each kind of agent work a screen that fits it, instead of running everything through chat.** In a chat you have to keep asking what is done, and older items get lost as the conversation grows. A list suits tasks, a queue suits tickets, and a board suits work that moves through stages.

- **Kiro Crew's backlog app:** about 100 sample issues became cards on a board, with lanes for triage, "needs you" and "ready to merge". A person decides on the cards while agents work in parallel, without opening GitHub. ([[2026-12-16-build-your-first-kiro-crew-app-arundeep-nagaraj-dan-kiuna-aw|Nagaraj & Kiuna]] 3:20)

See also: Your attention is the bottleneck now
