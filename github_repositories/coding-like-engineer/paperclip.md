# paperclipai/paperclip

[https://github.com/paperclipai/paperclip](https://github.com/paperclipai/paperclip) · list: [Coding like an engineer](README.md) · captured 2026-12-09

## What it is for

An open-source Node.js server and React UI that orchestrates a team of AI agents to run a business ("if OpenClaw is an employee, Paperclip is the company"). You bring your own agents (Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Hermes and more), set goals, and track tasks, costs, budgets, permissions and history from one dashboard that looks like a task manager. Most of the skills below are for maintaining Paperclip itself (evals, releases, PR gardening); the end-user ones are `paperclip`, `paperclip-create-agent`, `delegate-work` and the catalog skills.

**Use it when:** You run many agents at once and want org charts, budgets, approvals and an audit trail, rather than 20 loose terminals.

## How it works

```mermaid
flowchart LR
  G["Business goal"] --> UI["Paperclip dashboard"]
  UI --> ORG["Org chart + budgets + governance"]
  ORG --> AD["Adapters"]
  AD --> A1["Claude Code"]
  AD --> A2["Codex / Cursor / Gemini"]
  AD --> A3["Custom process / HTTP"]
  A1 --> W["Tasks, runs, costs, history"]
  A2 --> W
  A3 --> W
  W --> UI
  SK["Skills catalog"] --> AD
```

## Skills (77)

Counts exclude test fixtures, per-tool copies of the plugin skills, older `skills-releases` versions and the duplicated `doc-maintenance` catalog copy. Only the `.agents/skills` entries and `design-guide` had their frontmatter captured; the rest are listed by name only.

| Skill | What it does / when to use |
|---|---|
| [`add-product-e2e-eval`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/add-product-e2e-eval/SKILL.md) | Add or extend a Paperclip full-stack runner E2E workflow, fixture, matcher, or report evidence path for local or Daytona execution. |
| [`add-runner-eval`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/add-runner-eval/SKILL.md) | Add or extend a Paperclip Runner protocol evaluation definition, roster, assertion, or report fixture with provenance and narrow validation. |
| [`channels-queues-and-workflows`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/channels-queues-and-workflows/SKILL.md) | Design and run Paperclip channel queues, inboxes, and multi-agent workflows with leases, assign, handoff, CAS labels, DAG deps, and human gates. |
| [`check-pr`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/check-pr/SKILL.md) | Check a GitHub, GitLab, or Perforce PR/MR/CL for review comments, failing checks, and PR-body gaps. Use when asked to inspect, fix, or prepare a change for submission. |
| [`company-creator`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/company-creator/SKILL.md) | Create agent company packages that conform to agentcompanies/v1. Use when asked to create a company, scaffold an agent team, hire agents, or turn a repo/skills collection into a company package. |
| [`create-agent-adapter`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-agent-adapter/SKILL.md) | Create or modify Paperclip agent adapters across server, UI, and CLI surfaces. Use when adding support for a new CLI agent, API agent, custom process, or adapter package. |
| [`create-case`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-case/SKILL.md) | Create and kick off a Paperclip case from a user request, with workflow instructions and an initial agent. |
| [`create-connector`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-connector/SKILL.md) | Create a Paperclip app connector end-to-end: research official docs, run a product alignment interview to pick the right track (MCP, REST adapter, managed OAuth, skills, chat, or aggregator), implement, and prove live. |
| [`create-external-bot-integration`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-external-bot-integration/SKILL.md) | Build and qualify external bots such as Dot in Paperclip. Use for two-way work, invitation, identity, wakeup, Runner lifecycle, native tools, recovery, and Cloud delivery. |
| [`create-issue-interaction-ui`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-issue-interaction-ui/SKILL.md) | Add a new Paperclip issue-thread interaction kind end-to-end, such as request_confirmation, checkbox confirmations, ask_user_questions, or suggest_tasks cards. |
| [`create-paperclip-bundled-skill`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-paperclip-bundled-skill/SKILL.md) | Turn an idea, tweet, or task into a skill in the Paperclip skills catalog (packages/skills-catalog): research prior art, author it, add examples, regenerate the manifest. |
| [`create-runner-adapter`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-runner-adapter/SKILL.md) | Add a new harness/provider integration to native Paperclip Runner, from requirements and protocol research through implementation, packaging, and real end-to-end acceptance. |
| [`create-verification-skill`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does, in any language, framework, or platform. Use when a project has no scripted way to prove UI/CLI/service behavior. |
| [`deal-with-security-advisory`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/deal-with-security-advisory/SKILL.md) | Handle confidential GitHub Security Advisory response for Paperclip: advisory triage, private-fork fixes, CVE/publication steps, and immediate security releases. |
| [`diagnose-why-work-stopped`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/diagnose-why-work-stopped/SKILL.md) | Compatibility entry point for failed, stalled, looping, or over-recovered Paperclip work. Use fix-failed-paperclip-run for the full workflow; honors a diagnosis-only scope. |
| [`directions-lab`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/directions-lab/SKILL.md) | Scaffold a directions lab that shows shipped UI (Today) beside 2-3 design directions, with surface tabs, theme and animation toggles, registered in design-proposals Storybook. |
| [`doc-maintenance`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/doc-maintenance/SKILL.md) | Audit README and PRODUCT docs against recent git history for drift and make minimal PR-ready edits. Use after major feature merges, or on a schedule. |
| [`fix-failed-paperclip-run`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/fix-failed-paperclip-run/SKILL.md) | Diagnose and fix failed, stuck, slow, or incorrectly blocked Paperclip tasks and runs: trace the root cause, prove a regression red then green, verify the real workflow, deliver a PR with passing checks. |
| [`fix-slow-queries`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/fix-slow-queries/SKILL.md) | Diagnose and fix slow Paperclip PostgreSQL queries using Cloud and Neon evidence, local reproduction, performance comparisons, regression tests, and a PR with passing checks. |
| [`garden-inbox`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/garden-inbox/SKILL.md) | Scan a Paperclip user's Mine inbox, classify reversible archive candidates, request checkbox confirmation, and archive only accepted selections. |
| [`honeycomb-tracing`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/honeycomb-tracing/SKILL.md) | Trace Paperclip runs, requests, and full CI suites in Honeycomb. Find traces, diagnose latency, design readable waterfalls, configure opt-in OpenTelemetry, or add missing spans. |
| [`maintain-storybook`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/maintain-storybook/SKILL.md) | Keep Paperclip stories and their downstream catalog aligned with the feature map and production UI. Reconcile story drift, classify prototypes, update fixtures. |
| [`maintain-verification-skill`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/maintain-verification-skill/SKILL.md) | Keep a project's verification skill and product/agent access maps aligned with current source and real evidence. |
| [`paperclip-create-plugin`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/paperclip-create-plugin/SKILL.md) | Create and develop external Paperclip plugins with the CLI-first workflow: scaffold, iterate locally, install into Paperclip, update plugin authoring docs. |
| [`paperclip-dev-workspace-run-verify-fix`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/paperclip-dev-workspace-run-verify-fix/SKILL.md) | Run, verify, reseed, and repair Paperclip isolated dev workspace services; prove health, login readiness, cloned data, runtime visibility, and correct port ownership. |
| [`paperclip-evals`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/paperclip-evals/SKILL.md) | Choose, inspect, validate, and report Paperclip Runner or Product E2E evaluations while preserving evidence, provenance, cost, and failure classification. |
| [`paperclip-page`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/paperclip-page/SKILL.md) | Publish static HTML pages and asset folders to the Paperclip S3/CloudFront page host, to deploy or share a persistent page, prototype, report, or static site. |
| [`pr-gardening`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/pr-gardening/SKILL.md) | Discover the PRs this Paperclip instance opened, report what each is for and how merge-ready it is, and drive non-ready ones back to green with /prepare-paperclip-pr, never merging. |
| [`pr-report`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/pr-report/SKILL.md) | Produce a maintainer-grade PR or contribution report as HTML or Markdown: deep review, design explanation, system comparison, or merge recommendation. |
| [`prcheckloop`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/prcheckloop/SKILL.md) | Iterate on a GitHub PR until latest-head checks are green or a precise blocker is named. |
| [`prepare-paperclip-pr`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/prepare-paperclip-pr/SKILL.md) | Prepare a Paperclip branch for PR with commits, template body, and checks. |
| [`release-changelog-discord-message`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/release-changelog-discord-message/SKILL.md) | Write the Discord announcement for a stable Paperclip release from the release changelog. |
| [`release-changelog`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/release-changelog/SKILL.md) | Generate the stable Paperclip release changelog by reading commits, changesets, and merged PR context since the last stable tag. |
| [`release`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/release/SKILL.md) | Coordinate a full Paperclip release across engineering verification, npm, GitHub, smoke testing, and announcement follow-up. |
| [`review-storybook`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/review-storybook/SKILL.md) | Review Paperclip stories for a feature or change using the Storybook catalog, production source, and browser tests; report component, mock, interaction, and visual evidence separately. |
| [`setup-code-maintenance-bot`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/setup-code-maintenance-bot/SKILL.md) | Set up a Paperclip agent and routine that applies a code-maintenance skill to a repository and opens pull requests (nightly, scheduled or webhook-driven). |
| [`terminal-bench-loop`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/terminal-bench-loop/SKILL.md) | Run one Terminal-Bench task through a bounded Paperclip smoke/diagnosis/fix loop until it passes. |
| [`test-audit`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/test-audit/SKILL.md) | Garden the test suite by finding and removing redundant, vacuous, or implementation-coupled tests while preserving useful regression coverage. |
| [`verify-paperclip`](https://github.com/paperclipai/paperclip/blob/HEAD/.agents/skills/verify-paperclip/SKILL.md) | Verify Paperclip from a source checkout, published npm install, or existing staging or production stack by driving real UI or CLI journeys and capturing evidence. |
| [`design-guide`](https://github.com/paperclipai/paperclip/blob/HEAD/.claude/skills/design-guide/SKILL.md) | Paperclip UI design system guide for building consistent, reusable frontend components: component creation, design tokens, styling and conventions. |
| [`delegate-work`](https://github.com/paperclipai/paperclip/blob/HEAD/integrations/assistant-plugins/shared/skills/delegate-work/SKILL.md) | _Description not captured in the sync data._ Assistant plugin skill (Claude and Codex plugins). |
| [`follow-up-results`](https://github.com/paperclipai/paperclip/blob/HEAD/integrations/assistant-plugins/shared/skills/follow-up-results/SKILL.md) | _Description not captured in the sync data._ Assistant plugin skill (Claude and Codex plugins). |
| [`review-my-team`](https://github.com/paperclipai/paperclip/blob/HEAD/integrations/assistant-plugins/shared/skills/review-my-team/SKILL.md) | _Description not captured in the sync data._ Assistant plugin skill (Claude and Codex plugins). |
| [`paperclip-task-bridge`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/adapters/hermes/skills/paperclip-task-bridge/SKILL.md) | _Description not captured in the sync data._ Hermes adapter skill. |
| [`index-refresh`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/plugins/plugin-llm-wiki/skills/index-refresh/SKILL.md) | _Description not captured in the sync data._ LLM-wiki plugin skill. |
| [`paperclip-distill`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/plugins/plugin-llm-wiki/skills/paperclip-distill/SKILL.md) | _Description not captured in the sync data._ LLM-wiki plugin skill. |
| [`wiki-ingest`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/plugins/plugin-llm-wiki/skills/wiki-ingest/SKILL.md) | _Description not captured in the sync data._ LLM-wiki plugin skill. |
| [`wiki-lint`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/plugins/plugin-llm-wiki/skills/wiki-lint/SKILL.md) | _Description not captured in the sync data._ LLM-wiki plugin skill. |
| [`wiki-maintainer`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/plugins/plugin-llm-wiki/skills/wiki-maintainer/SKILL.md) | _Description not captured in the sync data._ LLM-wiki plugin skill. |
| [`wiki-query`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/plugins/plugin-llm-wiki/skills/wiki-query/SKILL.md) | _Description not captured in the sync data._ LLM-wiki plugin skill. |
| [`issue-triage`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/paperclip-operations/issue-triage/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (paperclip-operations). |
| [`reflection-coach`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/paperclip-operations/reflection-coach/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (paperclip-operations). |
| [`status-card-query`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/paperclip-operations/status-card-query/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (paperclip-operations). |
| [`summarize-status`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/paperclip-operations/summarize-status/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (paperclip-operations). |
| [`task-planning`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/paperclip-operations/task-planning/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (paperclip-operations). |
| [`paperclip-capsules`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/product/paperclip-capsules/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (product). |
| [`wireframe`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/product/wireframe/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (product). |
| [`qa-acceptance`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/quality/qa-acceptance/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (quality). |
| [`github-pr-workflow`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/bundled/software-development/github-pr-workflow/SKILL.md) | _Description not captured in the sync data._ Bundled catalog skill (software-development). |
| [`agent-browser`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/optional/browser/agent-browser/SKILL.md) | _Description not captured in the sync data._ Optional catalog skill (browser). |
| [`release-announcement`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/optional/content/release-announcement/SKILL.md) | _Description not captured in the sync data._ Optional catalog skill (content). |
| [`simplified-english`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/optional/content/simplified-english/SKILL.md) | _Description not captured in the sync data._ Optional catalog skill (content). |
| [`ramp`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/optional/finance/ramp/SKILL.md) | _Description not captured in the sync data._ Optional catalog skill (finance). |
| [`design-critique`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/optional/product/design-critique/SKILL.md) | _Description not captured in the sync data._ Optional catalog skill (product). |
| [`prepare-mcp-integration`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/skills-catalog/catalog/optional/software-development/prepare-mcp-integration/SKILL.md) | _Description not captured in the sync data._ Optional catalog skill (software-development). |
| [`content-calendar`](https://github.com/paperclipai/paperclip/blob/HEAD/packages/teams-catalog/catalog/optional/content/content-machine/skills/content-calendar/SKILL.md) | _Description not captured in the sync data._ Teams catalog skill (content-machine). |
| [`first-task`](https://github.com/paperclipai/paperclip/blob/HEAD/server/src/onboarding-assets/first-task/skills/first-task/SKILL.md) | _Description not captured in the sync data._ Onboarding skill for a new user's first task. |
| [`agentmail`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/agentmail/SKILL.md) | _Description not captured in the sync data._ |
| [`complain`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/complain/SKILL.md) | _Description not captured in the sync data._ |
| [`paperclip-board`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-board/SKILL.md) | _Description not captured in the sync data._ |
| [`paperclip-converting-plans-to-tasks`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-converting-plans-to-tasks/SKILL.md) | _Description not captured in the sync data._ |
| [`paperclip-create-agent`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-create-agent/SKILL.md) | _Description not captured in the sync data._ |
| [`paperclip-lite`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-lite/SKILL.md) | _Description not captured in the sync data._ |
| [`paperclip`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip/SKILL.md) | _Description not captured in the sync data._ |
| [`para-memory-files`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/para-memory-files/SKILL.md) | _Description not captured in the sync data._ |
| [`slack`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/slack/SKILL.md) | _Description not captured in the sync data._ |
| [`suggestion-box`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/suggestion-box/SKILL.md) | _Description not captured in the sync data._ |

## Agents (6)

Descriptions were not captured in the sync data (the agent files had no frontmatter in the cache).

| Agent | What it does / when to use |
|---|---|
| [`codemod-runner`](https://github.com/paperclipai/paperclip/blob/HEAD/.claude/agents/codemod-runner.md) | _Description not captured._ Claude Code subagent used when working on the Paperclip repo. |
| [`token-auditor`](https://github.com/paperclipai/paperclip/blob/HEAD/.claude/agents/token-auditor.md) | _Description not captured._ Claude Code subagent used when working on the Paperclip repo. |
| [`coder`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-create-agent/references/agents/coder.md) | Role template used by `paperclip-create-agent` when hiring a coder agent. |
| [`qa`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-create-agent/references/agents/qa.md) | Role template used by `paperclip-create-agent` when hiring a QA agent. |
| [`securityengineer`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-create-agent/references/agents/securityengineer.md) | Role template used by `paperclip-create-agent` when hiring a security engineer agent. |
| [`uxdesigner`](https://github.com/paperclipai/paperclip/blob/HEAD/skills/paperclip-create-agent/references/agents/uxdesigner.md) | Role template used by `paperclip-create-agent` when hiring a UX designer agent. |
