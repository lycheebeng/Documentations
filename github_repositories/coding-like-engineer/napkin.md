# blader/napkin

[https://github.com/blader/napkin](https://github.com/blader/napkin) · list: [Coding like an engineer](README.md) · captured 2026-12-09

## What it is for

A per-repo runbook the agent keeps for itself. It records its own mistakes, your corrections and what worked in `.claude/napkin.md`, reads it at the start of every session, and keeps it curated: categories sorted by priority, top 10 items each, stale entries pruned. Works with Claude Code and Codex.

**Use it when:** The agent keeps repeating the same mistakes in one repo and you're tired of correcting it.

Install: `git clone https://github.com/blader/napkin.git ~/.claude/skills/napkin`.

## How it works

```mermaid
flowchart LR
  S["Session starts"] --> R["Read .claude/napkin.md"]
  R --> W["Work"]
  W --> M{"Mistake or correction?"}
  M -->|yes| L["Log it in napkin.md"]
  L --> C["Curate: sort by priority, top 10 per category"]
  C --> W
  M -->|no| W
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`napkin`](https://github.com/blader/napkin/blob/HEAD/SKILL.md) | Maintain a per-repo napkin as a continuously curated runbook (not a session log). Activates EVERY session. Read and curate it before work, keep only recurring high-value guidance, organize by priority-sorted categories,… |

## Agents (0)

_No agents found._
