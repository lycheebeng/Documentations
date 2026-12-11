# tirth8205/code-review-graph

[https://github.com/tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) · list: [Coding like an engineer](README.md) · captured 2026-12-03

## What it is for

A local code knowledge graph built with Tree-sitter and kept up to date by hooks. Over MCP it gives the agent a small review context: callers, dependents, tests and the blast radius of a change, so it reads only the files that matter.

**Use it when:** Reviewing PRs or refactoring in a big repo when you want fewer tokens and an impact analysis.

## How it works

```mermaid
flowchart LR
  C["Codebase"] --> TS["Tree-sitter parse"]
  TS --> G["SQLite knowledge graph"]
  H["Git hooks / watch"] --> G
  G --> MCP["MCP server"]
  MCP --> RV["review-pr / review-delta"]
  MCP --> RF["refactor-safely"]
  MCP --> DB["debug-issue / explore-codebase"]
```

## Skills (8)

| Skill | What it does / when to use |
|---|---|
| [`code-review-graph`](https://github.com/tirth8205/code-review-graph/blob/HEAD/code_review_graph/assets/code-review-graph/SKILL.md) | Use the local code-review-graph knowledge graph for compact repository exploration, architecture questions, code review, debugging, dependency tracing, impact analysis, and refactoring safety checks. Use when the user me… |
| [`build-graph`](https://github.com/tirth8205/code-review-graph/blob/HEAD/skills/build-graph/SKILL.md) | Build or update the code review knowledge graph. Run this first to initialise, or let hooks keep it updated automatically. |
| [`debug-issue`](https://github.com/tirth8205/code-review-graph/blob/HEAD/skills/debug-issue/SKILL.md) | Systematically debug issues using graph-powered code navigation |
| [`explore-codebase`](https://github.com/tirth8205/code-review-graph/blob/HEAD/skills/explore-codebase/SKILL.md) | Navigate and understand codebase structure using the knowledge graph |
| [`refactor-safely`](https://github.com/tirth8205/code-review-graph/blob/HEAD/skills/refactor-safely/SKILL.md) | Plan and execute safe refactoring using dependency analysis |
| [`review-changes`](https://github.com/tirth8205/code-review-graph/blob/HEAD/skills/review-changes/SKILL.md) | Perform a structured code review using change detection and impact |
| [`review-delta`](https://github.com/tirth8205/code-review-graph/blob/HEAD/skills/review-delta/SKILL.md) | Review only changes since last commit using impact analysis. Token-efficient delta review with automatic blast-radius detection. |
| [`review-pr`](https://github.com/tirth8205/code-review-graph/blob/HEAD/skills/review-pr/SKILL.md) | Review a PR or branch diff using the knowledge graph for full structural context. Outputs a structured review with blast-radius analysis. |

## Agents (0)

_No agents found._
