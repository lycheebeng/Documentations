# headroomlabs-ai/headroom

[https://github.com/headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) · list: [Saving tokens & agent workflows](README.md) · captured 2026-12-03

## What it is for

A Python/TS library and skill that compresses tool outputs, logs, JSON and chat history before each LLM call. It cuts input tokens by 21-57% on agent scenarios while keeping errors and outliers. It runs locally and caches the originals.

**Use it when:** Your own app or agent sends large tool output or logs to an LLM and costs are too high.

## How it works

```mermaid
flowchart LR
  M["Messages + tool outputs"] --> C["headroom.compress"]
  C --> K["Keep errors, stack traces,<br/>first/last, outliers"]
  C --> DR["Drop repeats + low-info"]
  K --> O["Smaller messages"]
  DR --> O
  C --> CA["Originals cached locally"]
  O --> LLM["LLM call"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`headroom`](https://github.com/headroomlabs-ai/headroom/blob/HEAD/skills/headroom/SKILL.md) | Use when a Python or TypeScript app sends large tool outputs, logs, JSON, search results or long chat history to an LLM and the task is to cut input tokens, reduce token cost, fit a context window, or trim tool results w… |

## Agents (0)

_No agents found._
