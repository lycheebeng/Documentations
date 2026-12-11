# open-gsd/gsd-core

[https://github.com/open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) · list: [Saving tokens & agent workflows](README.md) · captured 2026-12-03

## What it is for

GSD ("Git. Ship. Done.") is a context-engineering and spec-driven system. Each phase runs Discuss, Plan, Execute, Verify and Ship. Heavy research, planning and execution run in fresh-context subagents (36 agents), so the main session stays slim and avoids "context rot".

**Use it when:** A multi-phase project where long sessions degrade quality; you want milestones, phases and parallel executors.

## How it works

```mermaid
flowchart LR
  NP["/gsd new-project"] --> DI["Discuss phase"]
  DI --> PL["Plan<br/>researcher + planner + plan-checker"]
  PL --> EX["Execute<br/>parallel executors, fresh 200k ctx"]
  EX --> VE["Verify<br/>verifier + debugger"]
  VE --> SH["Ship<br/>PR + archive"]
  SH --> DI
```

## Skills (72)

| Skill | What it does / when to use |
|---|---|
| [`gsd-add-tests`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-add-tests/SKILL.md) | Generate tests for a completed phase based on UAT criteria and implementation |
| [`gsd-ai-integration-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ai-integration-phase/SKILL.md) | Generate an AI-SPEC.md design contract for phases that involve building AI systems. |
| [`gsd-audit-fix`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-audit-fix/SKILL.md) | Autonomous audit-to-fix pipeline — find issues, classify, fix, test, commit |
| [`gsd-audit-milestone`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-audit-milestone/SKILL.md) | Audit milestone completion against original intent before archiving |
| [`gsd-audit-uat`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-audit-uat/SKILL.md) | Cross-phase audit of all outstanding UAT and verification items |
| [`gsd-autonomous`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-autonomous/SKILL.md) | Run all remaining phases autonomously — discuss→plan→execute per phase |
| [`gsd-capture`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-capture/SKILL.md) | Capture ideas, tasks, notes, and seeds to their destination |
| [`gsd-cleanup`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-cleanup/SKILL.md) | Archive accumulated phase directories from completed milestones |
| [`gsd-code-review`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-code-review/SKILL.md) | Review source files changed during a phase for bugs, security issues, and code quality problems |
| [`gsd-complete-milestone`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-complete-milestone/SKILL.md) | Archive completed milestone and prepare for next version |
| [`gsd-config`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-config/SKILL.md) | Configure GSD settings — workflow toggles, advanced knobs, integrations, and model profile |
| [`gsd-debug`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-debug/SKILL.md) | Systematic debugging with persistent state across context resets |
| [`gsd-discuss-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-discuss-phase/SKILL.md) | Gather phase context through adaptive questioning before planning. |
| [`gsd-docs-update`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-docs-update/SKILL.md) | Generate or update project documentation verified against the codebase |
| [`gsd-eval-review`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-eval-review/SKILL.md) | Audit an executed AI phase's evaluation coverage and produce an EVAL-REVIEW.md remediation plan. |
| [`gsd-execute-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-execute-phase/SKILL.md) | SDD phase execution — execute all plans in a phase with dependency-aware wave parallelization |
| [`gsd-explore`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-explore/SKILL.md) | Socratic ideation and idea routing — think through ideas before committing to plans |
| [`gsd-extract-learnings`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-extract-learnings/SKILL.md) | Extract decisions, lessons, patterns, and surprises from completed phase artifacts |
| [`gsd-fast`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-fast/SKILL.md) | Execute a trivial task inline — no subagents, no planning overhead |
| [`gsd-forensics`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-forensics/SKILL.md) | Post-mortem investigation for failed GSD workflows — diagnoses what went wrong. |
| [`gsd-graphify`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-graphify/SKILL.md) | Build, query, and inspect the project knowledge graph in .planning/graphs/ |
| [`gsd-health`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-health/SKILL.md) | Diagnose planning directory health and optionally repair issues |
| [`gsd-help`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-help/SKILL.md) | Show available GSD commands and usage guide |
| [`gsd-import`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-import/SKILL.md) | Ingest external plans with conflict detection against project decisions before writing anything. |
| [`gsd-inbox`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-inbox/SKILL.md) | Triage and review open GitHub issues and PRs against project templates and contribution guidelines. |
| [`gsd-ingest-docs`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ingest-docs/SKILL.md) | Bootstrap or merge a .planning/ setup from existing ADRs, PRDs, SPECs, and docs in a repo. |
| [`gsd-manager`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-manager/SKILL.md) | Interactive command center for managing multiple phases from one terminal |
| [`gsd-map-codebase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-map-codebase/SKILL.md) | Analyze codebase with parallel mapper agents to produce .planning/codebase/ documents |
| [`gsd-mempalace-capture`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-mempalace-capture/SKILL.md) | File a phase artifact into MemPalace; mirror decision facts into its temporal KG |
| [`gsd-mempalace-recall`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-mempalace-recall/SKILL.md) | Recall decisions, patterns, and surprises from MemPalace before planning |
| [`gsd-milestone-summary`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-milestone-summary/SKILL.md) | Generate a comprehensive project summary from milestone artifacts for team onboarding and review |
| [`gsd-mvp-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-mvp-phase/SKILL.md) | Plan a phase as a vertical MVP slice — user story, SPIDR splitting, then plan-phase |
| [`gsd-new-milestone`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-new-milestone/SKILL.md) | Start a new milestone cycle — update PROJECT.md and route to requirements |
| [`gsd-new-project`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-new-project/SKILL.md) | Initialize a new project with deep context gathering and PROJECT.md |
| [`gsd-next`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-next/SKILL.md) | Smart entry — detect project state and route to the right next GSD action. |
| [`gsd-ns-context`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ns-context/SKILL.md) | codebase intel \| map graphify docs learnings mempalace |
| [`gsd-ns-ideate`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ns-ideate/SKILL.md) | exploration capture \| explore sketch spike spec capture |
| [`gsd-ns-manage`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ns-manage/SKILL.md) | config workspace \| workstreams thread update ship inbox |
| [`gsd-ns-project`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ns-project/SKILL.md) | project lifecycle \| milestones audits summary |
| [`gsd-ns-review`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ns-review/SKILL.md) | quality gates \| code review debug audit security eval ui |
| [`gsd-ns-workflow`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ns-workflow/SKILL.md) | workflow \| discuss plan execute verify phase progress |
| [`gsd-onboard`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-onboard/SKILL.md) | Guide existing codebase onboarding through mapping, doc ingest, and planning setup |
| [`gsd-pause-work`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-pause-work/SKILL.md) | Create context handoff when pausing work mid-phase |
| [`gsd-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-phase/SKILL.md) | Multi-phase management — add, insert, remove, or edit phases in ROADMAP.md (roadmap phase CRUD) |
| [`gsd-plan-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-plan-phase/SKILL.md) | Create detailed phase plan (PLAN.md) with verification loop |
| [`gsd-plan-review-convergence`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-plan-review-convergence/SKILL.md) | Cross-AI plan convergence - replan until review concerns are resolved. |
| [`gsd-pr-branch`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-pr-branch/SKILL.md) | Create a clean PR branch by filtering out .planning/ commits — ready for code review |
| [`gsd-profile-user`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-profile-user/SKILL.md) | Generate developer behavioral profile and create Claude-discoverable artifacts |
| [`gsd-progress`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-progress/SKILL.md) | Check progress, advance workflow, or dispatch freeform intent — the unified GSD situational command |
| [`gsd-quick-batch`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-quick-batch/SKILL.md) | Batch several `/gsd-quick`-shaped tasks together — planned, dispatched, and merged as one run |
| [`gsd-quick`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-quick/SKILL.md) | Execute a quick task with GSD guarantees (atomic commits, state tracking) but skip optional agents |
| [`gsd-resume-work`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-resume-work/SKILL.md) | Resume work from previous session with full context restoration |
| [`gsd-review-backlog`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-review-backlog/SKILL.md) | Review and promote backlog items to active milestone |
| [`gsd-review`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-review/SKILL.md) | Request cross-AI peer review of phase plans from external AI CLIs |
| [`gsd-secure-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-secure-phase/SKILL.md) | Retroactively verify threat mitigations for a completed phase |
| [`gsd-settings`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-settings/SKILL.md) | Configure GSD workflow toggles and model profile |
| [`gsd-ship`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ship/SKILL.md) | Create PR, run review, and prepare for merge after verification passes |
| [`gsd-sketch`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-sketch/SKILL.md) | Sketch UI/design ideas with throwaway HTML mockups, or propose what to sketch next (frontier mode) |
| [`gsd-spec-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-spec-phase/SKILL.md) | Clarify WHAT a phase delivers with ambiguity scoring; produces a SPEC.md before discuss-phase. |
| [`gsd-spike`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-spike/SKILL.md) | Spike an idea through experiential exploration, or propose what to spike next (frontier mode) |
| [`gsd-stats`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-stats/SKILL.md) | Display project statistics — phases, plans, requirements, git metrics, and timeline |
| [`gsd-surface`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-surface/SKILL.md) | Toggle which skills are surfaced — apply a profile, list, or disable a cluster without reinstall |
| [`gsd-thread`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-thread/SKILL.md) | Manage persistent context threads for cross-session work |
| [`gsd-ui-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ui-phase/SKILL.md) | Generate UI design contract (UI-SPEC.md) for frontend phases |
| [`gsd-ui-review`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ui-review/SKILL.md) | Retroactive 6-pillar visual audit of implemented frontend code |
| [`gsd-ultraplan-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-ultraplan-phase/SKILL.md) | [BETA] Offload plan phase to Claude Code's ultraplan cloud; review in browser and import back. |
| [`gsd-undo`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-undo/SKILL.md) | Safe git revert. Roll back phase or plan commits using the phase manifest with dependency checks. |
| [`gsd-update`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-update/SKILL.md) | Update GSD to latest version with changelog display |
| [`gsd-validate-phase`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-validate-phase/SKILL.md) | Retroactively audit and fill Nyquist validation gaps for a completed phase |
| [`gsd-verify-work`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-verify-work/SKILL.md) | Validate built features through conversational UAT |
| [`gsd-workspace`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-workspace/SKILL.md) | Manage GSD workspaces — create, list, or remove isolated workspace environments |
| [`gsd-workstreams`](https://github.com/open-gsd/gsd-core/blob/HEAD/skills/gsd-workstreams/SKILL.md) | Manage parallel workstreams — list, create, switch, status, progress, complete, and resume |

## Agents (36)

| Agent | What it does / when to use |
|---|---|
| [`gsd-advisor-researcher`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-advisor-researcher.md) | Researches a single gray area decision and returns a structured comparison table with rationale. Spawned by discuss-phase advisor mode. |
| [`gsd-ai-researcher`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-ai-researcher.md) | Researches a chosen AI framework's official docs to produce implementation-ready guidance — best practices, syntax, core patterns, and pitfalls distilled for the specific use case. Writes the Framework Quick Reference an… |
| [`gsd-assumptions-analyzer`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-assumptions-analyzer.md) | Deeply analyzes codebase for a phase and returns structured assumptions with evidence. Spawned by discuss-phase assumptions mode. |
| [`gsd-behavior-verifier`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-behavior-verifier.md) | Enumerates interaction-level behaviors a phase delivered and executes the machine-observable ones against the running app through a browser MCP server. Writes DEEP-VERIFY.md and DEEP-VERIFY-CHECKPOINTS.md. Additive — nev… |
| [`gsd-code-fixer`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-code-fixer.md) | Applies fixes to code review findings from REVIEW.md. Reads source files, applies intelligent fixes, and commits each fix atomically. Spawned by /gsd:code-review --fix. |
| [`gsd-code-reviewer`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-code-reviewer.md) | Reviews source files for bugs, security issues, and code quality problems. Produces structured REVIEW.md with severity-classified findings. Spawned by /gsd:code-review. |
| [`gsd-codebase-mapper`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-codebase-mapper.md) | Explores codebase and writes structured analysis documents. Spawned by map-codebase with a focus area (tech, arch, quality, concerns). Writes documents directly to reduce orchestrator context load. |
| [`gsd-debug-session-manager`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-debug-session-manager.md) | Manages multi-cycle /gsd:debug checkpoint and continuation loop in isolated context. Spawns gsd-debugger agents, handles checkpoints via AskUserQuestion, dispatches specialist skills, applies fixes. Returns compact summa… |
| [`gsd-debugger`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-debugger.md) | Investigates bugs using scientific method, manages debug sessions, handles checkpoints. Spawned by /gsd:debug orchestrator. |
| [`gsd-doc-classifier`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-doc-classifier.md) | Classifies a single planning document as ADR, PRD, SPEC, DOC, or UNKNOWN. Extracts title, scope summary, and cross-references. Spawned in parallel by /gsd:ingest-docs. Writes a JSON classification file and returns a one-… |
| [`gsd-doc-synthesizer`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-doc-synthesizer.md) | Synthesizes classified planning docs into a single consolidated context. Applies precedence rules, detects cross-ref cycles, enforces LOCKED-vs-LOCKED hard-blocks, and writes INGEST-CONFLICTS.md with three buckets (auto-… |
| [`gsd-doc-verifier`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-doc-verifier.md) | Verifies factual claims in generated docs against the live codebase. Returns structured JSON per doc. |
| [`gsd-doc-writer`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-doc-writer.md) | Writes and updates project documentation. Spawned with a doc_assignment block specifying doc type, mode (create/update/supplement), and project context. |
| [`gsd-dom-verifier`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-dom-verifier.md) | Verifies live-DOM acceptance criteria for a completed execution wave using a browser MCP server. Writes DOM-VERIFY.md. Additive — never blocks a wave. Spawned by the live-dom-uat capability at execute:wave:post. |
| [`gsd-domain-researcher`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-domain-researcher.md) | Researches the business domain and real-world application context of the AI system being built. Surfaces domain expert evaluation criteria, industry-specific failure modes, regulatory context, and what "good" looks like… |
| [`gsd-eval-auditor`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-eval-auditor.md) | Retroactive audit of an implemented AI phase's evaluation coverage. Checks implementation against the AI-SPEC.md evaluation plan. Scores each eval dimension as COVERED/PARTIAL/MISSING. Produces a scored EVAL-REVIEW.md wi… |
| [`gsd-eval-planner`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-eval-planner.md) | Designs a structured evaluation strategy for an AI phase. Identifies critical failure modes, selects eval dimensions with rubrics, recommends tooling, and specifies the reference dataset. Writes the Evaluation Strategy,… |
| [`gsd-executor`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-executor.md) | Executes GSD plans with atomic commits, deviation handling, checkpoint protocols, and state management. Spawned by execute-phase orchestrator or execute-plan command. |
| [`gsd-framework-selector`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-framework-selector.md) | Presents an interactive decision matrix to surface the right AI/LLM framework for the user's specific use case. Produces a scored recommendation with rationale. Spawned by /gsd:ai-integration-phase and /gsd-select-framew… |
| [`gsd-integration-checker`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-integration-checker.md) | Verifies cross-phase integration and E2E flows. Checks that phases connect properly and user workflows complete end-to-end. |
| [`gsd-intel-updater`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-intel-updater.md) | Analyzes codebase and writes structured intel files to .planning/intel/. |
| [`gsd-mempalace-curator`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-mempalace-curator.md) | Ship-time MemPalace curation — writes the session diary, proposes/creates cross-project tunnels, mirrors extract-learnings into the temporal KG, and runs wing-scoped drawer pruning. Spawned at ship:post by the mempalace… |
| [`gsd-nyquist-auditor`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-nyquist-auditor.md) | Fills Nyquist validation gaps by generating tests and verifying coverage for phase requirements |
| [`gsd-pattern-mapper`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-pattern-mapper.md) | Analyzes codebase for existing patterns and produces PATTERNS.md mapping new files to closest analogs. Read-only codebase analysis spawned by /gsd:plan-phase orchestrator before planning. |
| [`gsd-phase-researcher`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-phase-researcher.md) | Researches how to implement a phase before planning. Produces RESEARCH.md consumed by gsd-planner. Spawned by /gsd:plan-phase orchestrator. |
| [`gsd-plan-checker`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-plan-checker.md) | Verifies plans will achieve phase goal before execution. Goal-backward analysis of plan quality. Spawned by /gsd:plan-phase orchestrator. |
| [`gsd-planner`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-planner.md) | Creates executable phase plans with task breakdown, dependency analysis, and goal-backward verification. Spawned by /gsd:plan-phase orchestrator. |
| [`gsd-project-researcher`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-project-researcher.md) | Researches domain ecosystem before roadmap creation. Produces files in .planning/research/ consumed during roadmap creation. Spawned by /gsd:new-project or /gsd:new-milestone orchestrators. |
| [`gsd-research-synthesizer`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-research-synthesizer.md) | Synthesizes research outputs from parallel researcher agents into SUMMARY.md. Spawned by /gsd:new-project after 4 researcher agents complete. |
| [`gsd-roadmapper`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-roadmapper.md) | Creates project roadmaps with phase breakdown, requirement mapping, success criteria derivation, and coverage validation. Spawned by /gsd:new-project orchestrator. |
| [`gsd-security-auditor`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-security-auditor.md) | Verifies threat mitigations from PLAN.md threat model exist in implemented code. Returns structured security verdict (SECURED / OPEN_THREATS / ESCALATE). Spawned by /gsd:secure-phase. |
| [`gsd-ui-auditor`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-ui-auditor.md) | Retroactive 6-pillar visual audit of implemented frontend code. Produces scored UI-REVIEW.md. Spawned by /gsd:ui-review orchestrator. |
| [`gsd-ui-checker`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-ui-checker.md) | Validates UI-SPEC.md design contracts against 7 quality dimensions. Produces BLOCK/FLAG/PASS verdicts. Spawned by /gsd:ui-phase orchestrator. |
| [`gsd-ui-researcher`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-ui-researcher.md) | Produces UI-SPEC.md design contract for frontend phases. Reads upstream artifacts, detects design system state, asks only unanswered questions. Spawned by /gsd:ui-phase orchestrator. |
| [`gsd-user-profiler`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-user-profiler.md) | Analyzes extracted session messages across 8 behavioral dimensions to produce a scored developer profile with confidence levels and evidence. Spawned by profile orchestration workflows. |
| [`gsd-verifier`](https://github.com/open-gsd/gsd-core/blob/HEAD/agents/gsd-verifier.md) | Verifies phase goal achievement through goal-backward analysis. Checks codebase delivers what phase promised, not just that tasks completed. Creates VERIFICATION.md report. |

## Slash commands (72)

`/add-tests`, `/ai-integration-phase`, `/audit-fix`, `/audit-milestone`, `/audit-uat`, `/autonomous`, `/capture`, `/cleanup`, `/code-review`, `/complete-milestone`, `/config`, `/debug`, `/discuss-phase`, `/docs-update`, `/eval-review`, `/execute-phase`, `/explore`, `/extract-learnings`, `/fast`, `/forensics`, `/graphify`, `/health`, `/help`, `/import`, `/inbox`, `/ingest-docs`, `/manager`, `/map-codebase`, `/mempalace-capture`, `/mempalace-recall`, `/milestone-summary`, `/mvp-phase`, `/new-milestone`, `/new-project`, `/next`, `/ns-context`, `/ns-ideate`, `/ns-manage`, `/ns-project`, `/ns-review`, `/ns-workflow`, `/onboard`, `/pause-work`, `/phase`, `/plan-phase`, `/plan-review-convergence`, `/pr-branch`, `/profile-user`, `/progress`, `/quick-batch`, `/quick`, `/resume-work`, `/review-backlog`, `/review`, `/secure-phase`, `/settings`, `/ship`, `/sketch`, `/spec-phase`, `/spike`, `/stats`, `/surface`, `/thread`, `/ui-phase`, `/ui-review`, `/ultraplan-phase`, `/undo`, `/update`, `/validate-phase`, `/verify-work`, `/workspace`, `/workstreams`
