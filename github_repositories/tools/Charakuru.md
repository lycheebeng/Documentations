# nanocle/Charakuru

[https://github.com/nanocle/Charakuru](https://github.com/nanocle/Charakuru) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

A kit that turns one full-body character image into a VRM 1.0 avatar (about 100k polygons). A browser app runs on your PC while Claude Code or Codex follow its skills through seven steps: source image, eight-view images, mesh check (Tripo), proportions, rigging, expressions and a test, then VRM export. It needs a Tripo Studio account with credits, Blender with the VRM add-on, Node 22+ and the Tripo MCP. The licence is source-available, not open source. The skills ship in the release zip, so none were found in the repo itself.

**Use it when:** You want a rigged VRM avatar (for VTubing or 3D apps) from a single character picture.

## How it works

```mermaid
flowchart LR
  I["One full-body<br/>character image"] --> V["8 views"]
  V --> M["Tripo mesh check"]
  M --> P["Proportions"]
  P --> R["Rigging (Blender)"]
  R --> X["Expressions"]
  X --> T["Test"]
  T --> O["VRM 1.0 export"]
```

## Skills (0)

_No skills found._

## Agents (0)

_No agents found._
