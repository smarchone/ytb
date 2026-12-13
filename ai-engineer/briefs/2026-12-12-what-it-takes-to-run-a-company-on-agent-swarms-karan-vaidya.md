---
type: brief
video: UexsaUJzmjg
url: https://youtu.be/UexsaUJzmjg
title: "What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio"
speaker: "Karan Vaidya, Composio"
published: 2026-12-12
minutes: 22
cite: "[[ytb/ai-engineer/transcripts/2026-12-12-what-it-takes-to-run-a-company-on-agent-swarms-karan-vaidya]]"
ideas: ["Make the worst case small", "Screen what agents read and what they do", "Give each agent one area to own", "Agents should learn while they sleep", "Your attention is the bottleneck now"]
---
# Company agent swarms work when each agent watches one surface, access is scoped and a firewall screens what they read
Karan Vaidya, Composio · 22 min · [▶ watch](https://youtu.be/UexsaUJzmjg)

**Context:** Composio handles customer credentials and can't afford breaches or outages. Vaidya, its co-founder and CTO, runs security, site reliability, go-to-market and hiring on agent swarms.

**Questions**
- Why is running agents across a company harder than running coding agents?
- How is a security or SRE agent swarm structured?
- How do you keep swarms that read untrusted text from being hijacked?
- What do swarms cost as they grow?

**Pitch:** Coding agents became trustworthy because code has one repo, tests, git history, review and revert; company work is spread over 100+ apps with none of that. Composio's swarms all follow one loop: a cron or event trigger, a fan-out of one agent per surface (Datadog, CloudTrail, advisories), a judgment, and a report that tags the right person. Security swarms read advisories every three hours and logs every 30 minutes, paging on real threats and queueing the rest for morning; SRE swarms fire on every deploy and suggest rollbacks in Slack. Two things make it safe: narrowly scoped access to each app, and a firewall that screens both what agents read and what they do.

## Claims
1. **Company work lacks what made coding agents trustworthy.** Code has one repo, tests, git history, review and revert; company context is scattered across 100+ apps with little verification and no undo. [▶ 1:36](https://youtu.be/UexsaUJzmjg?t=96)
2. **Every agent swarm is the same loop: trigger, one agent per surface, judge, tag a human.** Triggers are crons or events; one agent per surface avoids split attention; findings go to the right owner. [▶ 3:43](https://youtu.be/UexsaUJzmjg?t=223)
3. **Attackers already use agents, so defense must too.** Exploits now land before patches, and attacks run in hours. [▶ 4:59](https://youtu.be/UexsaUJzmjg?t=299)
4. **Security swarms page only on real threats and queue the rest for morning.** A parent swarm reads advisories every three hours; child swarms scan logs every 30 minutes and match them to attack patterns. [▶ 7:08](https://youtu.be/UexsaUJzmjg?t=428)
5. **SRE swarms should fire on every production change.** Deploys and config changes cause most incidents, so a deploy triggers agents that watch error patterns and suggest a rollback in the Slack thread. [▶ 8:23](https://youtu.be/UexsaUJzmjg?t=503)
6. **Swarms need broad connectivity but narrow access.** More apps connected means more context, but no write access to production, since agents can be injected or simply wrong. [▶ 10:51](https://youtu.be/UexsaUJzmjg?t=651)
7. **Agents that read untrusted text need a firewall on both sides.** Advisories and GitHub issues can carry prompt injections; screen what goes into the agent and block misaligned actions coming out. [▶ 11:51](https://youtu.be/UexsaUJzmjg?t=711)
8. **Cross-surface attacks need pattern agents beside surface agents.** A pattern agent follows one known attack pattern across many surfaces to catch what single-surface agents miss. [▶ 15:53](https://youtu.be/UexsaUJzmjg?t=953)
9. **Human feedback on agent actions becomes memory and skills.** A person tagged before an action replies with corrections, which are logged and turned into skills like house writing style. [▶ 17:12](https://youtu.be/UexsaUJzmjg?t=1032)
10. **Self-extending swarms grow costly and need pruning.** A research agent added three to four agents a day; periodic passes remove near-duplicates. [▶ 20:55](https://youtu.be/UexsaUJzmjg?t=1255)

## Concepts
- **surface area**: one source an agent watches, like Datadog logs, CloudTrail or vendor advisories (#2)
- **pattern agent**: an agent tracking one attack pattern across surfaces rather than one surface (#8)
- **agent firewall**: a screen on agent inputs and actions, the agent-era counterpart of a web application firewall (#7)

## How it works
```
trigger (cron · deploy · event) ─▶ fan out: one agent per surface (+ pattern agents)
  ─▶ judge findings ─▶ urgent: page owner · maybe: morning queue        firewall screens inputs and actions
```
Trade-off: more connected apps give better context but more to scope. Failure mode: the protector itself gets prompt-injected through an advisory it reads.

## Evidence
- **#3 · study:** Mandiant/Google figures: time from patch to exploit went from 63 days to −7; 80–90% of attacks agent-run, in 4–6 hours [▶ 4:59](https://youtu.be/UexsaUJzmjg?t=299)
- **#5 · own data:** about 70% of incidents follow production changes (deploys, env vars, config) [▶ 8:23](https://youtu.be/UexsaUJzmjg?t=503)
- **#7 · own data:** 1.5B tool executions last month supply the injection patterns used to train small screening models [▶ 12:48](https://youtu.be/UexsaUJzmjg?t=768)

## Takeaways
- An agent swarm is a trigger plus a fan-out, which means most company operations can reuse one loop.
- Give each agent one surface, and add pattern agents for threats that span surfaces.
- Screen everything a swarm reads, since its job is reading text written by strangers.
- Prune swarms that add their own agents before duplicates pile up.
