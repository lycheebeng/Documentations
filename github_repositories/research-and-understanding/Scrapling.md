# D4Vinci/Scrapling

[https://github.com/D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) · list: [Research & understanding](README.md) · captured 2026-12-03

## What it is for

An adaptive Python web-scraping library: HTTP fetchers, stealth browsers, JS rendering, concurrent spiders, and parsing that survives site changes. Its skill lets an agent scrape pages through it.

**Use it when:** An agent needs data from sites that block simple fetches or render with JavaScript.

## How it works

```mermaid
flowchart LR
  U["URL / site"] --> F{"Fetcher"}
  F --> HT["HTTP"]
  F --> ST["Stealth browser"]
  F --> JS["Dynamic JS render"]
  HT --> P["Adaptive parser<br/>survives layout changes"]
  ST --> P
  JS --> P
  SP["Spiders: concurrent crawl"] --> P
  P --> D["Structured data"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`scrapling-official`](https://github.com/D4Vinci/Scrapling/blob/HEAD/agent-skill/Scrapling-Skill/SKILL.md) | Scrape web pages using Scrapling with HTTP requests, stealth browsers, JavaScript rendering, browser actions, API response capture, concurrent spiders, and adaptive parsing. Use when asked to scrape, crawl, or extract da… |

## Agents (0)

_No agents found._
