---
title: "Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic"
channel: "AI Engineer"
url: https://www.youtube.com/watch?v=vlfCjWuv4es
duration: "unavailable"
published: "unavailable"
summarized_on: 2026-11-29
model: allowed model (not runtime-verified)
transcript: auto-generated, English (en)
tags: [claude-code, anthropic, best-practices, agentic-coding, sandboxing, ci-cd, orchestration]
---

# Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic

## TL;DR
Lydia Hallie (Claude Code team, Anthropic) explains how coding-agent workflows shift as models like Opus 5.5 and Fable 5.2 handle multi-hour, self-verifying tasks. Instead of humans staying in the loop to steer prompts and approve every command, responsibilities move into three layers: the **model** (intent understanding, steering, orchestration), the **harness** (auto mode, deny rules, deterministic hooks, CI), and the **environment** (OS sandboxes and isolated cloud sessions). The main takeaway is to reserve human attention for irreversible risks, environment configuration, and risk-tiered PR review while letting automated guardrails and orchestrator sessions handle execution.

## Key Claims and Evidence
| Claim | Evidence / example given | Time |
|-------|--------------------------|------|
| Anthropic scaled code changes over 10x as sessions became longer-running and more autonomous (*speaker claim* / *cited source*) | Speaker cites Anthropic's October blog post: ~2,500 changes/day in May to >30,000 changes/day in September | [01:45](https://www.youtube.com/watch?v=vlfCjWuv4es&t=105s) |
| Over-specifying `CLAUDE.md` (transcribed as "Cloud MD") with legacy emphatic rules hurts newer models (*speaker claim*) | Adding `important!` / `never do this` or stack/location hints causes more tool calls and worse results on Opus 5.5 | [03:20](https://www.youtube.com/watch?v=vlfCjWuv4es&t=200s) |
| Auto mode outperforms human reviewers at catching dangerous commands, but is not 100% (*cited source*) | August study: humans caught ~14% of clearly dangerous commands; auto mode blocked 89% (~1 in 10 still passed) | [05:46](https://www.youtube.com/watch?v=vlfCjWuv4es&t=346s) |
| Permissions alone cannot stop side effects from child scripts like `npm test` (*speaker claim*) | A compromised dependency or helper script can read `.env` or SSH keys even though `npm test` itself looks safe | [07:14](https://www.youtube.com/watch?v=vlfCjWuv4es&t=434s) |
| Claude Code hooks must exit with code `2`—not `1`—to block completion and force a fix (*speaker claim*) | Default exit code `1` still lets Claude Code mark the task as completed; exit code `2` sends Claude back to fix it | [13:04](https://www.youtube.com/watch?v=vlfCjWuv4es&t=784s) |
| Anthropic teams use fresh-context Claude PR reviews before human review (*speaker claim*) | Every PR is reviewed by a separate Claude session (not the author session) plus verification agents; docs/copy can auto-merge | [14:40](https://www.youtube.com/watch?v=vlfCjWuv4es&t=880s) |

## Section Breakdown

### [00:00] From In-the-Loop Steering to Managing Dozens of Sessions
- Earlier models (e.g., Opus 4.5) stopped early and required constant mid-session correction, emphatic `CLAUDE.md` reminders, and manual command approvals (or `--dangerously-skip-permissions`).
- Newer models (Opus 5.5, Fable 5.2) run for hours, verify their own output, and can even orchestrate other sessions, turning engineers into managers of dozens of concurrent sessions.
- **Why:** As humans step out of the loop, safety and quality must be delegated to the model, the harness, or the environment.
- **Trade-offs / alternatives:** Staying manually in the loop gives visibility but does not scale across dozens of multi-hour sessions.

### [02:46] Updating Defaults, `CLAUDE.md`, and Auto Mode Settings
- Start with current defaults: Opus 5.5 and **auto mode** (default permission mode since August), which runs a separate classifier on actions beyond reading/editing project files.
- Prune `CLAUDE.md` to only what Claude cannot infer from the codebase (e.g., an unreferenced legacy service); run `doctor prompt audit` to identify obsolete rules and skills.
- Configure auto mode in plain English in settings (trusted repos, buckets, domains, always-allow/never-do rules) when it blocks legitimate workflows like pushing to a deploy repo.
- **Why:** Reduces unnecessary tool calls, mid-session drift, and repetitive approval prompts.
- **Trade-offs / alternatives:** Relying on default auto mode without plain-English settings reintroduces human approval bottlenecks on external repos/domains.

### [05:34] Harness Guardrails: Deny Rules vs. Model Judgment
- Because auto mode's classifier still lets ~1 in 10 dangerous commands through, hard guarantees belong in the harness via **deny rules**, which are evaluated before the classifier ever sees the tool call.
- Decision heuristic: *"If Claude gets this wrong once, can I take it back?"* Code edits can be reverted (leave to the model); discarding uncommitted changes or reading secrets (`.env`, keys) into transcripts cannot (enforce with deny rules).
- **Why:** Separates reversible mistakes from irreversible leaks or data loss.
- **Trade-offs / alternatives:** Relying solely on prompting or auto mode is probabilistic (~89% block rate) rather than deterministic.

### [07:14] Environment Isolation: Local Sandboxes vs. Cloud Sessions
- Commands like `npm test` run third-party dependencies or temporary scripts that can exfiltrate `.env` or SSH keys—something even human approvers would click "allow" on.
- Enabling a **local sandbox** passes deny rules to the OS so child processes cannot read restricted files or contact unapproved hosts. However, Claude's own files, MCP servers, and hooks still run outside the sandbox on your machine.
- **Cloud sessions** run each task on a fresh, disposable machine with a clean repo clone (no local `.env`, SSH keys, or GitHub token), work even with your laptop closed, inject API keys as **network secrets** without exposing them to the model, and restrict outbound network access by default to package registries and GitHub.
- **Why:** Prevents secret exfiltration and removes local-machine blast radius during multi-hour unattended runs.
- **Trade-offs / alternatives:** Local sandboxes protect shell child processes but leave host files, MCP servers, and hooks exposed. Even in cloud sessions, pushed commits and connector messages persist, so committed deny rules and auto mode are still needed.

### [10:54] Verification Checkpoints and Deterministic Hooks
- Without reviewing every line of a multi-hour session, pass/fail verification points (tests, builds, screenshots) constrain ambiguous implementation choices (e.g., an auth migration that accidentally logs everyone out).
- Prompts can define "done" and request actual command output, but **hooks** provide deterministic enforcement: run a linter on every file edit, targeted tests on task completion, and the full test suite before finishing.
- Critical implementation detail: hook scripts must **exit with code `2`** on failure so Claude Code sends the agent back to fix it (exit code `1` still allows task completion).
- **Why:** Catches regressions mid-flight and shrinks human review to verifying pass/fail checkpoints.
- **Trade-offs / alternatives:** Prompt-only verification is non-deterministic; relying on end-of-session human review does not scale.

### [13:53] Scaling with CI, Fresh-Context PR Review, and Orchestration
- Use **CI** as a uniform gate across all sessions, with **CI auto-fix** so Claude resolves failing checks itself, and **merge-when-ready** for low-risk changes (docs, copy).
- Have a **fresh-context Claude** session (not the authoring session) plus separate verification agents review every PR for bugs, then tier human review by risk (0 humans for docs, 1 for ordinary product changes, 2 for risky changes).
- For multi-task work without manual context switching, **Claude Code Projects** (beta) uses a main **orchestrator** session (e.g., Fable) to split work, spawn/verify worker **threads** (e.g., Opus 5.5), and manage context automatically without manual `/compact` or `/clear`.
- **Why:** Eliminates human context-switching across 8+ concurrent sessions and matches model strengths (planning/judging vs. execution).
- **Trade-offs / alternatives:** Launching and reviewing every session manually gives direct control over start/finish, whereas orchestrators trade direct steering for throughput (currently in beta).

### [17:02] Getting Started
- Pick a task much larger than you would normally assign, verify your CI catches what matters, configure your cloud environment (network access, secrets, setup script), and watch where you still get pulled back into the loop—that is the next thing to automate.

## Concepts and Terminology
- **Auto mode:** Default permission mode (since August) that runs a separate classifier on non-read/edit actions to allow safe commands and block uncertain ones.
- **Deny rules:** Harness-level rules checked before the auto-mode classifier (and enforced on child processes when sandboxed) to deterministically block specific tool calls or file reads.
- **Network secrets:** API keys configured in a cloud session environment so tools can use them mid-session without exposing the secret values to the model.
- **Hooks:** Deterministic scripts triggered by Claude Code lifecycle events (file edit, task completion, session end); must exit with code `2` to block completion and trigger fixes.
- **Claude Code Projects (beta):** Multi-session orchestration feature where a main orchestrator session delegates tasks to worker threads and manages context automatically.

## Tools, Resources, References
- **Claude Code** (Opus 4.5, Opus 5.5, Fable 5.2, auto mode, `CLAUDE.md`, `doctor prompt audit`, hooks, local sandbox, cloud sessions, CI auto-fix, Claude Code Projects beta)
- **GitHub** (merge-when-ready, PR checks)
- **Anthropic October blog post** (referenced for 2,500 -> 30,000+ daily changes)
- **Anthropic August auto-mode study** (referenced for 14% human vs. 89% auto-mode catch rate)
- **Claude Code best practices documentation** (recommended at end of talk)

## Action Items
- Upgrade default model/workflow to current models and **auto mode**, and run `doctor prompt audit` to prune obsolete instructions from `CLAUDE.md` and skills.
- Add plain-English trusted repos/domains to auto-mode settings and commit **deny rules** for irreversible actions (e.g., reading `.env`, SSH keys, or force-pushing).
- Move long-running tasks to **cloud sessions** (or enable OS sandboxing locally) with explicit network allowlists and network secrets.
- Configure deterministic **hooks** (linter on edit, targeted tests on task complete, full suite on finish) using **exit code `2`** for failures.
- Enable **CI auto-fix**, fresh-context AI PR review, and risk-tiered human review (auto-merging low-risk docs/copy when green).

## Open Questions and Caveats
- **Auto-caption mishearings (flagged, not silently assumed):** Transcript rendered *Claude Code* as "Cloud Code" / "CloakCode", *CLAUDE.md* as "Cloud MD", *auto mode* as "automo", *.env* as "end file" / "or end file", *Opus 4.5 / 5.5* as "Opus 45 / 55", *Fable 5.2* as "Fable 52", and *--dangerously-skip-permissions* as "dangerously skip permission". The exact CLI syntax of `doctor prompt audit` (`[03:56]`) should be verified against Claude Code docs.
- **Unverified external metrics:** The October blog post (2,500 to 30,000+ daily changes) and August study (14% vs. 89% catch rate) are cited verbally without URLs or methodology details in the transcript.
- **Beta status:** Claude Code Projects orchestration is noted as still in beta.

## Verification
- 3 claims spot-checked against the transcript (quote <= 15 words each):
  1. Daily changes growth: *"Anthropic went from about 2,500 changes a day in May to more than 30,000"* (`[01:46]`–`[01:51]`)
  2. Auto-mode vs. human study: *"only about 14% of people caught a clearly dangerous command. Auto mode blocked 89%"* (`[05:50]`–`[05:58]`)
  3. Hook exit code requirement: *"make sure that your scripts exit with a two exit code"* (`[13:15]`–`[13:19]`)
- Not covered: visuals, slides, speaker identity.
