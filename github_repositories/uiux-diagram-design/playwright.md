# microsoft/playwright

[https://github.com/microsoft/playwright](https://github.com/microsoft/playwright) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-09

## What it is for

Microsoft's web automation and testing framework: one API driving Chromium, Firefox and WebKit. It comes as a test runner (Playwright Test), a library, a CLI for coding agents (`npm i -g @playwright/cli`), an MCP server (`npx @playwright/mcp`) and a VS Code extension. For agents it ships user-facing skills (`playwright-cli`, component testing, trace inspection) and three test agents (planner → generator → healer). The skills under `.claude/skills` are for maintaining Playwright itself.

**Use it when:** You want an agent to drive a real browser, write end-to-end tests for your app, or fix flaky/failing tests.

## How it works

```mermaid
flowchart LR
  App["Your web app"] --> Pl["planner agent: test plan"]
  Pl --> Ge["generator agent: spec files"]
  Ge --> Run["Playwright Test (Chromium / Firefox / WebKit)"]
  Run -->|fails| He["healer agent: fix tests"]
  He --> Run
  Ag["Coding agent"] --> CLI["playwright-cli skill / MCP"] --> Br["Real browser"]
```

## Skills (11)

| Skill | What it does / when to use |
|---|---|
| [`api-review`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/api-review/SKILL.md) | Produce the "Playwright 1.xx API Review" artifact for a range of commits - the public API additions and the breaking or behavior changes that affect existing users since the last API review or since the last release, ord… |
| [`playwright-audit-deps`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/playwright-audit-deps/SKILL.md) | Roll the runtime dependencies that npm audit flags with a moderate or higher advisory to safe versions that are at least 8 days old, and commit them with a table of every package the lock file change touched (old and new… |
| [`playwright-bisect-chromium`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/playwright-bisect-chromium/SKILL.md) | Bisect a Chromium regression down to the upstream commit with the prebuilt per-commit Chrome for Testing builds - no Chromium checkout and no build. Use when a test or a repro passes on an older Chromium and fails on a n… |
| [`playwright-cherry-pick`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/playwright-cherry-pick/SKILL.md) | Cherry-pick a commit or PR from main into a release branch (release-<version>) and retitle it as cherry-pick(#<pr>): <original title>. Use when asked to cherry-pick, backport, or port a change into a release. |
| [`playwright-dev`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/playwright-dev/SKILL.md) | Explains how to develop Playwright - add APIs, MCP tools, CLI commands, and vendor dependencies. |
| [`playwright-devops`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/playwright-devops/SKILL.md) | DevOps workflows for Playwright - CI failure analysis, workflow debugging, and release operations. |
| [`playwright-release-notes`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/playwright-release-notes/SKILL.md) | Write the release notes for a Playwright release - the Node.js notes in docs/src/release-notes-js.md together with the Python, Java and .NET translations, and the GitHub markdown for each language's release. Use when ask… |
| [`playwright-test-results`](https://github.com/microsoft/playwright/blob/HEAD/.claude/skills/playwright-test-results/SKILL.md) | Query Playwright CI test results from the aggregated DuckDB database. Answers questions about flaky tests, failure rates, slow tests, and per-run/SHA/PR results without hunting through GitHub artifacts. |
| [`playwright-cli`](https://github.com/microsoft/playwright/blob/HEAD/packages/playwright-core/src/tools/skills/playwright-cli/SKILL.md) | Automate browser interactions, test web pages and work with Playwright tests. |
| [`playwright-component-testing`](https://github.com/microsoft/playwright/blob/HEAD/packages/playwright-core/src/tools/skills/playwright-component-testing/SKILL.md) | Set up component testing with Playwright using a story gallery — scaffold stories and a gallery dev page driven by the built-in mount fixture, no dedicated component-testing runtime. Use when asked to test React or Vue c… |
| [`playwright-trace`](https://github.com/microsoft/playwright/blob/HEAD/packages/playwright-core/src/tools/skills/playwright-trace/SKILL.md) | Inspect Playwright trace files from the command line — list actions, view requests, console, errors, snapshots and screenshots. |

## Agents (3)

| Agent | What it does / when to use |
|---|---|
| [`playwright-test-planner`](https://github.com/microsoft/playwright/blob/HEAD/packages/playwright/src/agents/playwright-test-planner.agent.md) | Use this agent when you need to create comprehensive test plan for a web application or website |
| [`playwright-test-generator`](https://github.com/microsoft/playwright/blob/HEAD/packages/playwright/src/agents/playwright-test-generator.agent.md) | Use this agent when you need to create automated browser tests using Playwright |
| [`playwright-test-healer`](https://github.com/microsoft/playwright/blob/HEAD/packages/playwright/src/agents/playwright-test-healer.agent.md) | Use this agent when you need to debug and fix failing Playwright tests |

## Slash commands

Prompt files in `packages/playwright/src/agents/`: `playwright-test-plan` (create test plan), `playwright-test-generate` (generate tests), `playwright-test-heal` (fix tests), `playwright-test-coverage` (produce test coverage). Copies of the three agents also sit in `examples/todomvc/` for `.claude` and `.github`.
