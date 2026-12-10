---
type: brief
video: Xyb1Bn_L2U4
url: https://youtu.be/Xyb1Bn_L2U4
title: "How 21 People Built a $100M+ Agent Company — Quinn Slack, Amp"
speaker: "Quinn Slack, Amp"
published: 2026-11-25
minutes: 18
cite: "[[ytb/ai-engineer/transcripts/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]"
ideas: ["Ask agents for proof, not code", "Make the worst case small"]
---
# A hiring freeze forced a 21-person team to run everything through the agent, and it reached $100M+ ARR at 40-50x the efficiency
Quinn Slack, Amp · 18 min · [▶ watch](https://youtu.be/Xyb1Bn_L2U4)

**Context:** Slack was CEO of Sourcegraph, a 200-person enterprise code-search company, and found he couldn't make it agent-first even from the top. He spun Amp out with 21 people who, for a year, couldn't hire anyone.

**Questions**
- Why is it so hard to make an existing company agent-first?
- How do you ship constantly without breaking production?
- What does a company look like when the agent is where all work happens?
- Is building your own SaaS replacement now sensible?

**Pitch:** Agents changed how software is built, sold and organized, but a 200-person company with sales calls, code review and enterprise checklists could not change fast enough, even with its CEO pushing. Slack spun Amp out with 21 people and, unable to hire for a year, was forced to work differently: no task tracker, no support system, no PMs, one meeting a week, and every piece of work done in agent threads. Risk is managed by tiny pushes the agent monitors, agents prove their work, and a bug report triggers a loop that fixes it, finds everyone else affected and apologizes to them. The result is a profitable product past $100M ARR that he says runs 40-50x more efficiently than a traditional company, and his advice is to leave companies that won't let agents reshape them.

## Claims
1. **"Enterprise ready" is a dead strategy for AI products, and features no longer differentiate.** Building to the median buyer's checklist makes a product obsolete in about three months, and any feature a product proves, competitors' agents can copy. [▶ 2:35](https://youtu.be/Xyb1Bn_L2U4?t=155)
2. **A small team where everyone has a large stake outperforms a larger one.** Skin in the game makes people better at everything, and AI makes it possible to run with far fewer people. [▶ 4:42](https://youtu.be/Xyb1Bn_L2U4?t=282)
   > "Skin in the game, it's like this spiritual thing for the soul of great people."
3. **All work, including team communication, can live in the agent.** Amp dropped Jira, task tracking and a support system; issues raised in a shared thread go straight to the agent to fix. [▶ 6:39](https://youtu.be/Xyb1Bn_L2U4?t=399)
4. **Pushing constantly in tiny, monitored steps lowers risk.** Add logging first, push a small change, let the agent watch it for an hour, or run a shadow system to compare results case by case. [▶ 7:28](https://youtu.be/Xyb1Bn_L2U4?t=448)
5. **Agents can prove their work with checks no human would have the patience for.** Comparing every rendered frame to remove UI jitter, or producing many variants at once instead of one at a time. [▶ 8:24](https://youtu.be/Xyb1Bn_L2U4?t=504)
6. **A bug report should close a full loop, not just a ticket.** The agent fixes it, the reporter gets an apology and credits, and the logs are searched for everyone else who hit the same error so they are told proactively. [▶ 9:25](https://youtu.be/Xyb1Bn_L2U4?t=565)
7. **Building the 4% of a SaaS product you use now beats buying it.** Amp built its own CRM instead of Salesforce: the 2% of features it uses plus 2% of integration with its own stack. [▶ 12:20](https://youtu.be/Xyb1Bn_L2U4?t=740)
8. **A company with no PMs and one weekly meeting can work when everyone owns a share.** Everyone talks to customers and does whatever is needed; the guidance is "follow your energy". [▶ 14:48](https://youtu.be/Xyb1Bn_L2U4?t=888)
   > "Get out of the cage."

## Concepts
- **enterprise ready**: building to the median enterprise buyer's checklist so a sales team can sell it (#1)
- **skin in the game**: every one of the 21 holding a large equity stake (#2, #8)
- **thread**: an Amp agent session, also used as the team's place to talk and hand off work (#3)
- **shadow system**: running the new implementation beside the old one and checking it computes the same result in every case (#4)
- **bug report loop**: fix, apologize with credits, find others affected in the logs, notify them (#6)

## How it works
```
bug report ─▶ agent fixes + ships ─▶ email + credits to reporter
logs ─▶ agent finds others who hit the same error ─▶ proactive apology ─▶ more feedback next time
```
Trade-off: every bug costs an apology and credits. Failure mode: it breaks when a fix has to pass through a PM, designers or an owning team.

## Evidence
- **#2 · own data:** Amp stayed at 21 people for a year while competitors hired, shown on a log chart [▶ 5:50](https://youtu.be/Xyb1Bn_L2U4?t=350)
- **#5 · demo:** agent compared every frame of a page load to remove jitter, and generated many versions of the dictation waveform [▶ 8:24](https://youtu.be/Xyb1Bn_L2U4?t=504)
- **#6 · own data:** one obscure error traced to 17 other affected users who were contacted [▶ 10:20](https://youtu.be/Xyb1Bn_L2U4?t=620)
- **#8 · own data:** profitable, over $100M ARR, 40-50x more efficient dollar-in, dollar-out than traditional companies [▶ 15:42](https://youtu.be/Xyb1Bn_L2U4?t=942)

## Takeaways
- Constraints like a hiring freeze force the new way of working, which means a small spin-out can change faster than a CEO-led transformation.
- Pushing more often is safer, not riskier, when each push is small and an agent watches it.
- Split risky changes into logging, small pushes and shadow comparisons before cutting over.
- Ask the agent for many variants at once instead of waiting on one change at a time.
- Search the logs for everyone else affected when a bug is reported, and tell them it's fixed.
- Dictate to your agent: it is the fastest way to get context out of your head.
- Rebuild the small subset of a SaaS tool you actually use when it no longer earns its place.
