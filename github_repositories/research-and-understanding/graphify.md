# Graphify-Labs/graphify

[https://github.com/Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) · list: [Research & understanding](README.md) · captured 2026-12-03

## What it is for

Turns a codebase into a queryable knowledge graph (in `graphify-out/`) that agents and people share across sessions. You can trace dependencies and ask architecture questions without re-reading files.

**Use it when:** Recurring architecture or "how does X connect to Y" questions on the same repo.

## How it works

```mermaid
flowchart LR
  C["Codebase"] --> B["graphify build"]
  B --> G["graphify-out/ graph"]
  G --> Q["Agent queries:<br/>deps, relationships"]
  G --> H["Humans browse"]
  Q --> A["Answers with context<br/>reused across sessions"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`graphify`](https://github.com/Graphify-Labs/graphify/blob/HEAD/graphify/skill.md) | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the question should be treated as a graphify query first. Turns any input (cod… |

## Agents (0)

_No agents found._
