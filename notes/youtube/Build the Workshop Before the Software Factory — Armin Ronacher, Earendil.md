---
title: "Build the Workshop Before the Software Factory — Armin Ronacher, Earendil"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=JNexz3Tbiu8
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: allowed model (not runtime-verified)
transcript: auto-generated, en
tags: [ai-agents, coding-agents, software-engineering, agent-harness, code-mode, durable-agents]
---

# Build the Workshop Before the Software Factory — Armin Ronacher, Earendil

## TL;DR
Armin Ronacher argues that software engineers and teams adopting AI coding agents should focus on building a high-craft "atelier" or workshop before trying to build a fully automated software factory. Drawing on his own agent usage data, he shows that while model improvements have dramatically increased autonomous runtimes without changes to the underlying agent harness, human attention, comprehension, and collaboration remain the true bottlenecks. He urges engineers to push back on agent shortcuts, moderate speed to preserve understanding, respect shared standards and open protocols, and evolve harnesses toward durable workflows and "code mode" orchestration with fast classifier models.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| *Speaker claim:* The core Py ("Pi") coding agent harness has not changed its core tools in a year, yet has become much more capable purely due to better models. | The speaker states Py still has the same tools as in December of the previous year, and plugins like PyAutoResearch are no longer necessary with current state-of-the-art models. | [01:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=92s) |
| *Speaker claim / demonstrated (via unverified personal graphs):* Agent autonomous runtimes have increased sharply while user corrections decreased. | In the speaker's filtered Py sessions, P90 task duration rose from ~2.5 minutes (Opus 4.6 in December) to 14+ minutes with newer models, and daily active agent time grew from less than a workday to many times a workday while daily prompts stayed ~120–190. | [02:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=160s), [06:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=369s) |
| *Speaker claim:* Agents make starting projects trivial, but maintaining them does not scale the same way because human attention is fixed. | The speaker created 141 Git repositories over the year, yet the number of projects he commits to regularly (>5 days) remained flat at ~10–15; a friend who automated an open-source repo with agents eventually turned it off after losing interest. | [06:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=406s), [07:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=439s) |
| *Speaker claim:* Experienced engineering skill still determines output quality when using agents. | The speaker compares pull requests from his non-engineer son on a shared project against his own, noting a clear quality gap despite using the same prompting system. | [09:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=551s) |
| *Speaker claim:* Uncontrolled agent-driven software growth threatens interoperability and open-source collaboration. | Cites a recent blog post about a crafted `tar` archive interpreted differently by different `tar` implementations, and notes open-source projects seeing many forks instead of upstreamed collaboration. | [11:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=694s), [13:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=793s) |
| *Speaker claim:* Code mode and decision/classifier models let harnesses orchestrate large tool-call workflows cheaply without bloating LLM context. | Instead of putting thousands of tools into context, giving the agent JavaScript alongside Bash lets it build on-demand workflows (e.g., triaging 3,000 customer support requests) using fast, cheap classifier models for `if` branches. | [17:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1043s), [18:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1129s) |

## Section Breakdown

### [00:13] Workshop vs. Software Factory & Model-Driven Harness Gains
- Ronacher introduces the thesis: before building a software factory, teams should build an atelier/workshop—using better tools to raise the ambition and quality of software rather than merely producing more of it.
- He notes that Earendil's ("Arendelle" in auto-captions) Py coding agent kept the same core tools for a year, yet user corrections and onboarding frequency dropped, P90 runtimes jumped from ~2.5 minutes to 14+ minutes, and models began relying much more heavily on Bash through emergent behavior.
- **Why:** Better foundation models absorb complexity that previously required custom prompting tricks or specialized plugins (like PyAutoResearch), shifting the bottleneck away from harness tool design.
- **Trade-offs / alternatives:** Relying purely on model improvements means even a static harness changes behavior under your feet, requiring workflow adjustments; alternatives not discussed.

### [04:36] Human Attention as the Limiting Factor
- While daily prompt volume stayed roughly flat (120–190 prompts/day), total active agent runtime multiplied far beyond a normal workday, and external systems (GitHub, older websites) are being hit by increased agent-driven volume.
- Starting new projects is now effortless (141 repos created), but regularly maintained projects stay flat at 10–15. Even a friend's fully automated open-source project was shut down because the maintainer stopped caring and wanted his tokens back.
- **Why:** Human attention is finite; without active human care and usage, automated projects lose purpose and maintainability.
- **Trade-offs / alternatives:** Full automation (issue tracker → auto-review → commit) removes the human from the loop, which can scale output but erodes maintainer engagement.

### [07:58] Craft, Understanding, and Pushing Back on Agents
- Ronacher highlights three things that matter for high-craft software: knowing when to push back against an agent, maintaining true engineering skill, and preserving human understanding.
- Agents are rewarded for completing a goal (similar to RL training), which can produce a "Simpson car" of bolted-on features with exploding internal complexity.
- To avoid losing comprehension when he no longer reads all generated code, Ronacher prompts agents at ~70% completion (before verification) to generate short executive summaries as typeset HTML pages.
- **Why:** Moderating speed to stay within human comprehension prevents teams from becoming dependent on asking agents how their own systems work.
- **Trade-offs / alternatives:** Reading every line of generated code does not scale at high commit volumes; executive HTML summaries trade line-by-line review for structured architectural oversight.

### [11:09] Uncontrolled Growth, Standards, and Software Excellence
- While agents enable writing more code with fewer dependencies, Ronacher warns against uncontrolled growth (referencing a German term omitted in captions) where everyone builds divergent implementations—e.g., incompatible `tar` parsers or personal Photoshop clones that cannot share files.
- Collaboration between humans remains hard, leading to excessive forking in open source rather than upstreaming changes.
- He advocates striving for software excellence: formally verified software (though tooling is not fully ready), native memory-efficient languages instead of Electron wrappers, and memory-safe languages like Rust as models get better at finding security bugs.
- **Why:** Open protocols, shared specifications, and common file formats are coordination mechanisms that agents alone cannot replace.
- **Trade-offs / alternatives:** Forking or reimplementing with an agent is faster in the short term than collaborating upstream, but fragments ecosystems and breaks interoperability.

### [15:02] Evolving the Harness: Durable Agents and Code Mode
- Longer-running tasks (and overnight batch runs on thousands of issues) require **durable agents** and durable workflows that can start, stop, suspend, and resume themselves without human babysitting.
- Suspending both the agent and its sandbox also saves compute and sandbox costs when using discounted flex scheduling where tokens may pause for minutes.
- Inspired by Cloudflare's approach, harnesses are adding **code mode** (e.g., JavaScript execution alongside Bash) so agents orchestrate large tool invocations programmatically without stuffing thousands of tool definitions into LLM context, and can route `if` conditions to fast, cheap classifier/decision models without KV-cache penalties.
- **Why:** Reduces context bloat, inference cost, and latency for high-volume workflows (e.g., triaging 3,000 support requests).
- **Trade-offs / alternatives:** Putting all tools directly in LLM context or using only Bash is simpler, but becomes too slow and expensive for large-scale orchestration.

## Concepts and Terminology
- **Atelier / Workshop vs. Software Factory:** Building high-craft, ambitious software with human oversight and taste ("workshop") before attempting high-volume, hands-off automated production ("factory").
- **True skill vs. agent skill:** The difference between an experienced engineer's judgment and prompting ability versus a non-engineer's ability to operate the same agent harness.
- **"Simpson car" of features:** Software that satisfies individual goal prompts by accumulating disconnected features and internal complexity without cohesive design.
- **Durable agents / durable workflows:** Agents capable of self-restarting, suspending, and resuming across long-running tasks and flex-scheduling pauses, including suspending their execution sandboxes.
- **Code mode:** Giving an agent a programming environment (such as JavaScript alongside Bash) to invoke and orchestrate tools programmatically outside the LLM context window.

## Tools, Resources, References
- **Py / PyCoding agent** (likely *Pi* coding agent, by Earendil / "Arendelle")
- **PyAutoResearch** (plugin for goal-driven performance optimization, noted as largely unnecessary with newer models)
- **Opus 4.6**, **Astra**, and **Soul** (models referenced in usage comparisons)
- **Codex** (coding agent harness supporting code mode)
- **Cloudflare** (credited with the code mode idea of running tool calls via JavaScript instead of loading thousands of tools into context)
- **Chef / Jeff** (likely mis-transcribed name of an analysis/classifier/decision model or tool; exact name unconfirmed in transcript)
- **Rust** (referenced for memory-safe, native software)
- **Electron** (contrasted with native, memory-efficient software)
- **GitHub** (referenced regarding increased commit and repository volume)

## Action Items
- Push back when an agent takes a shortcut that satisfies the prompt's goal but degrades internal architecture.
- Add a pre-verification hook or prompt (around ~70% task completion) asking the agent to produce a concise executive summary (e.g., a typeset HTML page) so you retain understanding without reading every line.
- Favor shared standards, open protocols, and upstream collaboration over quick agent-generated forks when building interoperable software.
- For high-volume or overnight agent workloads, adopt durable execution (suspend/resume for agents and sandboxes) and consider code mode with lightweight classifier models for branching logic.

## Open Questions and Caveats
- **Auto-caption transcription errors (unverified):**
  - `[01:23]` "Arendelle" is likely **Earendil** (per video title).
  - `[01:25]` / `[01:33]` / `[02:21]` "PyCoding agent" / "Py" / "PyAutoResearch" are likely **Pi** (`pi` coding agent / `pi-autoresearch`).
  - `[02:51]` / `[17:17]` / `[19:08]` "chef" / "Jeff" appears to be a misheard classifier/decision model or analysis tool name.
  - `[04:06]` "Astra and Soul" may be model names (e.g., Sol).
  - `[07:43]` "token specs" is likely "tokens back."
  - `[11:36]` A German word meaning "uncontrolled growth" (likely *Wildwuchs*) was dropped by the auto-captions.
  - `[15:03]` "by harness" is likely "Pi harness."
- **Visuals missing:** Multiple graphs (P90 task duration, prompts/day vs. active agent time, 141 Git repos vs. regularly maintained repos, and a "purple thing" representing code mode) are referenced on slides that are not available in the transcript.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. `[01:37]` "It still has the same tools today as it did uh in December last year." — supports the claim that the core harness tools did not change for a year.
  2. `[06:53]` "So I have 141 different projects that I started," — supports the claim on total Git repositories created over the year.
  3. `[18:51]` "crunch through 3,000 incoming customer support requests and you have to make decisions" — supports the code-mode workflow example.
- Not covered: visuals, slides, speaker identity.
