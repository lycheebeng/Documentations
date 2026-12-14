# cursor/plugins

[https://github.com/cursor/plugins](https://github.com/cursor/plugins) · list: [Coding like an engineer](README.md) · captured 2026-12-14

## What it is for

Cursor's plugin specification plus its official plugins, each a standalone directory with its own manifest. The developer-tool plugins cover CI fixing, PR review and shipping (`cursor-team-kit`, `thermos`), repo-compatibility scans, parallel cloud-agent orchestration, the opinionated `pstack` / `dyl-stack` workflows, the Cursor SDK, Grok voice and learning plugins. About 100 `third_party` plugins connect SaaS tools (Google Workspace, GitHub, Salesforce, HubSpot, X and others); only a few of those ship skills. Skill counts below leave out the `harness/pstack/claude-code` copy of pstack.

**Use it when:** You want ready-made CI, PR-review and verification workflows, pstack's engineering principles, or a reference for writing and publishing plugins.

## How it works

```mermaid
flowchart LR
  M["Marketplace manifest"] --> P["Plugin dir + plugin.json"]
  P --> S["Skills"]
  P --> A["Agents"]
  P --> R["Rules / hooks / MCP"]
  S --> TK["cursor-team-kit: fix-ci, review-and-ship"]
  S --> PS["pstack / dyl-stack: principles + workflows"]
  S --> TH["thermos: deep review"]
  S --> OR["orchestrate: parallel cloud agents"]
  A --> SUB["Subagents: ci-watcher, advisor, reviewers"]
  P --> TP["third_party: SaaS integrations"]
```

## Skills (126)

Descriptions marked † come from the repo's frontmatter; the rest are summarised from the skill name and the plugin's marketplace description, because their frontmatter was not in the cache.

| Skill | What it does / when to use |
|---|---|
| [`advisor`](https://github.com/cursor/plugins/blob/HEAD/advisor/skills/advisor/SKILL.md) | † Advisor mode: consult a stronger (or different) model before major decisions, when stuck on an error, and before declaring a task done. Use for `/advisor`. |
| [`check-agent-compatibility`](https://github.com/cursor/plugins/blob/HEAD/agent-compatibility/skills/check-agent-compatibility/SKILL.md) | † Run the full repo compatibility pass: scanner score, startup path, validation loop and docs reliability. |
| [`cli-for-agents`](https://github.com/cursor/plugins/blob/HEAD/cli-for-agent/skills/cli-for-agents/SKILL.md) | † Design or review CLIs so coding agents can run them reliably: non-interactive flags, layered `--help` with examples, stdin/pipelines, actionable errors, idempotency, dry-run. |
| [`continual-learning`](https://github.com/cursor/plugins/blob/HEAD/continual-learning/skills/continual-learning/SKILL.md) | † Keep `AGENTS.md` current by delegating transcript mining and updates to the `agents-memory-updater` subagent. |
| [`create-plugin-scaffold`](https://github.com/cursor/plugins/blob/HEAD/create-plugin/skills/create-plugin-scaffold/SKILL.md) | † Create a new Cursor plugin scaffold with a valid manifest, component directories and marketplace wiring. |
| [`review-plugin-submission`](https://github.com/cursor/plugins/blob/HEAD/create-plugin/skills/review-plugin-submission/SKILL.md) | † Audit a Cursor plugin for marketplace readiness: manifests, component metadata, discovery paths, submission quality. |
| [`cursor-sdk`](https://github.com/cursor/plugins/blob/HEAD/cursor-sdk/skills/cursor-sdk/SKILL.md) | † Guide building apps, scripts, CI pipelines or automations on the Cursor TypeScript SDK (`@cursor/sdk`). |
| [`check-compiler-errors`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/check-compiler-errors/SKILL.md) | † Run compile and type-check commands and report failures. |
| [`control-cli`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/control-cli/SKILL.md) | † Build or adapt a local harness to drive, inspect and profile an interactive CLI or TUI. Use for CLI UX checks, startup regressions, leaks, hangs. |
| [`control-ui`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/control-ui/SKILL.md) | † Build or adapt a local browser/CDP harness to drive and inspect a web, IDE or Electron UI: screenshots, accessibility snapshots, perf profiles, visual diffs. |
| [`deslop`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/deslop/SKILL.md) | † Remove AI-generated code slop introduced in the branch and clean up code style. |
| [`fix-ci`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/fix-ci/SKILL.md) | † Find failing PR checks, inspect logs or external check links, and apply focused fixes. |
| [`fix-merge-conflicts`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/fix-merge-conflicts/SKILL.md) | † Resolve merge conflicts non-interactively, validate build and tests, and finalize. |
| [`get-pr-comments`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/get-pr-comments/SKILL.md) | † Fetch and summarize review comments from the active pull request. |
| [`loop-on-ci`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/loop-on-ci/SKILL.md) | † Monitor PR checks and fix failures until green, using `gh pr checks` as the source of truth. |
| [`make-pr-easy-to-review`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/make-pr-easy-to-review/SKILL.md) | † Prepare PRs for review: clean noisy history, improve the description, add reviewer guidance without changing behavior. |
| [`new-branch-and-pr`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/new-branch-and-pr/SKILL.md) | † Create a fresh branch, complete the work and open a pull request. |
| [`pr-review-canvas`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/pr-review-canvas/SKILL.md) | † Generate an interactive PR review walkthrough as an HTML page: core vs mechanical files, reviewer annotations, diffs with moved-code detection. |
| [`review-and-ship`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/review-and-ship/SKILL.md) | † Review the branch for bugs, intent fit and test coverage; run or write tests; commit focused work; open or update a PR. |
| [`run-smoke-tests`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/run-smoke-tests/SKILL.md) | † Run Playwright smoke tests, debug failures and verify fixes. |
| [`thermo-nuclear-code-quality-review`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md) | † Extremely strict maintainability review: abstraction quality, giant files, spaghetti-condition growth. |
| [`verify-this`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/verify-this/SKILL.md) | † Verify a claim with fresh local evidence: restate it falsifiably, capture baseline and treatment, return VERIFIED, NOT VERIFIED or INCONCLUSIVE. |
| [`weekly-review`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/weekly-review/SKILL.md) | † Weekly synthesis of authored commits with highlights by bugfix, tech debt and net-new work. |
| [`what-did-i-get-done`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/what-did-i-get-done/SKILL.md) | † Summarize authored commits over a chosen time period into a concise update. |
| [`workflow-from-chats`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/skills/workflow-from-chats/SKILL.md) | † Extract durable working preferences from recent Cursor chats and turn them into skills, rules or workflow docs. |
| [`docs-canvas`](https://github.com/cursor/plugins/blob/HEAD/docs-canvas/skills/docs-canvas/SKILL.md) | † Render a documentation-style Cursor Canvas: architecture notes, API references, walkthroughs and how-tos with sections, TOC and cross-references. |
| [`build-figma`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/build-figma/SKILL.md) | † Implement a Figma design URL into a web, desktop or shared UI: Figma MCP intake, map nodes to the repo's design system, then a `verify-this` visual judge. |
| [`dyl-mode`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/dyl-mode/SKILL.md) | † Dylan's agent style on top of pstack: concise verified delivery, root causes over patches, live UI proof, hard merge gates. |
| [`dyl-ready-pr`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/dyl-ready-pr/SKILL.md) | † Get a PR merge-ready: deep `/dyl-review` until green, mark ready, resolve conflicts, babysit CI and comments. |
| [`dyl-review`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/dyl-review/SKILL.md) | † Review PRs in Dylan's style: up to 7 copy-pasteable asks and one green/yellow/red call. "Deep" adds thermos and Bugbot. |
| [`principle-the-algorithm`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/principle-the-algorithm/SKILL.md) | † Before designing a non-trivial change: make the requirement less dumb, delete, optimize, accelerate, automate, then repeat. |
| [`add-dictation`](https://github.com/cursor/plugins/blob/HEAD/grok-voice/skills/add-dictation/SKILL.md) | † Add Grok speech-to-text: a dictation mic in the composer, live captions, or transcribing recordings with timestamps and diarization. |
| [`add-read-aloud`](https://github.com/cursor/plugins/blob/HEAD/grok-voice/skills/add-read-aloud/SKILL.md) | † Add Grok text-to-speech: read-aloud buttons, auto-speak, narration, IVR prompts. |
| [`add-voice`](https://github.com/cursor/plugins/blob/HEAD/grok-voice/skills/add-voice/SKILL.md) | † Add Grok realtime speech-to-speech voice mode to an app, including replacing an STT-LLM-TTS cascade or OpenAI Realtime. |
| [`debug-voice`](https://github.com/cursor/plugins/blob/HEAD/grok-voice/skills/debug-voice/SKILL.md) | † Debug a Grok realtime voice session by installing a dev-only log pipeline and fixing from the captured logs. |
| [`orchestrate`](https://github.com/cursor/plugins/blob/HEAD/orchestrate/skills/orchestrate/SKILL.md) | Fan large tasks out across parallel cloud agents with planners, workers, verifiers and structured handoffs. |
| [`origin-api`](https://github.com/cursor/plugins/blob/HEAD/origin-apps/skills/origin-api/SKILL.md) | Build on the Cursor Origin API: fetch the live spec first, then follow the rules for credentials, scopes, webhooks, paging and errors. |
| [`port-github-app-to-origin`](https://github.com/cursor/plugins/blob/HEAD/origin-apps/skills/port-github-app-to-origin/SKILL.md) | Plan the port of an existing GitHub App to the Origin API. |
| [`pr-review-canvas`](https://github.com/cursor/plugins/blob/HEAD/pr-review-canvas/skills/pr-review-canvas/SKILL.md) | Render PR diffs as a review canvas grouped by importance (standalone plugin version). |
| [`reproduce-and-fix-issues`](https://github.com/cursor/plugins/blob/HEAD/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md) | Part of the "benny" automation: reproduce a reported issue and fix it. |
| [`setup-benny`](https://github.com/cursor/plugins/blob/HEAD/pstack/automations/benny/skills/setup-benny/SKILL.md) | Set up the "benny" issue-handling automation. |
| [`triage-issue-reports`](https://github.com/cursor/plugins/blob/HEAD/pstack/automations/benny/skills/triage-issue-reports/SKILL.md) | Part of the "benny" automation: triage incoming issue reports. |
| [`architect`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/architect/SKILL.md) | † Sketch types, signatures and module structure before code, then stay in the loop while implementation fills in. Use for non-trivial work. |
| [`arena`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/arena/SKILL.md) | † Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. |
| [`automate-me`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/automate-me/SKILL.md) | † Draft or revise a personal "-mode" skill that captures how you work, so agents follow your style. |
| [`benchmark-checklist`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/benchmark-checklist/SKILL.md) | † Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance) before you report or act on it. |
| [`blast-radius`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/blast-radius/SKILL.md) | † Find what a change could break elsewhere before it ships, and prove it is safe by running real code. |
| [`bro`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/bro/SKILL.md) | Plain, casual reply style (referenced by dyl-stack as the `/bro` replies). |
| [`correct`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/correct/SKILL.md) | pstack skill for correcting the agent's course or output. |
| [`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/create-formal-verification-skill/SKILL.md) | Create a formal-verification skill for a project. |
| [`create-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/create-verification-skill/SKILL.md) | Create a verification skill for a project. |
| [`figure-it-out`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/figure-it-out/SKILL.md) | Investigate and work something out independently instead of asking. |
| [`how`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/how/SKILL.md) | Explain how something works. |
| [`in-your-own-words`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/in-your-own-words/SKILL.md) | Have the agent restate its understanding in its own words. |
| [`interrogate`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/interrogate/SKILL.md) | Question the user or the plan to surface gaps before building. |
| [`ketchup-video`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/ketchup-video/SKILL.md) | Catch up on a video (variant of `ketchup`). |
| [`ketchup`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/ketchup/SKILL.md) | Catch up on recent changes or context. |
| [`maintain-formal-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/maintain-formal-verification-skill/SKILL.md) | Keep a formal-verification skill up to date. |
| [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/maintain-verification-skill/SKILL.md) | Keep a verification skill up to date. |
| [`make-bot-ui`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/make-bot-ui/SKILL.md) | Build a UI for a bot. |
| [`no-comments`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/no-comments/SKILL.md) | Write code without comments (pairs with the `comment-sicko` agent). |
| [`no-prose`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/no-prose/SKILL.md) | Keep replies free of padding prose. |
| [`poteto-help`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-help/SKILL.md) | Help and index for the pstack skills. |
| [`poteto-mode`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/SKILL.md) | The pstack author's working-style mode, run via the `poteto-agent` agent. |
| [`principle-attack-the-premise`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-attack-the-premise/SKILL.md) | Principle: challenge the premise of a task before working on it. |
| [`principle-boundary-discipline`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-boundary-discipline/SKILL.md) | Principle: keep module and API boundaries clean. |
| [`principle-build-the-lever`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-build-the-lever/SKILL.md) | Principle: build the tool that makes the whole class of work easier. |
| [`principle-encode-lessons-in-structure`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) | Principle: turn lessons into structure (types, tests, tooling), not just notes. |
| [`principle-exhaust-the-design-space`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-exhaust-the-design-space/SKILL.md) | Principle: explore the options before committing to a design. |
| [`principle-experience-first`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-experience-first/SKILL.md) | Principle: start from the user experience. |
| [`principle-explain-the-number`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-explain-the-number/SKILL.md) | Principle: do not report a number without explaining it. |
| [`principle-fix-root-causes`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-fix-root-causes/SKILL.md) | Principle: fix root causes, not symptoms. |
| [`principle-foundational-thinking`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-foundational-thinking/SKILL.md) | Principle: reason from the foundations of the problem. |
| [`principle-guard-the-context-window`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-guard-the-context-window/SKILL.md) | Principle: protect the context window from noise. |
| [`principle-laziness-protocol`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-laziness-protocol/SKILL.md) | Principle: do the least work that fully solves the task. |
| [`principle-make-operations-idempotent`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-make-operations-idempotent/SKILL.md) | Principle: design operations so they are safe to repeat. |
| [`principle-migrate-callers-then-delete-legacy-apis`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Principle: move every caller to the new API, then delete the old one. |
| [`principle-minimize-reader-load`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-minimize-reader-load/SKILL.md) | Principle: make code and text cheap to read. |
| [`principle-model-the-domain`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-model-the-domain/SKILL.md) | Principle: model the domain explicitly. |
| [`principle-never-block-on-the-human`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-never-block-on-the-human/SKILL.md) | Principle: keep working instead of waiting for the human. |
| [`principle-outcome-oriented-execution`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-outcome-oriented-execution/SKILL.md) | Principle: work toward the outcome, not the checklist. |
| [`principle-prove-it-works`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-prove-it-works/SKILL.md) | Principle: show evidence that the change works. |
| [`principle-redesign-from-first-principles`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-redesign-from-first-principles/SKILL.md) | Principle: redesign from first principles rather than patching. |
| [`principle-separate-before-serializing-shared-state`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) | Principle: separate shared state before adding locking or serialization. |
| [`principle-sequence-verifiable-units`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-sequence-verifiable-units/SKILL.md) | Principle: break work into units that can each be verified. |
| [`principle-subtract-before-you-add`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-subtract-before-you-add/SKILL.md) | Principle: remove before adding. |
| [`principle-test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) | Principle: test observable behavior, not internals. |
| [`principle-type-system-discipline`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-type-system-discipline/SKILL.md) | Principle: lean on the type system. |
| [`recall`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/recall/SKILL.md) | Recall earlier context or decisions. |
| [`reflect`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/reflect/SKILL.md) | Reflect on the work and capture lessons. |
| [`reframe`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/reframe/SKILL.md) | Reframe the problem from a different angle. |
| [`setup-pstack`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/setup-pstack/SKILL.md) | Install and configure pstack. |
| [`sharpen`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/sharpen/SKILL.md) | Sharpen a vague request or draft. |
| [`show-me-your-work`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/show-me-your-work/SKILL.md) | Have the agent show the evidence behind its result. |
| [`statechart`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/statechart/SKILL.md) | Model behavior as a statechart. |
| [`swarm`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/swarm/SKILL.md) | Run work across several parallel agents. |
| [`tdd`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/tdd/SKILL.md) | Test-driven development workflow. |
| [`teach`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/teach/SKILL.md) | Teach a concept or the codebase to the user. |
| [`technical-writing`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/technical-writing/SKILL.md) | Write clear technical documents. |
| [`typescript-best-practices`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/typescript-best-practices/SKILL.md) | TypeScript conventions and best practices. |
| [`unslop`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/unslop/SKILL.md) | Remove AI-sounding slop from text or code. |
| [`why`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/why/SKILL.md) | Explain why something is the way it is. |
| [`cancel-ralph`](https://github.com/cursor/plugins/blob/HEAD/ralph-loop/skills/cancel-ralph/SKILL.md) | Cancel a running Ralph loop. |
| [`ralph-loop-help`](https://github.com/cursor/plugins/blob/HEAD/ralph-loop/skills/ralph-loop-help/SKILL.md) | Help for the Ralph loop plugin. |
| [`ralph-loop`](https://github.com/cursor/plugins/blob/HEAD/ralph-loop/skills/ralph-loop/SKILL.md) | Run an iterative, self-referential AI loop (the Ralph Wiggum technique). |
| [`create-learning-path`](https://github.com/cursor/plugins/blob/HEAD/teaching/skills/create-learning-path/SKILL.md) | Map skills and build a practice plan. |
| [`run-learning-retrospective`](https://github.com/cursor/plugins/blob/HEAD/teaching/skills/run-learning-retrospective/SKILL.md) | Run a learning retrospective. |
| [`thermo-nuclear-code-quality-review`](https://github.com/cursor/plugins/blob/HEAD/thermos/skills/thermo-nuclear-code-quality-review/SKILL.md) | Harsh code-quality rubric review (thermos plugin version). |
| [`thermo-nuclear-review`](https://github.com/cursor/plugins/blob/HEAD/thermos/skills/thermo-nuclear-review/SKILL.md) | Deep security and correctness audit of a branch with parallel subagents. |
| [`thermos`](https://github.com/cursor/plugins/blob/HEAD/thermos/skills/thermos/SKILL.md) | Orchestrate the thermo-nuclear reviews, with optional merge-ready PR flows. |
| [`google-docs`](https://github.com/cursor/plugins/blob/HEAD/third_party/google-docs/skills/google-docs/SKILL.md) | Read, create and edit Google Docs. |
| [`google-drive`](https://github.com/cursor/plugins/blob/HEAD/third_party/google-drive/skills/google-drive/SKILL.md) | Search, read, create and share Drive files. |
| [`google-sheets`](https://github.com/cursor/plugins/blob/HEAD/third_party/google-sheets/skills/google-sheets/SKILL.md) | Read, write and append spreadsheet data. |
| [`google-slides`](https://github.com/cursor/plugins/blob/HEAD/third_party/google-slides/skills/google-slides/SKILL.md) | Create, edit and render presentations. |
| [`safe-transactions`](https://github.com/cursor/plugins/blob/HEAD/third_party/morpho/skills/safe-transactions/SKILL.md) | Morpho plugin: build Safe transactions. |
| [`personalize-with-prosocial`](https://github.com/cursor/plugins/blob/HEAD/third_party/prosocial/skills/personalize-with-prosocial/SKILL.md) | Prosocial plugin: personalize with Prosocial. |
| [`recheck-config`](https://github.com/cursor/plugins/blob/HEAD/third_party/redocly/skills/recheck-config/SKILL.md) | Redocly plugin: check Recheck configuration. |
| [`recheck-lint`](https://github.com/cursor/plugins/blob/HEAD/third_party/redocly/skills/recheck-lint/SKILL.md) | Redocly plugin: lint with Recheck. |
| [`redocly-api-docs`](https://github.com/cursor/plugins/blob/HEAD/third_party/redocly/skills/redocly-api-docs/SKILL.md) | Redocly plugin: API documentation. |
| [`redocly-authoring`](https://github.com/cursor/plugins/blob/HEAD/third_party/redocly/skills/redocly-authoring/SKILL.md) | Redocly plugin: docs authoring. |
| [`redocly-cli`](https://github.com/cursor/plugins/blob/HEAD/third_party/redocly/skills/redocly-cli/SKILL.md) | Redocly plugin: use the Redocly CLI. |
| [`redocly-lint-rules`](https://github.com/cursor/plugins/blob/HEAD/third_party/redocly/skills/redocly-lint-rules/SKILL.md) | Redocly plugin: lint rules. |
| [`redocly`](https://github.com/cursor/plugins/blob/HEAD/third_party/redocly/skills/redocly/SKILL.md) | Redocly plugin: overview skill. |
| [`tailscale-setup`](https://github.com/cursor/plugins/blob/HEAD/third_party/tailscale/skills/tailscale-setup/SKILL.md) | Tailscale plugin: set up Tailscale. |
| [`x-money-guide`](https://github.com/cursor/plugins/blob/HEAD/third_party/x-money/skills/x-money-guide/SKILL.md) | X Money plugin: usage guide. |
| [`x-api-mcp-guide`](https://github.com/cursor/plugins/blob/HEAD/third_party/x/skills/x-api-mcp-guide/SKILL.md) | X plugin: guide to the X API MCP. |

## Agents (14)

Agent frontmatter was not in the cache, so these are summarised from the file names and plugin descriptions.

| Agent | What it does / when to use |
|---|---|
| [`advisor-subagent`](https://github.com/cursor/plugins/blob/HEAD/advisor/agents/advisor-subagent.md) | The stronger model that the `advisor` skill consults at checkpoints. |
| [`compatibility-scan-review`](https://github.com/cursor/plugins/blob/HEAD/agent-compatibility/agents/compatibility-scan-review.md) | Reviews the repo compatibility scanner's results. |
| [`docs-reliability-review`](https://github.com/cursor/plugins/blob/HEAD/agent-compatibility/agents/docs-reliability-review.md) | Audits the docs against what the repo actually does. |
| [`startup-review`](https://github.com/cursor/plugins/blob/HEAD/agent-compatibility/agents/startup-review.md) | Audits the repo's startup path. |
| [`validation-review`](https://github.com/cursor/plugins/blob/HEAD/agent-compatibility/agents/validation-review.md) | Audits the repo's validation loop (tests, lint, build). |
| [`agents-memory-updater`](https://github.com/cursor/plugins/blob/HEAD/continual-learning/agents/agents-memory-updater.md) | Mines transcripts and updates `AGENTS.md` with high-signal bullets. |
| [`plugin-architect`](https://github.com/cursor/plugins/blob/HEAD/create-plugin/agents/plugin-architect.md) | Designs and scaffolds new agent plugins. |
| [`ci-watcher`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/agents/ci-watcher.md) | Watches CI for a branch or PR. |
| [`thermo-nuclear-code-quality-review`](https://github.com/cursor/plugins/blob/HEAD/cursor-team-kit/agents/thermo-nuclear-code-quality-review.md) | Runs the strict maintainability review as a subagent. |
| [`dyl-agent`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/agents/dyl-agent.md) | Agent that works in the dyl-stack style. |
| [`comment-sicko`](https://github.com/cursor/plugins/blob/HEAD/pstack/agents/comment-sicko.md) | pstack agent that polices code comments. |
| [`poteto-agent`](https://github.com/cursor/plugins/blob/HEAD/pstack/agents/poteto-agent.md) | pstack agent that works in the author's style. |
| [`thermo-nuclear-code-quality-review-subagent`](https://github.com/cursor/plugins/blob/HEAD/thermos/agents/thermo-nuclear-code-quality-review-subagent.md) | Subagent for the thermos code-quality review. |
| [`thermo-nuclear-review-subagent`](https://github.com/cursor/plugins/blob/HEAD/thermos/agents/thermo-nuclear-review-subagent.md) | Subagent for the thermos security/correctness review. |
