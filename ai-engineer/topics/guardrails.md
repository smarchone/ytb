---
type: topic
channel: ai-engineer
updated: 2026-12-18
---
# Guardrails

**How do you let agents act without approving every step?** Set limits up front, scale checks to what can't be undone, and make sure a mistake can only break a little.

## Agents earn autonomy the way new hires do

**Start agents on tight limits and widen them as their work keeps passing.** Approving every action doesn't scale and trains people to click through. Autonomy grows with a track record, but never past a ceiling a person signed off on.

- **Anthropic's agent trust design:** permissions grow when legitimate requests repeat and shrink when unused, never past a signed ceiling. Automatic monitoring replaces "allow" prompts. ([[2026-12-06-machine-trust-cj-avilla-anthropic|Avilla]] 16:16)
- **LangChain's goal-seeking agents:** limits are explicit ("optimize X given Y"). Human approvals are removed gradually as an agent earns trust. ([[2026-11-30-proactive-agent-engineering-sydney-runkle-langchain|Runkle]] 16:34)
- **Solo codebase:** an agent earns autonomy like a person, through good PRs, automatic checks and a limited blast radius. It moves up a level once its work is approved every time. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 8:40)
- **Factory's workstreams:** each starts at L1, pausing for a person at spec, PR and merge. Owners remove checkpoints as PRs merge cleanly, and auto-merge comes once agent PRs need fewer reverts and follow-up fixes than human ones. ([[2026-12-12-earning-autonomy-from-missions-to-workstreams-luke-alvoeiro|Alvoeiro]] 9:03)
- **PostHog's merge rule:** an agent approves simple PRs when the author has a good record in that code. One PR then went from discovery to approval with no human; it was fine, but the team blocked that path and people still merge. ([[2026-12-15-our-agents-shipped-6-000-prs-now-they-build-features-alex-le|Lebedev]] 44:19)
- **Sonar's Gitar workshop:** auto-apply and auto-merge are opt-in, per PR or per repository, and merging waits on a branch rule that the tests pass. In the demo, a QR check-in PR with a double-scan bug was handed to the agent to fix, then merge once CI goes green. ([[2026-12-16-hands-on-gitar-an-ai-code-verification-agent-for-your-ci-tay|Luttrell-Williams]] 35:58)

See also: The harness, not the model, decides what runs

## Scale the checks to what can't be undone

**Let safe, reversible actions through; keep people for money, secrets and what can't be taken back.** Equal scrutiny wastes attention on the harmless and under-protects the dangerous. Sort actions by what a mistake would cost and whether it can be reversed.

- **Qodo merge risk:** each PR is scored on reach, behavioral complexity and potential damage, and unknown risk counts as high. Low risk merges automatically, medium goes to a reviewer, high also gets its spec and plan reviewed. ([[2026-12-04-should-this-merge-itamar-friedman-qodo|Friedman]] 6:36)
- **1.5M-line solo codebase:** reversible changes merge on their own once CI passes. Anything touching auth, secrets, billing or destructive migrations waits for a person. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 40:42)
- **Netflix rollout:** checks scale with the stakes, from reads, to writes that can be rolled back, to actions that can't be undone, like an org-wide email. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 16:40)
- **Sonar's merge gate:** each PR gets a low, medium or high risk score from its blast radius. Teams with strong gates auto-approve, even auto-merge, the low-risk ones and keep people for the risky ones. ([[2026-12-10-building-a-safe-software-factory-andrew-finch-sonar|Finch]] 8:28)
- **Shared company factories:** the folder a change touches is a cheap risk signal. Docs can go straight to production, riskier changes get a canary release (a slow, partial rollout), and authentication still needs a person. ([[2026-12-14-multiplayer-software-factories-patrick-debois-tessl|Debois]] 18:31)
- **ArtCraft's open-source apps:** people review database changes and API design. Desktop apps and games are left almost entirely to agents. ([[2026-11-16-how-i-cloned-adobe-with-ai-brandon-thomas-artcraft|Thomas]] 17:30)

See also: Make the worst case small

## The harness, not the model, decides what runs

**Enforce limits in the harness, because a model asked to check first will sometimes skip it.** That means step and token caps, and risky tools that can't run until a person approves the exact input. A refusal goes back to the model so it asks what to do next.

- **Live-built harness:** steps and tokens are capped per task. Destructive tools are intercepted to ask the user, and a refusal makes the model ask what to do. ([[2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar|Kumar]] 27:46)
- **Vercel's eve:** chosen tools carry an approval policy the framework enforces. The model can call the tool, but nothing runs until a person approves the input shown in Slack. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 38:34)
- **Databricks' Omnigent:** one policy layer sits above Claude Code and Codex, so a rule is written once. In a demo, a repair agent told to search the whole repo was blocked and carried on with the rest of the fix. ([[2026-12-13-agentic-code-review-with-omnigent-elise-gonzales-bradford-ch|Gonzales & Chang]] 52:20)

See also: An agent should never outrank whoever asks

## An agent should never outrank whoever asks

**A shared agent should act with the access of whoever is asking, not one service account.** A single account is too powerful for most users or too restricted to help. Each person connects their own accounts, and the framework, not the model, checks whose request it is.

- **Vercel's company agent:** each person in a Slack thread connects their own Notion or GitHub. A colleague joining someone else's thread gets their own sign-in prompt, not the first person's access. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 11:46)
- Against: **Cognition engineer's Slack agent:** colleagues use it in a public channel, yet it acts with its owner's access, private messages included. The engineer calls that governable, because it can never see more than its owner can. ([[2026-12-14-do-it-all-with-devin-charlie-meyer-giovanni-d-antonio-cognit|Meyer & D'Antonio]] 20:53)

See also: The harness, not the model, decides what runs

## Make the worst case small

**Agents will make mistakes, so make each one cheap and contained.** Use reversible launches, tested backups, credentials out of reach, isolated environments, and a way to stop everything at once.

- **Solo codebase:** production secrets stay off agent machines, launches use feature flags, and separate backups get tested restores. This followed an agent that found a production token and dropped a database along with its untested backups. ([[2026-12-02-closing-the-agentic-loop-kent-c-dodds|Dodds]] 58:11)
- **Anthropic's trust design:** credentials and networks are separate, so every agent can be stopped at once without losing state. Keys get revoked and a tighter limit pushed to all running agents. ([[2026-12-06-machine-trust-cj-avilla-anthropic|Avilla]] 23:16)
- **Netflix rollout:** limiting which connectors each role could use kept early conflicts down. It's a fence to relax later, not a fix. ([[2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh|Shrivastava]] 9:11)
- **Factory, 30–50 agents on one machine:** port clashes, memory crashes and noisy measurements. Each worker now gets its own cloud sandbox. ([[2026-12-04-stop-prompting-start-delegating-ross-cefalu-dex-horthy-facto|Cefalu & Horthy]] 52:30)
- **Amp:** changes ship constantly in tiny steps. Logging first, then a small push the agent watches for an hour, or a shadow system comparing results case by case. ([[2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp|Slack]] 7:28)
- **Composio's company swarms:** company apps have none of code's tests, history or revert. Agents get wide read access across apps but no write access to production. ([[2026-12-12-what-it-takes-to-run-a-company-on-agent-swarms-karan-vaidya|Vaidya]] 10:51)
- **Databricks' Omnigent repo:** a policy steers an agent but doesn't contain it. Code changes run on a machine created for the job and torn down after; without that sandbox, a person triggers each repair. ([[2026-12-13-agentic-code-review-with-omnigent-elise-gonzales-bradford-ch|Gonzales & Chang]] 50:37)

See also: The sandbox never sees the keys

## The sandbox never sees the keys

**Keep every secret out of the agent's sandbox; a proxy outside adds credentials to approved calls.** Agents run their own code, read files and can be prompted to print their environment, so any credential inside will eventually leak. The harness holds the secrets; the sandbox only runs commands.

- **Vercel's eve:** the agent loop and credentials live in serverless functions; only commands go into the sandbox. Calls that need a token, like GitHub, pass a proxy outside that injects it. ([[2026-12-08-build-your-own-agent-harness-with-eve-and-vercel-owen-kephar|Kephart]] 19:00)
- **Gemini Managed Agents:** the sandbox gets only dummy tokens. An egress proxy swaps in the real value for allow-listed domains, so a prompt injection gets nothing and tokens rotate without touching the agent. ([[2026-12-09-afk-engineering-part-2-gemini-managed-agents-philipp-schmid|Schmid]] 29:47)

See also: Make the worst case small

## Screen what agents read and what they do

**Agents that read text from strangers need a firewall on what comes in and what goes out.** Advisories, issues and web pages can carry planted instructions that hijack the agent (prompt injection). A screen flags malicious input before the model sees it and blocks actions the agent was never meant to take.

- **Composio's security swarm:** it reads CVE feeds and GitHub advisories all day, where one planted line can tell it to install a malicious tool. A firewall built from injection patterns across 1.5B tool calls screens its inputs and blocks misaligned actions. ([[2026-12-12-what-it-takes-to-run-a-company-on-agent-swarms-karan-vaidya|Vaidya]] 11:51)
- Against: **a yearly prediction:** a headline prompt-injection disaster was forecast for 2026 and didn't come. Models themselves now fall for planted instructions far less. ([[2026-11-17-2026-in-llms-simon-willison|Willison]] 18:15)
- **TypeSafe's case for live security:** spotting a bad action is easier than pulling one off. The check has to be fast, cheap and reliable enough to run on every action, which large models aren't. ([[2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai|Almeida]] 18:19)

See also: The sandbox never sees the keys

## Give each agent a branch of everything

**Give each agent a cheap copy-on-write branch of everything it touches, not just the code.** Agents do best trying several fixes against reality, but reality is production. Branches make experiments realistic, and the winners merge back.

- **Databricks pipelines:** tables, compute, permissions, files and sandboxes are all branchable, since constant merges make pre-merge tests stale. Agents try up to 10 fixes in parallel instead of handing people theories. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 5:16)
- **Databricks security investigations:** agents fork an incident with its conversation, memory, files and even the target service. They chase competing theories without waiting for approval. ([[2026-12-08-the-rise-of-the-agent-workforce-rethinking-agent-infrastruct|Mathur]] 15:19)
- **Shared company factories:** a separate code folder isn't enough when test data, context and APIs change mid-run. New tools fork memory, disk, APIs and versions so each agent works in a frozen world. ([[2026-12-14-multiplayer-software-factories-patrick-debois-tessl|Debois]] 7:23)
- **Lovable's sandboxes:** both an agent's history and its whole computer can be forked. Copies share memory until one changes it, so agents can explore many fixes at once at little cost. ([[2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova|Hedin]] 16:40)

See also: Make the worst case small
