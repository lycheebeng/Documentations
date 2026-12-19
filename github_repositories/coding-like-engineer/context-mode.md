# mksglu/context-mode

[https://github.com/mksglu/context-mode](https://github.com/mksglu/context-mode) · list: [Coding like an engineer](README.md) · captured 2026-12-19

## What it is for

A local plugin that keeps bulky tool output out of the agent's context window. Commands and file reads run in a sandbox, the raw output is indexed in a local SQLite FTS5 database, and the agent gets back only a short summary it can search later, which the author says cuts context use by up to 99%. It works with Claude Code, Codex, Gemini CLI, Copilot CLI, OpenCode, Pi and others, with zero telemetry. Its skills only check, report on and update the plugin itself (plus one maintainer release skill).

**Use it when:** Long sessions keep hitting context limits because test logs, big files or API responses flood the conversation.

## How it works

```mermaid
flowchart LR
  A["Agent tool call<br/>run / read / fetch"] --> S["context-mode sandbox"]
  S --> DB["SQLite FTS5 index<br/>of the full output"]
  S --> SUM["Short summary<br/>back to the agent"]
  SUM --> A
  A --> Q["Search the index<br/>when details are needed"]
  Q --> DB
```

## Skills (4)

| Skill | What it does / when to use |
|---|---|
| [`release`](https://github.com/mksglu/context-mode/blob/HEAD/.claude/skills/release/SKILL.md) | Maintainer skill for cutting a context-mode release. Only useful inside this repo. |
| [`ctx-doctor`](https://github.com/mksglu/context-mode/blob/HEAD/skills/ctx-doctor/SKILL.md) | Check that context-mode is installed and working, as a table. |
| [`ctx-stats`](https://github.com/mksglu/context-mode/blob/HEAD/skills/ctx-stats/SKILL.md) | Show how much context context-mode saved, as a detailed report. |
| [`ctx-upgrade`](https://github.com/mksglu/context-mode/blob/HEAD/skills/ctx-upgrade/SKILL.md) | Update context-mode to the latest release. |

## Agents (0)

_No agents found._
