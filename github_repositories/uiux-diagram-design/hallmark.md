# Nutlope/hallmark

[https://github.com/Nutlope/hallmark](https://github.com/Nutlope/hallmark) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

An anti-AI-slop design skill (by Together AI) for building new websites and pages that look designed, not generated. It deals three themes from a catalog of fifty "materials", builds the page around what the visitor came to do (a booking page books, a shop sells), and lints the result in a real browser against machine-made tells. A fresh-context reviewer gets the last word. Gates come in tiers: **Floor** (contrast, focus, reduced motion, invented facts, broken phone layout) never ships; **Reflex** gates can be overruled with a reason; **Finish** checks never block. Ships 755 openly licensed photos. ~66k stars, MIT.

**Use it when:** Building a new page or site from scratch. For an existing design, only by name: `/hallmark redesign <path>` or `/hallmark audit <path>`.

## How it works

```mermaid
flowchart LR
  P["Prompt / URL / app"] --> T["Deal 3 of 50 themes"]
  T --> B["Build page around the job"]
  B --> L["Browser lint: Floor / Reflex / Finish gates"]
  L --> R["Fresh-context reviewer"]
  R --> Out["Shipped page"]
  E["Existing page"] -.->|"redesign / audit"| L
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`hallmark`](https://github.com/Nutlope/hallmark/blob/HEAD/skills/hallmark/SKILL.md) | Design skill for websites and new pages that look designed, not generated. Use when asked to build or design something new, or when Hallmark is named. Args: `<prompt>`, `redesign <path>`, `audit <path>`. |

## Agents (0)

_No agents found._
