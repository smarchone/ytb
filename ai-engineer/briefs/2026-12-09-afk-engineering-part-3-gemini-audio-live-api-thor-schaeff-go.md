---
type: brief
video: G1vNAkHrKIQ
url: https://youtu.be/G1vNAkHrKIQ
title: "AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind"
speaker: "Thor Schaeff, Google DeepMind"
published: 2026-12-09
minutes: 40
cite: "[[ytb/ai-engineer/transcripts/2026-12-09-afk-engineering-part-3-gemini-audio-live-api-thor-schaeff-go]]"
ideas: ["Let voice talk while agents work behind it"]
---
# A fast voice model can front a slow agent, narrating its progress, but cascaded pipelines still win on control
Thor Schaeff, Google DeepMind · 40 min · [▶ watch](https://youtu.be/G1vNAkHrKIQ)

**Context:** Remote agents take minutes to work, while people want to talk to them in real time. Schaeff works on Gemini API developer experience for audio: transcription, speech, music and the Live API.

**Questions**
- How do you give a text-only remote agent voice input and output?
- How can a real-time voice conversation drive a slow background agent?
- When should you still use a cascaded voice pipeline over a native audio model?

**Pitch:** Gemini audio models do more than transcribe: smart transcription returns what you meant rather than every false start, and text-to-speech can design a voice from a description. A managed agent has no native audio, but skills, a script and a credential let it transcribe and generate voice notes in its sandbox. The bigger pattern is a native audio Live model in front, kept conversational, that hands slow work to a reasoning model or a managed agent through tool calls and narrates what streams back. Schaeff still advises a cascaded speech-to-text, model, text-to-speech pipeline for enterprise use, because each stage can be measured, swapped and corrected.

## Claims
1. **Model-based transcription can return what the speaker meant instead of what they said.** Smart transcription drops self-corrections ("no, almond milk... actually hot") and keeps the final intent. [▶ 5:27](https://youtu.be/G1vNAkHrKIQ?t=327)
2. **A text-only managed agent gains voice through skills, a script and a credential.** Voice notes uploaded to its sandbox are transcribed and answered via the Gemini API. [▶ 14:35](https://youtu.be/G1vNAkHrKIQ?t=875)
3. **A native audio model can stay conversational while a reasoning model works in the background.** Gemini Live with extended thinking hands hard reasoning to a text model and keeps talking. [▶ 19:31](https://youtu.be/G1vNAkHrKIQ?t=1171)
4. **A live voice session can drive a remote agent through tool calls and narrate its progress.** The client connects to the Live API with an ephemeral token, kicks off sandbox work, and injects the agent's streamed updates into the conversation. [▶ 25:26](https://youtu.be/G1vNAkHrKIQ?t=1526)
5. **In voice, people prefer the more fluid model over the smarter one.** In blind human comparisons, preference drops for the extended-thinking variant. [▶ 17:40](https://youtu.be/G1vNAkHrKIQ?t=1060)
6. **Cascaded voice pipelines still beat native audio models for enterprise control.** Each stage can be benchmarked, swapped, guarded and rewritten in real time; the gap is tooling, not only latency. [▶ 37:10](https://youtu.be/G1vNAkHrKIQ?t=2230)

## Concepts
- **smart transcription**: transcription that reasons over speech to return the intended utterance (#1)
- **Live API**: a stateful WebSocket API for real-time audio, video and text in and out (#3, #4)
- **cascade**: speech-to-text, then a text model, then text-to-speech, each a separate component (#6)

## How it works
```
mic/camera ─▶ Live model (native audio, conversational) ─▶ tool call ─▶ managed agent in sandbox
                    ◀── streamed progress injected into conversation ◀──┘
```
Trade-off: fluid conversation, but a black box with weaker observability and guardrails. Failure mode: responses can't be rewritten mid-stream as they can in a cascade.

## Evidence
- **#1 · demo:** a self-correcting coffee order comes back as the single final order next to the verbatim transcript [▶ 4:38](https://youtu.be/G1vNAkHrKIQ?t=278)
- **#4 · demo:** a live jukebox DJ chats in real time and calls Lyria to generate a song asynchronously; the same tool slot could call a coding agent [▶ 28:56](https://youtu.be/G1vNAkHrKIQ?t=1736)
- **#5 · benchmark:** in a blind voice-agent arena, Gemini Live's extended-thinking variant ranks lower than the plain one [▶ 17:40](https://youtu.be/G1vNAkHrKIQ?t=1060)

## Takeaways
- Users judge voice agents on flow before intelligence, which means the reasoning belongs behind the voice, not in it.
- Choose a cascade when you must measure or rewrite each stage; choose native audio when conversation quality matters most.
- Give a background agent a narration channel so a voice front can say what it's doing.
