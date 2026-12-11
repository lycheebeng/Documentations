# cathrynlavery/diagram-design

[https://github.com/cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

Draws on-brand diagrams as one self-contained HTML + SVG file. Supports 54 types (architecture, sequence, ER, flowchart, timeline, quadrant and more), can pull your site's palette and fonts, and imports or exports draw.io, Mermaid and Excalidraw.

**Use it when:** You need a polished diagram for a doc or deck, better-looking than raw Mermaid.

## How it works

```mermaid
flowchart LR
  Ask["Plain-language request"] --> Pick["Agent picks diagram type<br/>54 types"]
  Brand["Onboard brand URL"] -.-> Style["Palette + fonts"]
  Pick --> Style
  Style --> H["Single HTML + SVG file"]
  H --> X["Export PNG / SVG"]
  Imp["draw.io / Mermaid /<br/>Excalidraw import"] -.-> Pick
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`diagram-design`](https://github.com/cathrynlavery/diagram-design/blob/HEAD/skills/diagram-design/SKILL.md) | Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, steps, timeline, git graph, swimlane, quadrant, radar/spider, polar chart (polar/radial lollipop), loo… |

## Agents (0)

_No agents found._

## Slash commands (7)

`/doctor`, `/export-diagram`, `/import-drawio`, `/import-excalidraw`, `/import-mermaid`, `/import-plantuml`, `/profile`
