---
type: brief
video: UCL4K36SHp0
url: https://youtu.be/UCL4K36SHp0
title: "How I cloned Adobe with AI — Brandon Thomas, ArtCraft"
speaker: "Brandon Thomas, ArtCraft"
published: 2026-11-16
minutes: 20
cite: "[[ytb/ai-engineer/transcripts/2026-11-16-how-i-cloned-adobe-with-ai-brandon-thomas-artcraft]]"
ideas: ["Point software factories at products you already have", "Scale the checks to what can't be undone"]
---
# AI agents made it feasible to rebuild closed creative apps as open source
Brandon Thomas, ArtCraft · 20 min · [▶ watch](https://youtu.be/UCL4K36SHp0)

**Context:** Creative software has moved to subscriptions that people don't own or control. Thomas, founder of the open-source company ArtCraft, used agents to recreate Adobe's apps, and the project went viral.

**Questions**
- How far can agents get in copying a large, mature app?
- Why would artists want open-source tools?
- Which agent-written code still needs human review?

**Pitch:** Thomas argues that the open web gave way to closed, rented platforms, and that AI can reverse it. Using long prompts and a plan for each tool, ArtCraft's agents built a working Photoshop lookalike in a day, then went on to other Adobe and office apps. Volunteers joined in by the thousands. Agents run freely on desktop apps, while people still review data changes and interface design between systems.

## Claims
1. **AI lets people take back software that became rented and closed.** Rebuilding expensive apps in the open is now within a small team's reach. [▶ 8:54](https://youtu.be/UCL4K36SHp0?t=534)
2. **Agents can quickly copy a product whose design is already well known.** The model has absorbed years of tutorials, so the target is clear; full parity still takes much longer. [▶ 8:54](https://youtu.be/UCL4K36SHp0?t=534) [▶ 9:54](https://youtu.be/UCL4K36SHp0?t=594)
3. **Open apps let artists build their own workflows.** Studios with no suitable product used coding agents to shape ArtCraft's tools to their exact job. [▶ 7:29](https://youtu.be/UCL4K36SHp0?t=449)
4. **Human review belongs on database changes and API design.** Desktop apps and games can be left mostly to agents. [▶ 17:30](https://youtu.be/UCL4K36SHp0?t=1050)
5. **Agents make Rust practical for teams who don't know it.** It gives fast native apps on every platform, at the cost of slow compile times. [▶ 16:26](https://youtu.be/UCL4K36SHp0?t=986)
6. **A flood of contributions breaks the build system first.** ArtCraft outgrew its CI and began running its own servers. [▶ 17:30](https://youtu.be/UCL4K36SHp0?t=1050)

## Concepts
- **parity**: how much of the original app's features the copy covers (#2)
- **CI**: the automatic builds and tests run on every change (#6)

## Evidence
- **#2 · own data:** a first Photoshop approximation took about 24 hours; it has now passed 60% parity by the team's own measure [▶ 9:54](https://youtu.be/UCL4K36SHp0?t=594)
- **#1 · own data:** about 4,000 contributors, 1.7 million downloads a day, and a quarter of users on Linux [▶ 13:37](https://youtu.be/UCL4K36SHp0?t=817) [▶ 14:24](https://youtu.be/UCL4K36SHp0?t=864)

## Takeaways
- A well-documented product is a ready-made specification, which means copying it is far easier than inventing one.
- Make every app controllable by agents from the start, not only by mouse.
- Decide in advance which kinds of change always need a person.
