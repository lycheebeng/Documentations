# 21st-dev/magic-mcp

[https://github.com/21st-dev/magic-mcp](https://github.com/21st-dev/magic-mcp) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

"Like v0, but in your editor." Magic MCP is now the **21st MCP**: search 10,000+ React/Tailwind (shadcn-compatible) components on 21st.dev, pull their code, get inspiration, search brand logos as SVG, and (with paid AI access) generate new UI from a prompt. This repo is now a thin compatibility proxy plus a plugin (MCP server + UI skill). Needs a 21st.dev API key; old Magic keys were reset. ~6.8k stars, ISC.

**Use it when:** You want a ready-made component (pricing table, hero, navbar, form) instead of having the agent invent one.

Install: `claude plugin marketplace add 21st-dev/magic-mcp`, then `/plugin install 21st`. Or `npx @21st-dev/cli@latest init --client claude`.

## How it works

```mermaid
flowchart LR
  Ask["Need a UI component"] --> S["21st-ui skill"]
  S --> M["21st MCP (HTTP, API key)"]
  M --> Se["search / get_component"]
  M --> G["generate (AI access only)"]
  M --> Lo["search_logo"]
  Se --> Code["React + Tailwind code in your repo"]
  G --> Code
  Lo --> Code
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`21st-ui`](https://github.com/21st-dev/magic-mcp/blob/HEAD/skills/21st-ui/SKILL.md) | Find, install and generate UI with 21st.dev. Use when the user asks for a UI component, wants design inspiration, needs a brand logo as an SVG component, or wants to generate new UI from a prompt. |

## Agents (0)

_No agents found._ (Ships an MCP server: tools such as `search`, `get_component`, `get_inspiration`, `generate`, `search_logo`.)
