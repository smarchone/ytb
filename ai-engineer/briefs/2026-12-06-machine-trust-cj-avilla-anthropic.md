---
type: brief
video: _uyN-ie7L9g
url: https://youtu.be/_uyN-ie7L9g
title: "Machine Trust — CJ Avilla, Anthropic"
speaker: "CJ Avilla, Anthropic"
published: 2026-12-06
minutes: 26
cite: "[[ytb/ai-engineer/transcripts/2026-12-06-machine-trust-cj-avilla-anthropic]]"
ideas: ["Agents earn autonomy the way new hires do", "Make the worst case small"]
---
# Agent trust requires institutional boundaries that grow and shrink from evidence, not human approval clicks
CJ Avilla, Anthropic · 26 min · [▶ watch](https://youtu.be/_uyN-ie7L9g)

**Context:** Software used to be verifiable by inspection; autonomous agents now act faster and further than people can review. Avilla works on this at Anthropic.

**Questions**
- What replaces verification when agents outrun review?
- How do you set agent permissions without approval prompts?
- What happens when an agent goes off-script?

**Pitch:** For fifty years software was deterministic enough to verify by inspection, but autonomous agents now act faster and further than humans can review. Avilla frames machine trust as a four-layer system—model, boundaries, observation, and response—modeled on how societies manufacture institutional trust when personal supervision stops scaling. Instead of asking users to click "allow" on every tool call, teams bound agents between a minimum base policy and a human-signed ceiling, vault credentials outside the sandbox, and run online and offline policy checks that dynamically expand or shrink permissions. When an agent still goes off-script, global interrupts, key revocation, and tightened ceilings contain the blast radius.

## Claims
1. **Trust begins where verification ends.** Deterministic software let teams verify behavior directly, whereas autonomous agents operate beyond what humans can inspect, creating a vulnerability gap that must be compressed. [▶ 3:56](https://youtu.be/_uyN-ie7L9g?t=236)
   > "If you're able to verify completely, then you don't actually need to trust."
2. **Supervision does not scale, so agent systems need manufactured institutional trust.** Just as 19th-century commerce moved from personal familiarity to licensing, audits, and insurance, AI systems need structural safeguards across four layers: model, boundaries, observation, and response. [▶ 8:43](https://youtu.be/_uyN-ie7L9g?t=523)
3. **Model trust rests on jagged capability, alignment, and safeguards.** Mirroring organizational trust's ability, benevolence, and integrity, foundational trust starts with whether a model can do the job, stays inside instructions against prompt injection, and blocks misuse or harmful distillation. [▶ 11:29](https://youtu.be/_uyN-ie7L9g?t=689)
4. **Design agent boundaries for appropriate trust, not maximum trust.** Under-trusting starves agents of tools and context while over-trusting invites runaway actions; vault API keys for egress injection, isolate execution in self-hosted sandboxes, and route tools over private MCP tunnels. [▶ 14:21](https://youtu.be/_uyN-ie7L9g?t=861)
5. **Bound autonomy between a minimum base policy and a human-signed ceiling.** Per-agent policies can grow when repeated legitimate requests are promoted and shrink back toward the base when unused, but can never exceed the ceiling signed by a human. [▶ 16:16](https://youtu.be/_uyN-ie7L9g?t=976)
6. **Replace manual approval prompts with automated online and offline observation.** Asking users to click "allow" fails; instead combine automated approval modes, pre-inference webhooks or tool-call classifiers, OpenTelemetry traces, and offline session audits against declared policies to tune boundaries. [▶ 18:48](https://youtu.be/_uyN-ie7L9g?t=1128)
7. **Response layers must cap blast radius through global interrupts and policy narrowing.** Separating credentials and networks builds firewalls so teams can halt multi-agent flows without losing state, revoke keys, and deploy a narrower human-signed ceiling across all running agents. [▶ 23:16](https://youtu.be/_uyN-ie7L9g?t=1396)

## Concepts
- **appropriate trust**: calibrating an agent's permissions tightly enough to prevent harm without starving it of the access needed to be useful (#4)
- **base vs. ceiling policy**: the minimum YAML policy every agent starts with versus the hard maximum permissions a human has signed off on (#5)
- **grow-and-shrink loop**: promoting repeatedly needed permissions up to the ceiling and pruning unused ones back toward the base from observed evidence (#5, #6)
- **inference hooks**: pre-inference webhooks that inspect every request on customer infrastructure before it reaches the model layer (#6)

## How it works
```
human-signed ceiling ─▶ agent (base policy + vaulted keys + sandbox) ─▶ online checks + OTel traces
                        ▲                                                    │
                        └──── grow/shrink policy or narrow ceiling ◀── offline audit + interrupt/revoke
```
Trade-off: enforcing policy ceilings, sandboxes, and telemetry adds upfront infrastructure work. Failure mode: shared credentials on an open network or rubber-stamped human approval prompts let one prompt injection spread across the whole system.

## Evidence
- **#1 · study:** Mayer, Davis, and Schoorman's organizational trust model defines trust as willingness to be vulnerable irrespective of the ability to monitor and control [▶ 2:19](https://youtu.be/_uyN-ie7L9g?t=139)
- **#2 · study:** Lynne Zucker's 1986 study of 1840–1920 shows society shifted from personal and characteristic-based trust to institutional trust (degrees, insurance, audits) as distance and diversity grew [▶ 7:27](https://youtu.be/_uyN-ie7L9g?t=447)
- **#4 · study:** Lee and See's 2004 automation trust paper argues systems should be designed for appropriate trust rather than greater trust [▶ 14:21](https://youtu.be/_uyN-ie7L9g?t=861)
- **#5 · demo:** Reference implementation pairing NVIDIA OpenShell YAML policies with Claude Managed Agents to enforce base, per-session, and human-signed ceiling policies [▶ 16:16](https://youtu.be/_uyN-ie7L9g?t=976)
- **#6 · demo:** Claude Enterprise inference hooks, OpenTelemetry trace export, and offline session review scripts audit historical sessions against declared policies [▶ 19:44](https://youtu.be/_uyN-ie7L9g?t=1184)

## Takeaways
- Verification only covers deterministic systems, **which** means scaling autonomous agents requires engineering institutional guardrails rather than more human review.
- Permissions should be dynamic within hard limits, **which** means policies should automatically shrink when access goes unused and never exceed a human-signed ceiling.
- **Vault** API keys outside the agent sandbox and inject them at egress so prompt injection cannot exfiltrate secrets.
- **Replace** manual "allow" clicks with automated policy classifiers and offline session audits that feed back into tighter boundaries.
