# mvanhorn/last30days-skill

[https://github.com/mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) · list: [Research & understanding](README.md) · captured 2026-12-03

## What it is for

/last30days: an agent-led research engine for what happened in the last 30 days on a topic. It ranks findings by people's votes and engagement, and by prediction-market money, across Reddit, X, Hacker News, YouTube and more.

**Use it when:** You need recent trends, opinions or news on a topic, not static knowledge.

## How it works

```mermaid
flowchart LR
  Q["Topic"] --> S["Search sources<br/>Reddit, X, HN, YouTube, markets"]
  S --> R["Rank by votes, engagement,<br/>money behind predictions"]
  R --> SY["Synthesize last-30-day brief"]
  DOC["doctor"] -.-> S
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`last30days`](https://github.com/mvanhorn/last30days-skill/blob/HEAD/skills/last30days/SKILL.md) | Research the last 30 days; doctor diagnoses broken sources. |

## Agents (0)

_No agents found._
