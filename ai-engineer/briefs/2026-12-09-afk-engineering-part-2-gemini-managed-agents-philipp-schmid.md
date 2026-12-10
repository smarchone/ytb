---
type: brief
video: 8y9S9nh60zQ
url: https://youtu.be/8y9S9nh60zQ
title: "AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind"
speaker: "Philipp Schmid, Google DeepMind"
published: 2026-12-09
minutes: 40
cite: "[[ytb/ai-engineer/transcripts/2026-12-09-afk-engineering-part-2-gemini-managed-agents-philipp-schmid]]"
ideas: ["Secrets stay outside the sandbox"]
---
# Remote agents should hold only dummy tokens, with an egress proxy swapping in real credentials for allow-listed domains
Philipp Schmid, Google DeepMind · 40 min · [▶ watch](https://youtu.be/8y9S9nh60zQ)

**Context:** Credentials are easy on a laptop and the hardest part of running an agent remotely, where a prompt can ask it to print its environment. Schmid works on the Gemini API team and walks through building a GitHub PR reviewer on Gemini Managed Agents.

**Questions**
- What does a managed agent API give you beyond a model call?
- How should conversation state and machine state relate?
- How can a sandboxed agent call GitHub without ever holding the token?

**Pitch:** Gemini Managed Agents expose the Antigravity harness as one API call: a remote Linux sandbox, a server-side tool loop, automatic compaction, and configuration by files, so the same AGENTS.md and skills work locally and remotely. Conversation state and environment state are kept separate, so several agents can share one environment and environments can be templated. The key piece is the Credentials API: each secret is registered with a domain allow-list, the agent only sees a dummy value, and an egress proxy swaps in the real token on outbound calls to allowed hosts. A prompt injection asking to send the token elsewhere gets nothing, and tokens can be rotated without touching the agent.

## Claims
1. **A managed agent turns the harness into a single API call.** One request gets a remote sandbox, a server-side tool loop and compaction, configured by files such as skills and AGENTS.md. [▶ 5:03](https://youtu.be/8y9S9nh60zQ?t=303)
2. **Conversation state and environment state should be separate.** The environment is referenced by ID, so sub-agents and later calls can share files while each interaction keeps its own context. [▶ 6:30](https://youtu.be/8y9S9nh60zQ?t=390)
3. **The same skills and AGENTS.md should work locally and in remote agents.** Uploaded skills load by name and description; AGENTS.md rides on every request, so keep it lean. [▶ 22:17](https://youtu.be/8y9S9nh60zQ?t=1337)
4. **Tokens don't belong in the sandbox.** A plain-text environment variable leaks the moment a user asks the agent to print its environment. [▶ 28:22](https://youtu.be/8y9S9nh60zQ?t=1702)
5. **An egress proxy should swap dummy tokens for real ones only on allow-listed domains.** The agent sees a placeholder; the proxy injects the real value on calls to the credential's domains, including remote MCP servers. [▶ 29:47](https://youtu.be/8y9S9nh60zQ?t=1787)
   > "The token stays outside of the sandbox."
6. **Credentials should be write-only and rotatable without changing the agent.** Once created a value can't be read or updated, only deleted and replaced, and the agent keeps working on its reference. [▶ 30:47](https://youtu.be/8y9S9nh60zQ?t=1847)

## Concepts
- **managed agent**: a hosted harness plus sandbox called through the Gemini Interactions API (#1)
- **environment**: the sandbox's file system and machine state, addressable by ID and shareable (#2)
- **Credentials API**: registered secrets with network allow-lists, injected by an egress proxy (#5, #6)

## How it works
```
OAuth login ─▶ token ─▶ Credentials API (allow-list: github.com) ─▶ agent sees dummy GITHUB_TOKEN
agent call to GitHub MCP ─▶ egress proxy matches domain ─▶ injects real token ─▶ result back to agent
```
Trade-off: you still fetch OAuth tokens and register credentials yourself; no built-in connect button yet. Failure mode: a call to an unlisted domain gets only the dummy value.

## Evidence
- **#1 · demo:** a GitHub PR reviewer built from a system instruction, an uploaded PR-review skill and the GitHub MCP server, run in a 4-vCPU, 16 GB Ubuntu sandbox [▶ 21:17](https://youtu.be/8y9S9nh60zQ?t=1277)
- **#5 · demo:** signing in with GitHub stores the OAuth token via the Credentials API, and the agent calls the GitHub MCP server without the token entering the sandbox [▶ 33:54](https://youtu.be/8y9S9nh60zQ?t=2034)

## Takeaways
- A prompt can always ask an agent to print its environment, which means any secret inside the sandbox is already exposed.
- Register each credential with the narrowest domain allow-list it needs.
- Template environments with your skills and files, then create a fresh one per request.
