# KKKKhazix/AIHOT

[https://github.com/KKKKhazix/AIHOT](https://github.com/KKKKhazix/AIHOT) · list: [Tools](README.md) · captured 2026-12-22

## What it is for

A self-hosted website framework that finds hot topics and writes its own daily report. It collects from your sources, has an LLM pre-filter and score twice, clusters reports of the same event, and publishes daily, weekly and monthly digests. Agents can read it over MCP, RSS or a public API. Needs Docker, Node.js 24 and an OpenAI-compatible API key.

**Use it when:** You want your own industry news site with your sources and your selection criteria.

## How it works

```mermaid
flowchart LR
  Src["Sources: RSS / pages / API / X"] --> F["Pre-filter"]
  F --> Sc["Score twice"]
  Sc --> W["Write title and summary"]
  W --> C["Cluster into events"]
  C --> H["Hot list + daily / weekly / monthly"]
  H --> Out["Site / RSS / MCP"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
