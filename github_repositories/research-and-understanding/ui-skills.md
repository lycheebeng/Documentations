# ibelick/ui-skills

[https://github.com/ibelick/ui-skills](https://github.com/ibelick/ui-skills) · list: [Research & understanding](README.md) · captured 2026-12-09

## What it is for

"Skills for Design Engineers": a registry and site (ui-skills.com) for UI skills (baseline UI, motion and others), rather than skills stored in this repo. You browse and fetch them with a CLI (`npx ui-skills start`, `categories`, `list --category motion`, `get baseline-ui`) or through an MCP server at `https://www.ui-skills.com/mcp` (tools `list_skills`, `get_skill`). The skill files themselves live in ibelick/skills.

**Use it when:** You want to find and pull a ready-made design-engineering skill (motion, UI polish) into your agent.

## How it works

```mermaid
flowchart LR
  U["You / agent"] --> CLI["npx ui-skills list / get"]
  U --> MCP["MCP: list_skills / get_skill"]
  CLI --> Reg["ui-skills.com registry"]
  MCP --> Reg
  Reg --> Sk["Skill files (ibelick/skills)"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
