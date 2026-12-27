---
type: brief
video: ENfIOhcxbWg
url: https://youtu.be/ENfIOhcxbWg
title: "Build a Personal Agent with Exa Search — Jakub Hojsan, Exa"
speaker: "Jakub Hojsan, Exa"
published: 2026-12-17
minutes: 62
cite: "[[ytb/ai-engineer/transcripts/2026-12-17-build-a-personal-agent-with-exa-search-jakub-hojsan-exa]]"
ideas: ["An agent is just a loop", "Agents need search built for agents, not people", "Your attention is the bottleneck now"]
---
# A personal agent is mostly off-the-shelf parts; knowing when to speak up is the hard part
Jakub Hojsan, Exa · 62 min · [▶ watch](https://youtu.be/ENfIOhcxbWg)

**Context:** Personal agents you text, like Poke, keep appearing. Hojsan, Exa's first forward-deployed engineer, shows how one is built from hosted parts in an open starter repo, with Exa as the search.

**Questions**
- What is a personal agent made of?
- What does a personal agent need from web search?
- How should a personal agent decide when to message you?

**Pitch:** Most of a personal agent is the same few parts: a model, memory, web search and a browser, plus a way to message its owner. The workshop wires OpenRouter, Exa, Kernel and Mem0 into a local agent you text over iMessage through Linq. Search for personal use differs from coding search: weather, places and restaurants, returned as short excerpts chosen by the query. The hard part left is proactivity: watching email and calendar and texting only when something matters. In the room, the messaging step stalled on a waitlist, and Telegram was the fallback.

## Claims
1. **About 80% of a personal agent is a few easy-to-join parts.** Model, memory, search and browser; the remaining 20% is proactivity, knowing what matters and when. [▶ 7:56](https://youtu.be/ENfIOhcxbWg?t=476)
2. **Personal agents need different search than coding agents.** Weather, places and restaurants dominate, so Exa indexed over 200 million places. [▶ 9:14](https://youtu.be/ENfIOhcxbWg?t=554)
3. **Search for agents should return query-chosen excerpts, not whole pages.** Highlights are pulled from the page without summarizing, so more conversation fits before compaction; the agent should pack its query with detail, since the query picks the excerpt. [▶ 13:35](https://youtu.be/ENfIOhcxbWg?t=815) [▶ 14:33](https://youtu.be/ENfIOhcxbWg?t=873)
4. **Searching and researching are different calls.** People type questions into search and expect answers; an agent endpoint runs many searches for one objective and returns structured, cited output. [▶ 11:20](https://youtu.be/ENfIOhcxbWg?t=680)
5. **Memory can be a tool or loaded at the start of every turn.** Both are common; the starter passes it in each turn. [▶ 17:13](https://youtu.be/ENfIOhcxbWg?t=1033)
6. **Messaging is the hardest part to set up.** iMessage needs real Mac hardware behind it, so providers limit access; Telegram is an easy fallback. [▶ 48:50](https://youtu.be/ENfIOhcxbWg?t=2930)
7. **A proactive agent should judge each event against its memory of you and message rarely.** Watch email and calendar, ask "does this matter to this user?", and text once or twice a day unless urgent. [▶ 59:45](https://youtu.be/ENfIOhcxbWg?t=3585) [▶ 1:00:48](https://youtu.be/ENfIOhcxbWg?t=3648)

## Concepts
- **highlights**: excerpts lifted verbatim from a page, chosen by the query (#3)
- **personal agent**: an agent you text, with memory, search and a browser, that can also message you first (#1)
- **proactivity**: the agent deciding on its own that something is worth a message (#7)

## How it works
```
text (Linq/Telegram) ─▶ webhook ─▶ loop: model (OpenRouter) + memory (Mem0)
                                    ─▶ tools: Exa search · Kernel browser ─▶ reply, link cards, reactions, voice
```
Trade-off: hosted parts make it quick, but each is an account and a vendor. Failure mode: a vendor's onboarding (here a waitlist) blocks the whole agent.

## Evidence
- **#2 · own data:** a restaurant the agent picked in Shanghai turned out to be one a local had visited four times in three months [▶ 9:14](https://youtu.be/ENfIOhcxbWg?t=554)
- **#6 · demo:** several attendees were put on Linq's waitlist and fell back to a terminal or Telegram [▶ 45:23](https://youtu.be/ENfIOhcxbWg?t=2723)

## Takeaways
- The parts are commodities, which means the product is in deciding when to speak.
- Write search queries as full sentences with every detail, since the query chooses the excerpt.
- Cap unprompted messages, and break the cap only for something urgent.
