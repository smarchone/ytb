---
type: brief
video: 8ySD9XA19_Y
url: https://youtu.be/8ySD9XA19_Y
title: "Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel"
speaker: "Owen Kephart, Vercel"
published: 2026-12-08
minutes: 60
cite: "[[ytb/ai-engineer/transcripts/2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar]]"
ideas: ["An agent is just a loop", "Every new skill can break old behavior", "The harness, not the model, decides what runs", "An agent should never outrank whoever asks", "The sandbox never sees the keys"]
---
# A company agent's loop is trivial; the hard parts are per-user permissions, durable execution, credential isolation and regression evals
Owen Kephart, Vercel · 60 min · [▶ watch](https://youtu.be/8ySD9XA19_Y)

**Context:** A coding agent that works on one laptop has to become shared infrastructure once a whole company talks to it in Slack. Kephart works on eve, Vercel's open-source agent framework, which runs Vercel's own company agent.

**Questions**
- What actually gets hard when a local agent becomes a company agent?
- Whose permissions should a shared agent act with?
- Where should credentials live if the agent runs arbitrary code?
- How do you keep one person's new tool or skill from breaking everyone else's workflows?

**Pitch:** An agent is just a while loop over a model and tools, and a file layout (agent file, one file per tool, skills) makes that loop easy for people and agents to read. What gets hard is moving it from one laptop to a whole company: reaching people where they work, deciding whose permissions it uses, running thousands of idle sessions without idle compute, keeping secrets away from model-written code, and stopping one contributor's skill from degrading another's workflow. eve answers each in the framework: channels, acting with the asker's own OAuth, durable workflow steps on serverless compute that sleep while waiting on a human, a harness kept apart from the sandbox, framework-enforced approvals, and evals on every change. Vercel's company agent, used for data, code, policy questions and incident response, runs this way and gets an incident opened when it misbehaves.

## Claims
1. **The agent loop is the easy part of a harness.** A loop over model calls and tool runs is a solved problem; the work is reaching users, permissions, compute and testing once a company depends on it. [▶ 6:09](https://youtu.be/8ySD9XA19_Y?t=369)
2. **A shared company agent should act with the permissions of the person asking.** Service accounts are either terrifyingly broad or uselessly narrow; per-user OAuth, enforced by the framework rather than the model, gives each asker exactly their own access. [▶ 11:46](https://youtu.be/8ySD9XA19_Y?t=706)
3. **Company agents should run as durable workflow steps on serverless compute, not always-on machines.** Each step is logged durably, so a session can release all compute while it waits days for a human and resume on any machine. [▶ 15:28](https://youtu.be/8ySD9XA19_Y?t=928)
4. **The harness and its credentials should live outside the sandbox where model-written code runs.** Agents read credential files by persistence or accident; keeping the "brain" with the secrets and sending only commands to the "hands" removes that path. [▶ 19:00](https://youtu.be/8ySD9XA19_Y?t=1140)
   > "Separating the hands from the brain."
5. **Adding a tool or skill can break unrelated workflows, so harness changes need evals.** An over-eager skill description or 50 extra tools can degrade flows elsewhere; evals assert which skill loaded, which tool ran, and judge the session. [▶ 19:56](https://youtu.be/8ySD9XA19_Y?t=1196)
6. **Approval policies must be enforced by the framework, not left to the model.** The model sees and calls the tool, but nothing proceeds until a person approves the shown input. [▶ 38:34](https://youtu.be/8ySD9XA19_Y?t=2314)
7. **Running the whole agent inside a sandbox is less secure and more expensive.** Many turns need no sandbox at all, so a light serverless function beats waking a snapshotted image for every message. [▶ 44:24](https://youtu.be/8ySD9XA19_Y?t=2664)
8. **Code that needs credentials should call out through a proxy that injects them.** A perimeter proxy outside the sandbox adds the GitHub token, so the model can make the call but never see the secret. [▶ 58:35](https://youtu.be/8ySD9XA19_Y?t=3515)

## Concepts
- **channel**: eve's abstraction for how messages reach the agent and replies get rendered (Slack, Teams, web), with code the team owns (#1)
- **durable workflow**: a log of step starts and outputs in durable storage, so any step can die and resume elsewhere (#3)
- **brain / hands split**: the harness process (loop, credentials) apart from the sandbox (code execution) (#4, #7)
- **approval policy**: a framework-level gate that pauses a tool call until a person approves (#6)

## How it works
```
Slack message ─▶ webhook ─▶ workflow step (serverless, holds creds) ─▶ model ─▶ tool call ─▶ sandbox (no creds, proxy injects)
                                              └─ needs approval / user OAuth ─▶ spin down, log only ─▶ human clicks ─▶ resume from log
```
Trade-off: everything in the session must be stored durably, since the process can die anytime. Failure mode: not every service fits behind a credential-injecting proxy, so some calls still need custom work.

## Evidence
- **#2 · demo:** a teammate joining another person's thread gets their own Notion auth card instead of inheriting the first person's access [▶ 12:42](https://youtu.be/8ySD9XA19_Y?t=762)
- **#3 · own data:** Vercel's company agent treats each Slack thread as a session and is critical enough that slowness opens an incident [▶ 3:11](https://youtu.be/8ySD9XA19_Y?t=191)
- **#5 · own data:** Vercel tests its internal agent in three tiers: unit tests, evals per flow (tool called, approval requested), then a simulated Slack on every PR preview [▶ 42:35](https://youtu.be/8ySD9XA19_Y?t=2555)
- **#6 · demo:** a temperature tool given an approval policy shows its input in Slack and waits for a click before running [▶ 40:24](https://youtu.be/8ySD9XA19_Y?t=2424)

## Takeaways
- A local agent is a solved problem, which means a company agent's real cost is in auth, durability, isolation and testing.
- Use the asker's own credentials for a shared agent instead of one service account.
- Keep secrets in the harness process and send only commands into the sandbox.
- Write an eval for each workflow before adding tools or skills that might steal its traffic.
- Wrap raw errors before they reach a customer-facing channel.
