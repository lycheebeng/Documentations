# morluto/rea

[https://github.com/morluto/rea](https://github.com/morluto/rea) · list: [Research & understanding](README.md) · captured 2026-12-03

## What it is for

REA, "Reverse Engineer Anything": one MCP server for reverse engineering native binaries, .NET/Java, Electron/JS apps, firmware and browser targets. It can also build agent environments of web apps. (Most other skills maintain REA itself.)

**Use it when:** You want to understand how a feature in an app or binary works internally.

## How it works

```mermaid
flowchart LR
  T["Target: binary, Electron app,<br/>firmware, web app"] --> R["REA MCP"]
  R --> PR{"Providers"}
  PR --> ST["Static analysis"]
  PR --> DY["Runtime / dynamic"]
  ST --> EV["Evidence"]
  DY --> EV
  EV --> EX["Explanation of how it works"]
  R --> AE["AgentEnv bundles"]
```

## Skills (6)

| Skill | What it does / when to use |
|---|---|
| [`rea-analysis-optimization`](https://github.com/morluto/rea/blob/HEAD/.agents/skills/rea-analysis-optimization/SKILL.md) | Optimize REA providers and shared analysis workflows for agent context, latency, CPU, and memory while preserving correctness and Evidence. Use for analysis bottlenecks and cache or query design; CI/test-suite optimizati… |
| [`rea-bug-fix`](https://github.com/morluto/rea/blob/HEAD/.agents/skills/rea-bug-fix/SKILL.md) | Fix a reproduced REA defect at its owning boundary; use when a tool, contract, recovery, lifecycle, or result is wrong, not for new features or suite-wide CI audits. |
| [`rea-changelog-update`](https://github.com/morluto/rea/blob/HEAD/.agents/skills/rea-changelog-update/SKILL.md) | Prepare or rewrite REA release changelogs and GitHub release notes from pinned Git history, with verified contributor thanks and Release Please synchronization. |
| [`rea-ci-tests-audit`](https://github.com/morluto/rea/blob/HEAD/.agents/skills/rea-ci-tests-audit/SKILL.md) | Audit REA CI and test suites for correctness, fixture drift, false passes, and measured performance; use for suite or workflow investigations and efficiency changes, rather than ordinary feature testing or a single test… |
| [`rea-tool-design`](https://github.com/morluto/rea/blob/HEAD/.agents/skills/rea-tool-design/SKILL.md) | Audit, investigate, design, or change REA investigation tools, CLI/MCP contracts, provider capabilities, and Evidence semantics. |
| [`reverse-engineer-anything`](https://github.com/morluto/rea/blob/HEAD/.agents/skills/reverse-engineer-anything/SKILL.md) | Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA, and build agent environments (AgentEnv bundles) of web applications from a live instance or a capture, and of Linux… |

## Agents (0)

_No agents found._
