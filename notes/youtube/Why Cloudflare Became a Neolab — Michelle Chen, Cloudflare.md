---
title: "Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=cYcYfM9Mvwo
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: allowed model (not runtime-verified)
transcript: auto-generated, en
tags: [cloudflare, neolab, system-1-models, agents, workers-ai, clef, cleric]
---

# Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare

## TL;DR
Michelle Chen (Group PM at Cloudflare) explains how Cloudflare evolved from a distributed CDN into an "agent cloud" and ultimately a "neolab" that trains its own fast, single-pass "System 1" models (`Clef` and `Cleric`). Cloudflare's original 2023 `Workers AI` bet on small, edge-distributed models initially failed when frontier LLMs scaled up to trillions of parameters, forcing a pivot to hosting large models. However, the 2026 emergence of System 1 models—which perform a single forward pass for fast decisions and structured extraction—revived the importance of low network latency and fit Cloudflare's distributed infrastructure. Using a live CI-triage agent demo, Chen argues that pairing System 1 models with LLMs ("System 2") cuts latency, token usage, and cost without sacrificing output quality.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Cloudflare's distributed edge network was originally built for CDN speed, unlike centralized hyperscalers. | Speaker describes launching in 2010 with data centers worldwide close to users rather than in US East/West 1. (*speaker claim*) | [02:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=132s) |
| Cloudflare's 2023 Workers AI hypothesis (models would shrink, making network latency critical) was initially contradicted by industry trends. | Models scaled from ~7B parameters to 3T parameters following scaling laws, making network latency less significant. (*speaker claim*) | [04:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=296s) |
| Cloudflare pivoted to hosting large trillion-parameter models in March 2026 to complete its "agent cloud" developer platform. | Launched serverless hosting for Kimi, GLM, and DeepSeek alongside Workers, Durable Objects, KV, R2, and D1. (*speaker claim*) | [06:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=363s) |
| Closed-source System 1 models (`Jev` by TypeSafe) prompted Cloudflare to become a neolab and train its own decision model (`Clef`). | Cloudflare experimented 3 days after `Jev` launched (Sept 15 -> Sept 18, 2026) and trained `Clef` in 48 hours over a weekend. (*speaker claim*) | [09:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=582s) |
| Cloudflare launched four models in three weeks, including `Cleric` for single-pass structured extraction from unstructured inputs. | `Cleric` extracts, computes, estimates, and forecasts typed JSON from emails, tweets, Slack messages, or images. (*speaker claim*) | [11:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=706s) |
| Augmenting a CI-triage agent with `Clef Flash` and `Cleric` is nearly 2x faster and much cheaper than an LLM-only loop. | Offline benchmark: 9.2s vs 17.2s, 72% less expensive, LLM calls reduced from 5 to 1, and ~94% fewer tokens; live demo showed System 1 finishing before all-LLM (6 calls / 40,000 tokens vs 1 call / 1,800 tokens). (*demonstrated* / *speaker claim*) | [16:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=983s) |

## Section Breakdown

### [00:12] Introduction & Framing: Understanding Backwards, Living Forwards
- Michelle Chen introduces herself as Group PM for Workers AI, AI Search, and AI Gateway at Cloudflare, speaking at the AI Engineer Code Summit.
- Quotes Søren Kierkegaard ("life can only be understood backwards, but it must be lived forwards") to frame Cloudflare's 16-year path to becoming a neolab.
- **Why:** Sets up the narrative that Cloudflare's current AI model-training strategy emerged from earlier infrastructure decisions rather than a top-down lab mandate.
- **Trade-offs / alternatives:** not discussed.

### [01:38] From Distributed CDN to Full-Stack Developer Platform (2010–2025)
- Cloudflare started 16 years ago (2010) as a CDN sitting between users and origins to cache, protect, and secure traffic across globally distributed data centers.
- Added compute primitives: `Workers` (2017, millisecond-startup serverless functions), `Durable Objects` (stateful compute), and `Containers` (2025, for VM-like workloads).
- Added storage primitives: `KV`, `R2` object storage, and `D1` databases so developers can build full-stack stateful applications on Cloudflare.
- **Why:** To reuse globally distributed edge computers beyond caching and let developers build full-stack apps without renting idle VMs.
- **Trade-offs / alternatives:** Contrasted `Workers` against traditional VMs where you pay for the whole machine regardless of usage and wait seconds for startup; `Containers` were added later because some workloads still require VM-like environments.

### [04:10] Workers AI & The Initial Small-Model Hypothesis (2023)
- Following ChatGPT's rise in 2023, Cloudflare added GPUs across its distributed network and launched `Workers AI`.
- Initial hypothesis: models would get smaller, fit on small distributed hardware, and make network latency increasingly important.
- Reality: scaling laws pushed models from ~7B parameters to ~3T parameters, making them more generalizable and reducing the relative importance of network latency.
- **Why:** Tried to leverage Cloudflare's edge GPU footprint for low-latency inference.
- **Trade-offs / alternatives:** Small edge models traded off general capability; large frontier models required centralized/heavy hosting rather than fitting the original small-hardware edge thesis.

### [06:03] Pivoting to Large Models & The "Agent Cloud" Narrative (2026)
- In March 2026, Cloudflare pivoted to serving large trillion-parameter models (`Kimi`, `GLM`, `DeepSeek`) serverlessly.
- Combined with `Workers`, `Durable Objects` (agents waking to complete tasks and sleeping), and storage primitives, this formed Cloudflare's "agent cloud" story—though it still felt mismatched with `Workers AI`'s edge-latency roots.
- **Why:** Developers building agents on Cloudflare needed access to frontier-scale models even though hosting them didn't showcase Cloudflare's distributed edge advantage.
- **Trade-offs / alternatives:** Chen notes Cloudflare was late to serving large models (March 2026) after deliberating whether it fit their infrastructure story.

### [08:04] The "East Wind": System 1 Models & Becoming a Neolab (Sept 2026)
- Quotes a Chinese proverb ("everything is ready, all that's missing is the east wind") to describe the September 2026 arrival of `Jev` by `TypeSafe` and the "System 1" model paradigm.
- Unlike autoregressive LLMs (slow, costly, quadratic scaling, frustrating reasoning traces), System 1 models run a single forward pass to output fast decisions.
- Because `Jev` was closed-source and couldn't be hosted on Cloudflare's network, Cloudflare began experimenting 3 days after `Jev`'s Sept 15 launch, deliberated for a week, trained its own decision model (`Clef`) in 48 hours over a weekend, and launched it.
- **Why:** System 1 models revived Cloudflare's original edge-latency advantage and offloaded routine decisions from expensive LLMs, enabling 24/7 autonomous agents without human-in-the-loop delays or multi-minute LLM reasoning.
- **Trade-offs / alternatives:** Using closed-source `Jev` was impossible for Cloudflare to host; relying solely on LLMs or human-in-the-loop approvals was too slow and expensive.

### [11:46] Expanding the Paradigm: Cleric for Structured Extraction
- Three weeks after `Clef`, Cloudflare launched `Cleric` (part of 4 models shipped in 3 weeks), an "extraction model" built on the same single-pass System 1 paradigm.
- `Cleric` takes unstructured text (emails, tweets, Slack messages) or images and extracts, computes, estimates, and forecasts values into typed JSON objects.
- **Why:** Real-world inputs aren't clean JSON; using autoregressive LLMs for extraction is slow, expensive, and prone to hallucination. `Cleric` lets agents "read" unstructured data reliably before `Clef` decides and an LLM acts.
- **Trade-offs / alternatives:** Contrasted against sending unstructured data or raw logs directly to an autoregressive LLM.

### [14:08] Live Demo: CI Build Triage with System 1 + System 2
- Setup: an agent (running `Pi Durable` on a `Durable Object`) triaging a failing CI PR with 40 available tools.
- Standard LLM-only approach: ~5–6 back-and-forth calls to `GLM 5.3`, passing all 40 tool definitions and full 300–600 line logs each turn (~40,000 tokens).
- System 1 + System 2 approach:
  1. `Clef Flash` prunes the 40 tools down to the ~10 relevant ones.
  2. `Cleric` extracts the PR number from the input without LLM reasoning.
  3. Orchestrated code executes API calls to fetch logs.
  4. `Cleric` extracts the exact error, message, and affected code lines from the logs, shrinking context.
  5. A single LLM call takes final action.
- Results: live waterfall showed System 1 finishing well ahead of the all-LLM path with equivalent answer quality. Offline (non-conference Wi-Fi) metrics: 9.2s vs 17.2s (~2x faster), 72% cheaper, 5 LLM calls down to 1, and ~94% fewer tokens (live UI cited 6 calls / 40,000 tokens vs 1 call / 1,800 tokens).
- **Why:** Demonstrates how System 1 models augment rather than replace LLMs, freeing compute and enabling higher concurrency.
- **Trade-offs / alternatives:** Compared directly against an all-LLM tool-calling loop.

### [18:01] Other Use Cases & Closing ("Onwards")
- Other emerging `Clef` and `Cleric` use cases: request routing, fraud/spam/phishing detection (`Clef`), and extracting data from web pages or support tickets (`Cleric`, with a fuller launch following an early preview).
- Reflects on needing to be reactive in AI: pivoting to large LLMs when small models didn't pan out, then pivoting into a neolab when System 1 models arrived.
- Closes with a Leo Tolstoy quote: the only important time is "now", asking what attendees will build today.
- **Why:** Encourages developers to combine System 1 models with LLMs rather than defaulting to LLMs for every task.
- **Trade-offs / alternatives:** not discussed.

## Concepts and Terminology
- **Neolab:** A company (here, Cloudflare) that begins training and shipping its own foundational/specialized AI models rather than only hosting third-party models.
- **System 1 Model:** A small, fast AI model that runs a single forward pass over inputs to produce an output (e.g., a decision or structured extraction) without autoregressive token-by-token generation.
- **System 2 Model (Autoregressive LLM):** Traditional large language models that generate tokens sequentially (scaling quadratically with context/reasoning), suited for complex reasoning and final action rather than routine routing or extraction.
- **Agent Cloud:** Cloudflare's positioning of its developer platform (`Workers`, `Durable Objects`, `KV`, `R2`, `D1`, `Workers AI`) as an environment where agents run, store state, and call models.

## Tools, Resources, References
- **Cloudflare Developer Platform:** `Workers`, `Durable Objects`, `Containers`, `KV`, `R2`, `D1`, `Workers AI`, `AI Search`, `AI Gateway`
- **Cloudflare Models:** `Clef`, `Clef Flash`, `Cleric`
- **Third-Party Models & Orgs Mentioned:** `Jev` (by `TypeSafe`), `Kimi`, `GLM` (`GLM 5.3`), `DeepSeek`, `ChatGPT`, `Pi Durable` (captioned)
- **Quotes Cited:** Søren Kierkegaard ("life can only be understood backwards, but it must be lived forwards"), Chinese proverb ("everything is ready... all that's missing is the east wind"), Leo Tolstoy (on "now" being the most important time)

## Action Items
- Audit existing LLM agent loops for steps that only perform routing, tool-list pruning, or structured extraction from logs/messages.
- Offload tool selection/routing to a decision model (`Clef` / `Clef Flash`) and log/input parsing to an extraction model (`Cleric`) before invoking a frontier LLM.
- Use stateful serverless primitives (e.g., `Durable Objects`) to let agents sleep between tasks and orchestrate API calls outside the LLM context window.

## Open Questions and Caveats
- **Likely auto-caption / transcription quirks:**
  - `[03:45]` "R2 dot object storage" (likely "R2 object storage").
  - `[07:45]`–`[07:51]` The Chinese proverb itself was omitted from the English auto-captions (only its English translation was captured).
  - `[08:08]` "TypeSafe launched a model called Jev" (company/entity name as auto-captioned).
  - `[10:37]` "agents could ask act more autonomously" (caption/speech slip for "act more autonomously").
  - `[14:23]` "Pi Durable" (framework/library name as auto-captioned; exact spelling unverified).
  - `[19:10]` "East Wing wind" (auto-caption mishearing of "east wind").
- **Unverified / missing details:** Model parameter counts, training datasets, and evaluation benchmarks for `Clef` and `Cleric` are not provided. Live demo metrics differed slightly between the live run (6 calls / 40k tokens vs 1 call / 1.8k tokens) and the offline benchmark cited immediately after (5 calls down to 1, 9.2s vs 17.2s, 72% cost reduction, ~94% fewer tokens).

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. `[05:18]` "actually opposite happened, and models got larger and larger."
  2. `[10:24]` "we ended up training the model over 48 hours over the weekend"
  3. `[17:21]` "It was almost two times faster. It was 72% less expensive."
- Not covered: visuals, slides, speaker identity.
