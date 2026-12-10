---
type: brief
video: JNcLmpm7Gds
url: https://youtu.be/JNcLmpm7Gds
title: "Judgement Is the Last Job — Ishaan Dey, Google DeepMind"
speaker: "Ishaan Dey, Google DeepMind"
published: 2026-12-05
minutes: 14
cite: "[[ytb/ai-engineer/transcripts/2026-12-05-judgement-is-the-last-job-ishaan-dey-google-deepmind]]"
ideas: ["Delete the scaffolding your model outgrew", "When building is free, judgment is the job"]
---
# When anything can be built instantly, judgment about what's better is the job left
Ishaan Dey, Google DeepMind · 14 min · [▶ watch](https://youtu.be/JNcLmpm7Gds)

**Context:** Building is now so cheap that the risk is accepting whatever an agent makes first. Dey draws lessons from shipping Antigravity at Google DeepMind.

**Questions**
- Which product decisions expire when models improve?
- Why let users build their own tools?
- What is left for human judgment?

**Pitch:** Building is now so cheap that the risk is accepting whatever an agent makes first. From
shipping Antigravity, Dey draws three lessons. Rebuild product decisions that encoded a weaker
model's limits, like queuing small instructions instead of handing over full intent. Give users
room to build their own tools, because their plugins feed back into the core: agent swarms started
as one. And protect human judgment, because an agent asked to make something "better" adds more,
when better often means simpler.

## Claims
1. **Cheap building makes knowing what to build matter more.** It's easier than ever to accept the first thing made. [▶ 1:42](https://youtu.be/JNcLmpm7Gds?t=102)
   > "If anything can be made by anyone, then it's more important than ever to know what the right thing to even make is."
2. **Decisions made for weaker models go obsolete.** Turn-by-turn instruction queues give way to handing the agent full intent. [▶ 5:19](https://youtu.be/JNcLmpm7Gds?t=319)
   > "Being ambitious does not always mean adding more."
3. **Build in the right time window.** Too far back is obsolete; too far ahead is impractical. [▶ 6:07](https://youtu.be/JNcLmpm7Gds?t=367)
4. **Extensibility is a platform for ambition.** User-built plugins feed back into the core product. [▶ 7:49](https://youtu.be/JNcLmpm7Gds?t=469)
5. **Judgment decides that better can mean simpler.** An agent told "make it better" adds more. [▶ 9:33](https://youtu.be/JNcLmpm7Gds?t=573)
   > "Protect your judgment and build things that people want."

## Concepts
- **Antigravity**: Google DeepMind's agent tool for developers and knowledge workers (#2, #4)
- **platform for ambition**: extensibility that lets users build their own tools on the product (#4)
- **agent manager**: Antigravity's interface for watching and steering agents (#5)

## Evidence
- **#4 · own data:** agent swarms in Antigravity began as a user plugin [▶ 8:36](https://youtu.be/JNcLmpm7Gds?t=516)
- **#5 · demo:** the agent manager improved by showing less, only the agent's latest semantic step [▶ 10:27](https://youtu.be/JNcLmpm7Gds?t=627)

## Takeaways
- Scaling with intelligence often means removing structure the old model needed, **which** is the harness lesson applied to product.
- **Revisit** every product decision that encoded a model limitation when a new model ships.
- **Make** time to judge what "better" means before accepting a fast first version.
