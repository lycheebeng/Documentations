---
title: "The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=ow1we5PzK-o
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: not runtime-verified (parent confirmed allowed model)
transcript: auto-generated, en
tags: [multi-agent, coding-agents, factory, missions, validation, software-engineering]
---

# The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory

## TL;DR
Luke Alvoeiro (Factory) argues that the primary bottleneck in software engineering is no longer model intelligence, but human attention—engineers can only supervise a few tasks at a time. To scale autonomous coding to hours or days without drift, Factory built **Missions**, a multi-agent system that combines delegation, creator-verifier separation, broadcast via shared state, and negotiation at milestone boundaries. Its core mechanisms are a pre-implementation **validation contract**, fresh-context workers committing serially via Git with structured handoffs, adversarial end-to-end validation, and prompt/skill-driven orchestration that improves as underlying models improve.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Software engineering is bottlenecked by human attention rather than model intelligence. *(speaker claim)* | Engineers with a 50-feature backlog can only drive a few per day because every task and commit requires human review. | [01:04](https://www.youtube.com/watch?v=ow1we5PzK-o&t=64s) |
| Tests written after implementation confirm decisions rather than catching bugs. *(speaker claim)* | Agents write tests shaped by the code they just wrote, achieving full coverage while the system still drifts. | [06:07](https://www.youtube.com/watch?v=ow1we5PzK-o&t=367s) |
| Most wall-clock time in Missions is spent on live end-to-end QA rather than token generation. *(speaker claim)* | The user-testing validator boots the app and interacts via computer use (forms, clicks, rendering), taking much longer than lint/test checks. | [07:17](https://www.youtube.com/watch?v=ow1we5PzK-o&t=437s) |
| Structured handoffs and milestone validation allow Missions to run for weeks without drifting. *(speaker claim)* | Longest production mission ran for 16 days (longer than a full sprint), with 30 days believed possible. | [09:06](https://www.youtube.com/watch?v=ow1we5PzK-o&t=546s) |
| Running 10 coding agents in parallel fails due to conflicts and coordination overhead. *(speaker claim)* | Parallel agents step on each other's changes, duplicate work, and make inconsistent architectural choices, burning tokens while erasing speed gains. | [09:23](https://www.youtube.com/watch?v=ow1we5PzK-o&t=563s) |
| Model-agnostic role assignment lets Missions work even with open-weight models. *(speaker claim)* | Validation contracts and milestone checkpoints compensate for non-frontier models; different providers can be used for validation to avoid shared training-data bias. | [12:17](https://www.youtube.com/watch?v=ow1we5PzK-o&t=737s) |
| Building a Slack clone with Missions required follow-up features during validation and yielded high test coverage. *(speaker claim; visual slide referenced)* | 60% of time and tokens went to implementation; validation never succeeded on the first try; final codebase was 50% test lines with 90% coverage. | [13:08](https://www.youtube.com/watch?v=ow1we5PzK-o&t=788s) |
| Missions increases team throughput from ~10 to ~30 concurrent work streams for 5 engineers. *(speaker claim)* | Teams shift focus from execution to architecture and product decisions while leaving behind cleaner codebases with tests and skills. | [15:56](https://www.youtube.com/watch?v=ow1we5PzK-o&t=956s) |

## Section Breakdown

### [00:15] Intro & The Human-Attention Bottleneck
- **What is said:** Alvoeiro introduces his background (started the project at Block that became the open-source coding agent Goose, now leads the core agent harness at Factory). He argues that current models are capable of handling large backlogs, but human attention limits how many tasks can be supervised and reviewed per day.
- **Why:** Frames the goal of multi-day autonomous agent execution—letting humans decide *what* to build while the system figures out *how*.
- **Trade-offs / alternatives:** Not discussed.

### [01:50] Five Frontier Multi-Agent Frameworks (Taxonomy)
- **What is said:** Proposes a five-part taxonomy of multi-agent communication:
  1. **Delegation:** Parent agent spawns a sub-agent for a scoped task and receives a response.
  2. **Creator-Verifier:** One agent builds and a separate fresh-context agent checks the work, avoiding sunk-cost bias.
  3. **Direct Communication:** Agents message each other without a central coordinator.
  4. **Negotiation:** Agents coordinate over shared resources (e.g., same API or codebase area), ideally finding net-positive-sum trades.
  5. **Broadcast:** One agent sends status updates, shared context, or constraints to many.
- **Why:** Cuts through fragmented multi-agent terminology to identify composable building blocks for long-running systems.
- **Trade-offs / alternatives:** Direct communication is explicitly rejected for Missions because state fragments across conversations without a central coordinator or single source of truth ([02:52](https://www.youtube.com/watch?v=ow1we5PzK-o&t=172s)).

### [04:03] Missions Three-Role Architecture
- **What is said:** Missions combines delegation, creator-verifier, broadcast, and negotiation into three roles:
  - **Orchestrator:** Scopes requirements with the user and produces a plan with features, milestones, and a **validation contract**.
  - **Workers:** Implement one feature at a time in a clean context, committing to Git so the next worker starts from a clean, working codebase.
  - **Validators:** Verify both code quality and end-to-end behavior.
- **Why:** Prevents context degradation ("accumulated baggage") across long-running tasks and separates planning, execution, and verification.
- **Trade-offs / alternatives:** Contrasted with single-session agents (which degrade over long contexts) and systems that only validate with lint/type-check/unit tests.

### [06:07] Validation Contracts & Adversarial Verification
- **What is said:** A validation contract is written during planning—before any code—containing up to hundreds of assertions mapped to features. At each milestone boundary, two fresh-context validators run:
  - **Scrutiny validator:** Runs tests, type-checks, lints, and spawns dedicated code-review agents per feature.
  - **User-testing validator:** Acts like a QA engineer, booting the live app and interacting with it (e.g., via computer use) to verify forms, rendering, and holistic flows.
- **Why:** Solves the problem of post-hoc tests merely confirming implementation choices rather than catching bugs, and removes creator bias since validators have never seen the code.
- **Trade-offs / alternatives:** User-testing validation is slow and accounts for most of a mission's wall-clock time; traditional lint/test-only validation is faster but allows behavioral drift.

### [08:09] Structured Handoffs & Self-Healing
- **What is said:** Workers cannot just declare completion; they must write a structured handoff recording what was done, what remains undone, commands run and their exit codes, discovered issues, and adherence to orchestrator procedures. Milestone boundaries catch errors and scope corrective follow-up features.
- **Why:** Prevents context loss across multi-day runs (up to 16 days in production) by forcing explicit state capture rather than relying on agent memory.
- **Trade-offs / alternatives:** Not discussed.

### [09:17] Serial Execution with Targeted Read-Only Parallelism
- **What is said:** Features execute serially—only one worker or validator runs at a time—while read-only operations (codebase search, API research, code review) are parallelized inside a feature or validator.
- **Why:** Naive 10-agent parallelism caused merge conflicts, duplicated work, and inconsistent architecture, wasting tokens and erasing speedups. Serializing writes drops error rates and compounds correctness over multi-day runs.
- **Trade-offs / alternatives:** Looks slower on paper than full parallel execution, which was tried and rejected due to coordination overhead.

### [10:29] Mission Control UI & "Droid Whispering" (Model-Agnostic Routing)
- **What is said:** Chat UIs fail for multi-day runs, so Factory built **Mission Control** to track progress, budget burn, active workers, and handoff summaries asynchronously. Separately, each role needs a different model profile: planning needs slow careful reasoning, implementation needs fast code fluency, and validation needs precise instruction following. Mixing providers (e.g., a different provider for validation) avoids shared training-data bias.
- **Why:** No single model or provider excels at all three roles; matching models to roles ("droid whispering") compounds reliability, while Mission Control lets humans step away and check in asynchronously.
- **Trade-offs / alternatives:** Single-provider lock-in constrains the system to that model family's weakest capability.

### [13:04] Production Results, Use Cases & The Bitter Lesson
- **What is said:** Shows a Slack-clone mission (60% time/tokens in implementation, validation never passed on the first attempt, 50% test lines, 90% coverage, heavy prompt caching to offset cost). Enterprise uses include overnight prototyping, internal tools, large refactors/migrations, ML research, and agent-friendly codebase modernization. To survive model upgrades ("the bitter lesson"), orchestration logic lives in ~700 lines of prompts and per-mission skills (`AGENTS.md`, skills) rather than a rigid hard-coded state machine, with only thin deterministic bookkeeping.
- **Why:** Ensures the architecture automatically improves when stronger models release, rather than becoming obsolete.
- **Trade-offs / alternatives:** Hard-coded state machines are rejected because they become brittle or obsolete with new model releases; prompt caching is used to mitigate high token costs of long runs.

### [15:51] Impact, Synthesis & Open Questions
- **What is said:** Summarizes how Missions combines the four strategies (delegation, creator-verifier, broadcast via shared state, negotiation at milestone boundaries) with structured handoffs and model routing, increasing a 5-person team's capacity from ~10 to ~30 work streams while leaving cleaner codebases. Open questions remain around further parallelizing mission workloads and orchestrating multiple missions together. Closes with a call to try `/missions` in Droid.
- **Why:** Reinforces that multi-agent strategies alone are insufficient without structured connective tissue.
- **Trade-offs / alternatives:** Not discussed.

## Concepts and Terminology
- **Validation contract:** A pre-implementation specification written during planning containing assertions mapped to features, defining "done" independently of the code.
- **Scrutiny validator:** A milestone-boundary validator that runs tests, type-checks, lints, and spawns per-feature code-review agents.
- **User-testing validator:** A milestone-boundary validator that boots the live application and tests end-to-end flows via computer-use-style interaction.
- **Structured handoff:** A mandatory end-of-feature report capturing completed/remaining work, commands and exit codes, discovered issues, and procedure compliance.
- **Mission Control:** Factory's asynchronous dashboard for monitoring multi-day mission progress, budget burn, active workers, and handoffs.
- **Droid whispering:** The skill of modeling how different LLMs behave, fail, and compose under pressure, and assigning the right model/provider to each role.

## Tools, Resources, References
- **Factory / Droid (`/missions`, Mission Control):** Factory's agent harness and multi-agent mission workflow.
- **Goose:** Open-source coding agent started by the speaker at Block and donated to the Agentic AI Foundation.
- **`AGENTS.md` and skills:** Agent instruction/skill primitives used to configure worker behavior.

## Action Items
- Define acceptance assertions (a validation contract) *before* letting coding agents write implementation code so tests do not merely mirror implementation choices.
- Separate implementation and verification into distinct agents with fresh contexts (and ideally different model providers) to eliminate creator bias.
- Serialize feature writes over Git while parallelizing only read-only tasks (search, research, code review) to avoid merge/architecture conflicts.
- Require structured handoff summaries (including executed commands and exit codes) between agent turns on long-running tasks.
- Keep orchestration logic in editable prompts/skills rather than rigid state machines so workflows benefit from future model upgrades.
- Try `/missions` in Factory's Droid to scope a plan with the orchestrator and run it asynchronously.

## Open Questions and Caveats
- **Unverified metrics and visuals:** The Slack-clone metrics (60% tokens/time, 50% test lines, 90% coverage) and enterprise examples are speaker claims referencing slides not visible in the transcript; sample size and cost totals are not stated.
- **Parallelism & meta-orchestration:** The speaker notes it is still an open question how to safely parallelize mission workloads further or orchestrate missions into higher-level workflows.
- **Likely auto-caption errors:**
  - `[02:42]` "cost bias" is likely "sunk-cost bias".
  - `[04:48]` "AI agentic AI Foundation" is likely "Agentic AI Foundation".
  - `[15:47]` "agents.md" refers to `AGENTS.md`.
  - `[17:58]` "Open Droid" likely means "open Droid" (launch the Droid CLI).

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. `[01:04]` "The bottleneck in software engineering nowadays is not intelligence. It's now limited by human attention."
  2. `[06:23]` "Tests written after implementation don't catch bugs. They confirm decisions."
  3. `[09:06]` "Our longest mission ran for 16 days which is much longer than a full sprint"
- Not covered: visuals, slides, speaker identity.
