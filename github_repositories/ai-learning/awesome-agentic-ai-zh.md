# WenyuChiou/awesome-agentic-ai-zh

[https://github.com/WenyuChiou/awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) · list: [AI learning](README.md) · captured 2026-12-09

## What it is for

A trilingual (Traditional Chinese, English, Simplified Chinese) learning map for agentic AI, from LLM basics to reliable multi-agent systems, with 240+ curated resources and hands-on exercises. It has 10 learning stations (Stage 0 to 8, plus 7.5) and three routes: Track A (use CLI agents such as Claude Code), Track B (build agents from scratch) and an everyday-user route. Its one skill is a sample tutor used in a Stage 5 exercise.

**Use it when:** You want a guided, ordered path into AI agents, in Chinese or English, with exercises.

## How it works

```mermaid
flowchart LR
  S0["Stage 0-2: foundations, LLM, prompts"] --> TA["Track A: CLI agents"]
  S0 --> TB["Track B: build agents"]
  TA --> S5["Stage 5: Claude Code ecosystem"]
  TB --> S3["Stage 3-4: agent loop, workflow graph"]
  S3 --> S5
  S5 --> S6["Stage 6-7: memory, RAG, production"]
  S6 --> S8["Stage 8: agent interfaces"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`tool-calling-tutor`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/HEAD/examples/stage-5/tool-calling-tutor/SKILL.md) | Use when a tool-calling agent does not call a tool, sends wrong arguments, loops without stopping, or needs a function schema. Guides a four-branch diagnosis and five-step schema repair. Not for framework-specific, MCP-server or production-observability questions. |

## Agents (0)

_No agents found._
