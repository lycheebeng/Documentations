---
title: "How Anthropic builds software in 2026 with Katelyn Lesse"
channel: "The Pragmatic Engineer"
url: https://www.youtube.com/watch?v=9oNvKMd7xJo
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-30
model: "allowed model (per caller; not runtime-verified)"
transcript: auto-generated, en
tags: [anthropic, rust, ai-agents, software-engineering, platform-engineering, hiring, code-review, claude-code]
---

# How Anthropic builds software in 2026 with Katelyn Lesse

## TL;DR
Katelyn Lesse, Head of Engineering for the Claude Platform at Anthropic, explains how AI agents have reshaped software development, hiring, and operations inside Anthropic. She walks through two major projects—rewriting Anthropic's core Python API monolith into Rust in 5–6 months and re-architecting Claude Managed Agents in Go from first principles—showing how verification-driven workflows reduce the need to read every line of generated code. As implementation time shrinks, engineers spend far more time on cross-team coordination, system design, tooling ("meta-work"), and deep domain challenges like security and infrastructure. Meanwhile, Anthropic has phased out traditional algorithmic coding interviews, introduced AI PR classifiers and on-call shadowing, and relies on internal Claude instances connected via MCP for onboarding and daily Slack-based work.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| A small team rewrote Anthropic's core API layer from Python to Rust in ~5–6 months (*speaker claim*) | Driven by CPU crunch after request spikes (including a Super Bowl commercial); validated via shadow traffic comparing pre-inference payloads and output token counts | [11:04](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=664s), [41:32](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=2492s) |
| Engineers did not deeply read ~80% of agent-opened PRs during the Rust rewrite (*speaker claim*) | Automated shadow-traffic verification replaced line-by-line review for most PRs; engineers dug into the remaining ~20% when debugging discrepancies | [28:18](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=1698s) |
| Re-architecting Claude Managed Agents from first principles cut CPU usage to ~1/3 (*speaker claim*) | Replaced "boot Claude Code inside a sandbox" with a durable server harness + ephemeral execution sandboxes + egress credential proxy | [49:25](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=2965s), [50:38](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=3038s) |
| Anthropic phased out traditional algorithmic coding interviews across product and platform teams (*speaker claim*) | Candidates who stopped hand-coding were failing DSA interviews while excelling elsewhere; replaced with experiments in agent-driven code/design review and building with agents | [00:24](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=24s), [1:24:46](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=5086s) |
| A Claude PR classifier gates whether changes need human code review (*speaker claim*) | Mechanical changes (e.g., SDK version bumps) can merge without human review; riskier changes still ping humans | [1:00:17](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=3617s), [1:05:14](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=3914s) |
| Claude shadows API on-call rotations to filter alert noise and pre-diagnose real pages (*speaker claim*) | Acts as a first gate to suppress false alarms and prepares root-cause analysis and suggested fixes before a woken engineer opens their laptop | [1:07:49](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=4069s) |
| Non-engineers (e.g., PMs) have shipped production features using Claude in Slack (*speaker claim*) | A technical PM built and shipped a prompt-caching diagnostics dashboard in the Developer Console, with engineers reviewing quality and remaining on call | [1:10:36](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=4236s) |
| Engineers still spend significant time on coordination and "meta-work" tooling (*speaker claim*) | Keeping parallel Python/Rust implementations in sync required cross-team linting/static analysis; engineers build Slack multi-agent workflows and ambient QA/CI-fix agents | [42:49](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=2569s), [1:20:42](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=4842s) |

## Section Breakdown

### [00:00] Intro, Background, and Claude Platform Architecture
- **What is said:** After a cold open previewing key themes, host Gergely Orosz introduces Katelyn Lesse (Head of Engineering for Platform at Anthropic) and reads sponsor spots (Turbopuffer and Entire/Trails). Lesse recounts switching from chemical engineering to CS in college, spending ~7 years at Betterment (moving early into management on the 401k team while staying hands-on), and joining Stripe Capital. At Anthropic, her platform org sits directly above the inference/accelerator layer (GPUs/TPUs) and powers both external APIs (Messages API) and internal apps (Claude Code, Claude Desktop, auth, networking, sandboxing). Unlike Stripe's short-lived APIs, LLM API connections can stay open up to an hour and pass stateless chat history back and forth.
- **Why:** Running internal apps on the same external Messages API ("dogfooding" at the platform layer) ensures reliability and feature parity.
- **Trade-offs / alternatives:** Early management vs. longer IC tenure (mitigated by staying hands-on in small teams).

### [10:00] Rewriting the Python API Monolith in Rust
- **What is said:** Anthropic's API began ~3 years ago as a single-region Python monolith built by a tiny team crossing over with research. Rapid request growth—spiked further by a Super Bowl commercial driving mobile app signups—created a severe CPU crunch where cloud CPU capacity became hard to scale horizontally. After smaller infra optimizations and multi-region routing hit network bandwidth limits, an engineer proposed rewriting the API layer in Rust.
- **Why:** Python was originally chosen for seamless collaboration with researchers, but its single-threaded performance became a bottleneck. Rust was chosen over Go (used for some earlier new services) and C++ because it offers C++-level efficiency with memory safety and strict compile-time checks. Even though the team lacked deep Rust experience, models had improved enough to handle borrow-checker friction and help engineers learn.
- **Trade-offs / alternatives:** Go (easier developer experience, slightly lower efficiency); C++ (maximum memory control, but unsafe and would hurt developer morale/retention).

### [20:00] Learning with Models and "Great Leap" Shadow Verification
- **What is said:** Engineers interacted with Rust roughly 75% via model generation and 25% learning/understanding high-level structure. Instead of incrementally slicing off pieces of the monolith (which proved slow), a newly joined senior engineer proposed a "Great Leap" full fork in Rust behind a thin Python front door. The Python front door routed live traffic to Python while shadowing it to Rust, falling back to Python on Rust errors. Because Anthropic cannot inspect user prompts or completions for privacy reasons, the team verified parity by comparing payloads right before inference and checking output token counts on the way back out. Engineers did not deeply read ~80% of agent-opened PRs, focusing on the ~20% with discrepancies. (Includes sponsor reads for Antithesis and Turbopuffer.)
- **Why:** Making the rewrite *verifiable* via shadow traffic eliminated the need to manually audit every line of non-deterministically generated Rust code.
- **Trade-offs / alternatives:** Incremental strangler-fig migration was abandoned as too slow; shadow debugging was harder without raw payload visibility.

### [30:00] Onboarding, Documentation, and Comparison to Pre-AI Rewrites
- **What is said:** Because the Python API grew rapidly without complete docs, the codebase itself serves as documentation for Claude. New hires onboard by asking an internal Claude (connected to codebases, observability, and postmortems via MCP servers) to generate interactive click-through architecture apps, prose guides, or audio/video-style walkthroughs. Lesse contrasts the 5–6 month Rust rewrite with Stripe's abandoned Ruby-to-Java V2 rewrite (which would have taken years) and Betterment's Java-to-Ruby migration (which required heavy upfront language training).
- **Why:** Connecting internal context via MCP keeps onboarding materials perpetually up to date and tailored to each engineer's learning style, while models remove the upfront language-training bottleneck.
- **Trade-offs / alternatives:** Traditional whiteboard sessions and slide decks quickly go stale; specific language syntax mastery matters far less now for business-focused engineers (though language/framework creators still need deep expertise).

### [40:00] Coordination Costs and Greenfield "Claude Managed Agents"
- **What is said:** Lesse argues that in business settings, code is a means to an end rather than art for its own sake. The Rust rewrite took 5–6 months with a small core team, but required heavy cross-team coordination: when another team shipped a beta-to-GA feature in Python unexpectedly, shadow diffs spiked, prompting static analysis/linting rules requiring dual Python+Rust updates until Python could be retired. She then details a greenfield project: **Claude Managed Agents** (built in Go before the Rust migration). Their initial beta booted Claude Code inside a sandbox per request, which caused four issues: reliability (sandbox death kills the agent), latency (booting sandbox + Claude Code), security (credentials inside the sandbox), and CPU cost. They threw it out and re-architected from first principles: a durable server runs the harness, spawning ephemeral sandboxes only for tool execution, with separate session storage.
- **Why:** When implementation is cheap and fast, teams can afford to discard a flawed V1 and rebuild from first principles rather than patching around architectural flaws.
- **Trade-offs / alternatives:** Patching the initial sandbox-based design vs. full greenfield rebuild (rebuild chosen to solve all four bottlenecks cleanly).

### [50:00] First-Principles Results, Team Structure, and Internal Tooling
- **What is said:** The redesigned Managed Agents architecture injects credentials just-in-time at egress via a sidecar proxy + vault (keeping secrets out of sandboxes), reduces latency to near-Messages-API speed, and uses ~1/3 of the original CPU—completed in ~5–6 months end-to-end. What has *not* changed is the need for human alignment across inference, safety, and product teams. Anthropic still uses "two-pizza" teams (5–10 engineers), though they skew more senior. Internally, engineers use Claude Code and Cowork for local human-in-the-loop ideation, and a unified Slack-based Claude ("Claude Tag") that adapts permissions by context (DM vs. channel) rather than maintaining dozens of separate bot personas.
- **Why:** Two-pizza teams remain the right unit of human ownership for on-call accountability and cross-team coordination; a single unified Claude identity in Slack avoids UX fragmentation.
- **Trade-offs / alternatives:** Smaller teams or multiple distinct Slack agent personas (not used).

### [1:00:00] Shifting Workflows, Automated Code Review, and On-Call Shadowing
- **What is said:** Engineers now operate at the project/outcome level rather than individual Linear tickets and PRs. Agents often spawn sub-tasks and converse in Slack threads, surfacing analytics or asking whether to ping another team. Mechanical PRs (like SDK version bumps) and flaky CI test fixes are increasingly human-out-of-the-loop. Instead of mandatory human code review for every PR, a Claude classifier evaluates each change to decide if human review is needed (and from which teams) or if it can auto-merge. In production, Claude has shadowed API on-call rotations for months: it acts as a first gate to filter alert noise and pre-diagnoses real incidents with proposed fixes before a human wakes up.
- **Why:** Removing humans from repetitive mechanical reviews, flaky test fixes, and noisy pages frees them for high-leverage design and complex debugging.
- **Trade-offs / alternatives:** Traditional mandatory human PR review (like at Stripe) creates bottlenecks when agents generate high PR volume; full autonomous incident remediation is a future goal, not yet fully trusted for all real pages.

### [1:10:00] PMs Shipping Code, "Software Factory," and Acceleration Teams
- **What is said:** Non-engineers can ship production code—for example, a technical PM built and shipped prompt-caching diagnostics in the Developer Console using Slack and Claude—though core API changes remain engineer-owned, and the system-owning two-pizza team still holds on-call accountability. Lesse agrees Anthropic operates like a "software factory" (even if they don't use the term internally), with agents writing, verifying, reviewing, deploying, and running ambient QA tests against human-written specs. Tooling comes from three layers: a central Developer Acceleration team (which built internal source control *Scion*), a Platform Acceleration team (building ambient QA and CI-fix agents), and individual engineers solving their own bottlenecks.
- **Why:** Separating central infra, org-specific acceleration, and bottom-up experimentation accelerates adoption of agentic workflows.
- **Trade-offs / alternatives:** Restricting production commits strictly to engineers (not enforced for adjacent surfaces like Developer Console).

### [1:20:00] Bottom-Up Tooling, Phasing Out Coding Interviews, and Leveling
- **What is said:** Counterintuitively, humans spend *more* hours on "meta-work" tooling now because agents make building custom workflows easy (e.g., an engineer's Slack multi-agent channel experiment evolved into an ambient vulnerability scanner). In hiring, Anthropic phased out traditional algorithmic coding interviews because strong engineers who no longer hand-code were failing them while crushing design and past-project rounds. They are testing agent-driven replacements (reviewing agent-written code/designs or building with a coding agent) while keeping technical design and past-experience interviews. Internally, Anthropic uses numeric Member of Technical Staff (MTS) levels, promotions, and performance reviews, but can no longer use "project duration" (e.g., a 2-year rewrite) as a proxy for complexity now that rewrites take 5–6 months.
- **Why:** Interview loops must measure how engineers actually work (orchestrating and reviewing agents), and leveling must fall back to measurable impact and qualitative coordination skill.
- **Trade-offs / alternatives:** Simply deleting coding interviews without a replacement was rejected; grading agent-driven interviews fairly and reproducibly remains an active experiment.

### [1:30:00] Transparent Feedback and the Engineering "Identity Crisis"
- **What is said:** Anthropic's peer and manager feedback is mostly transparent ("no surprises" at 6-month reviews). Addressing the software engineering "identity crisis," Lesse notes that engineers who derived identity solely from typing code ("click-clacking on a keyboard") struggle most, whereas problem-solvers who care about outcomes have more leverage than ever. She argues that ambitious multi-agent applications (e.g., orchestrating thousands of agents for FDA drug-submission workflows or full legal due diligence) still cannot succeed without deep human expertise in security, authentication, and infrastructure to build safe guardrails. Even at smaller scales, teams can raise their ambition to fix neglected everyday software.
- **Why:** Agents multiply capability, but underlying systems engineering (auth, security, infra) remains the prerequisite for safe autonomy.
- **Trade-offs / alternatives:** Assuming "agents will just figure everything out" without human-engineered guardrails leads to failures.

### [1:40:00] Future of Engineering, Standards (MCP/MHS), and Host Takeaways
- **What is said:** Using a civil engineering / skyscraper analogy, Lesse explains that software engineers will delegate maintenance to agents and focus on higher-order coordination and new frontiers—such as evolving **MCP** (created by engineers on her team) and **MHS (Model Hardware Standard)** for interacting with lab equipment and robotics. She recommends Andy Weir's *Project Hail Mary* for its relatable theme of a human and an alien learning to communicate. Host Gergely Orosz closes with three takeaways: (1) AI labs moving backends to Rust for CPU efficiency and agent-friendly compile-time verification, (2) Anthropic publicly confirming the end of algorithmic coding interviews (making hiring more subjective), and (3) onboarding via internal AI agents connected to company systems (noting the importance of not leaking IP to external vendors).
- **Why:** Connecting internal context to agents and extending standards into hardware/physical systems represent the next wave of engineering challenges.
- **Trade-offs / alternatives:** Not discussed.

### [1:50:00] Closing Remarks and Onboarding Reflection
- **What is said:** Orosz compares Anthropic's "ask Claude" onboarding to OpenAI's "ask Codex" approach (citing Tibo at OpenAI), emphasizing that both companies connect internal agents across their systems to give them far more context than typical external setups, while advising listeners to guard against IP leakage when adopting similar patterns.
- **Why:** Rich internal context is what makes AI-driven onboarding practical.
- **Trade-offs / alternatives:** External/disconnected agents lack the context needed to replace human tribal knowledge.

## Concepts and Terminology
- **Claude Platform:** Anthropic's engineering layer sitting between inference/accelerators (GPUs/TPUs) and applications, owning the external Messages API, auth, billing, tokenization, safeguards, and app infra.
- **"Great Leap" Rewrite:** Rewriting an entire service in a new language (Rust) as a full fork behind a thin routing/shadowing front door, rather than incrementally migrating module by module.
- **Claude Managed Agents:** A higher-order stateful API and runtime for long-running cloud agents, separating a durable harness server from ephemeral execution sandboxes and session storage.
- **Claude Tag:** Anthropic's internal Slack-based Claude integration that maintains a single unified Claude identity while adapting permissions by channel/DM context.
- **Mechanical Changes:** Predictable, repetitive code changes (e.g., SDK version bumps) that a Claude PR classifier can approve and merge without human review.
- **Software Factory:** An end-to-end automated software delivery pipeline using agents for coding, verification, code review, deployment, ambient QA, and on-call triage.
- **MHS (Model Hardware Standard):** An emerging standard (alongside MCP) for enabling AI agents to interact with physical-world hardware such as lab equipment and robotics.

## Tools, Resources, References
- **Languages & Infra:** Python, Rust, Go, GCP, GPUs/TPUs, Messages API, Developer Console.
- **Anthropic Tools & Standards:** Claude Code, Cowork ("Code Work" in captions), Claude Managed Agents, Claude Tag, MCP (Model Context Protocol), MHS (Model Hardware Standard), Scion (internal source control built by Developer Acceleration).
- **Sponsors & External References:** Turbopuffer, Entire / Trails, Antithesis ("Antisis" in captions), Felix Riesberg (Anthropic), Alice Ryhl (Rust team), Thariq ("Tarik"), Tibo (OpenAI), *Project Hail Mary* (book/movie), *How Building Software is Changing at Anthropic* (The Pragmatic Engineer deep dive).

## Action Items
- **Make agent work verifiable:** Pair agentic rewrites or migrations with automated verification (such as shadow traffic, compile-time type/memory checks, or deterministic tests) rather than relying on line-by-line human review.
- **Separate harness from execution sandboxes:** For cloud agents, run the orchestration harness on durable servers, spawn ephemeral sandboxes only for tool execution, and inject credentials at egress via a proxy/vault.
- **Use AI classifiers to triage low-risk work:** Introduce an automated classifier to fast-track mechanical PRs (like version bumps) and filter noisy on-call alerts before paging humans.
- **Connect internal context via MCP:** Link codebases, postmortems, and observability to internal AI assistants so new hires can generate up-to-date, personalized onboarding views.
- **Update hiring loops:** Shift away from pure hand-coded algorithmic puzzles toward evaluating system design, agent orchestration, and reviewing agent-generated code/architectures.

## Open Questions and Caveats
- **Auto-caption mishearings (flagged, not silently corrected in transcript):** "Entropik"/"Entropic" (Anthropic), "Cloud"/"Cloud Code"/"Cloud Tag" (Claude/Claude Code/Claude Tag), "Caitlyn" (Katelyn), "Turbo Buffer" (Turbopuffer), "Thomas Dumke" (Thomas Dohmke), "agent care" (agent era), "slot reviews" (slop reviews), "TPs" (TPUs), "Alice Real" (Alice Ryhl), "Antisis" (Antithesis), "Creamfield" (greenfield), "Code Work" (Cowork), "Tarik" (Thariq), "Tido" (Tibo), "data science and algorithm" (data structures and algorithms), and "Scion" (internal VCS name unverified outside transcript).
- **Unverified / evolving areas:** Anthropic has not finalized a single replacement for algorithmic coding interviews and is still testing multiple agent-driven formats; autonomous on-call remediation for real (non-noise) incidents is still aspirational rather than fully deployed.
- **Source limits:** Video duration and publication date are unavailable from the caption extractor; visual slides, exact metrics beyond speaker estimates (~80% unread PRs, ~1/3 CPU, 5–6 months), and external verification of internal tool names are not independently confirmed.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. ~80% of agent PRs not deeply read: `"80% of the pull requests that got opened by agents, they didn't deeply read"` ([28:18](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=1698s))
  2. Managed Agents CPU reduction: `"running on average around a third of the CPU for this system as the original"` ([50:40](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=3040s))
  3. Phasing out coding interviews: `"We've phased out coding interviews as well."` ([00:24](https://www.youtube.com/watch?v=9oNvKMd7xJo&t=24s))
- Not covered: visuals, slides, speaker identity.
