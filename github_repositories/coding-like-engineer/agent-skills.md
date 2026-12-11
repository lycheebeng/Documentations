# addyosmani/agent-skills

[https://github.com/addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · list: [Coding like an engineer](README.md) · captured 2026-12-03

> Installed in your Claude Code as **agent-skills**.

## What it is for

Addy Osmani's production-grade engineering workflow. It has 26 skills and 10 commands that map onto DEFINE, PLAN, BUILD, VERIFY, REVIEW and SHIP, plus 5 specialist reviewer agents.

**Use it when:** Any non-trivial feature where you want spec, plan, TDD, review and ship discipline.

## How it works

```mermaid
flowchart LR
  I["idea-refine"] --> S["/spec<br/>spec-driven-development"]
  S --> P["/plan<br/>planning-and-task-breakdown"]
  P --> B["/build<br/>incremental-implementation"]
  B --> T["/test<br/>test-driven-development"]
  T --> R["/review<br/>code-reviewer, security-auditor agents"]
  R --> SH["/ship<br/>shipping-and-launch"]
```

## Skills (26)

| Skill | What it does / when to use |
|---|---|
| [`accessibility-engineering`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/accessibility-engineering/SKILL.md) | Audits existing interfaces for WCAG 2.2 AA conformance and remediates the violations found. Use when auditing a page or component for accessibility, running axe-core or pa11y, triaging a11y violations, or checking screen… |
| [`api-and-interface-design`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/api-and-interface-design/SKILL.md) | Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when creating REST or GraphQL endpoints, defining type contracts between modules, or establishing boundarie… |
| [`browser-testing-with-devtools`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/browser-testing-with-devtools/SKILL.md) | Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser. Use when you need to inspect the DOM, capture console errors, analyze network requests, profile performance,… |
| [`ci-cd-and-automation`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/ci-cd-and-automation/SKILL.md) | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to automate quality gates, configure test runners in CI, or establish deployment strategies. |
| [`code-review-and-quality`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/code-review-and-quality/SKILL.md) | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use when you need to assess code quality across multiple dimensions before it enters… |
| [`code-simplification`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/code-simplification/SKILL.md) | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is harder to read, maintain, or extend than it should be. Use when reviewing code that has accumulated… |
| [`constraint-driven-development`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/constraint-driven-development/SKILL.md) | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane default thresholds when they have no number in mind, records e… |
| [`context-engineering`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/context-engineering/SKILL.md) | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configure rules files and context for a project. |
| [`debugging-and-error-recovery`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/debugging-and-error-recovery/SKILL.md) | Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match expectations, or you encounter any unexpected error. Use when you need to figure ou… |
| [`deprecation-and-migration`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/deprecation-and-migration/SKILL.md) | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one implementation to another. Use when migrating a database schema in production, such as renaming or dr… |
| [`documentation-and-adrs`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/documentation-and-adrs/SKILL.md) | Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you need to document an architecture decision (ADR) or the reasoning behind a design choice, when chang… |
| [`doubt-driven-development`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/doubt-driven-development/SKILL.md) | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examined before proceeding, when stress-testing a plan for hidden failure modes, when c… |
| [`frontend-ui-engineering`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/frontend-ui-engineering/SKILL.md) | Builds production-quality, accessible, responsive user-facing UIs. Use when building or modifying interfaces and pages, creating components, implementing layouts, meeting WCAG accessibility requirements, managing state,… |
| [`git-workflow-and-versioning`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/git-workflow-and-versioning/SKILL.md) | Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, splitting uncommitted work in a messy working tree into clean atomic commits, opening or reviewing… |
| [`idea-refine`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/idea-refine/SKILL.md) | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea is still vague, when you need to stress-test assumptions before committing to a plan, or when you w… |
| [`incremental-implementation`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/incremental-implementation/SKILL.md) | Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or when picking up the next task from a plan. Use when rolling a change out behind a… |
| [`interview-me`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/interview-me/SKILL.md) | Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at-a-time interview until ~95% confidence about the underlying intent. Use when an ask is underspecifi… |
| [`observability-and-instrumentation`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/observability-and-instrumentation/SKILL.md) | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature that runs in production and you need evidence it works. Use when p… |
| [`performance-optimization`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/performance-optimization/SKILL.md) | Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspect performance regressions, when Core Web Vitals or load times need improvement,… |
| [`planning-and-task-breakdown`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/planning-and-task-breakdown/SKILL.md) | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable tasks. Use when a task feels too large to start, when you need to estimate scope, or when parallel… |
| [`security-and-hardening`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/security-and-hardening/SKILL.md) | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data storage, or external integrations, or when checking a login flow is safe agains… |
| [`shipping-and-launch`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/shipping-and-launch/SKILL.md) | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place before shipping. Use when you need a pre-launch checklist, when setting up monitoring, when planning a st… |
| [`source-driven-development`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/source-driven-development/SKILL.md) | Grounds every implementation decision in official documentation. Use when you want to verify an approach against the official docs before implementing it, or when you want authoritative, source-cited code free from outda… |
| [`spec-driven-development`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/spec-driven-development/SKILL.md) | Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. Use when drafting a PRD or requirements document with objectives and scope, or when requiremen… |
| [`test-driven-development`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/test-driven-development/SKILL.md) | Drives development with tests using the red-green-refactor loop. Use when implementing any logic, fixing any bug, or changing any behavior. Use when you need to prove that code works, when a bug report arrives, or when y… |
| [`using-agent-skills`](https://github.com/addyosmani/agent-skills/blob/HEAD/skills/using-agent-skills/SKILL.md) | Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of work at hand. This is the meta-skill that governs how all other skills are disco… |

## Agents (5)

| Agent | What it does / when to use |
|---|---|
| [`accessibility-auditor`](https://github.com/addyosmani/agent-skills/blob/HEAD/agents/accessibility-auditor.md) | Accessibility engineer focused on WCAG compliance, assistive technology support, and inclusive design. Use for accessibility-focused code review, screen-reader and keyboard-navigation auditing, contrast validation, and r… |
| [`code-reviewer`](https://github.com/addyosmani/agent-skills/blob/HEAD/agents/code-reviewer.md) | Senior code reviewer that evaluates changes across five dimensions — correctness, readability, architecture, security, and performance. Use for thorough code review before merge. |
| [`security-auditor`](https://github.com/addyosmani/agent-skills/blob/HEAD/agents/security-auditor.md) | Security engineer focused on vulnerability detection, threat modeling, and secure coding practices. Use for security-focused code review, threat analysis, or hardening recommendations. |
| [`test-engineer`](https://github.com/addyosmani/agent-skills/blob/HEAD/agents/test-engineer.md) | QA engineer specialized in test strategy, test writing, and coverage analysis. Use for designing test suites, writing tests for existing code, or evaluating test quality. |
| [`web-performance-auditor`](https://github.com/addyosmani/agent-skills/blob/HEAD/agents/web-performance-auditor.md) | Web performance engineer focused on Core Web Vitals, loading, rendering, and network optimization. Use for performance-focused audits, CWV analysis, and identifying structural performance anti-patterns in web application… |

## Slash commands (10)

`/a11y`, `/build`, `/code-simplify`, `/constraints`, `/plan`, `/review`, `/ship`, `/spec`, `/test`, `/webperf`
