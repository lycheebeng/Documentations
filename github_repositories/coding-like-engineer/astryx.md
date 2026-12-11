# meta/astryx

[https://github.com/meta/astryx](https://github.com/meta/astryx) · list: [Coding like an engineer](README.md) · captured 2026-12-03

## What it is for

Meta's open-source design system: 150+ accessible React 19 + StyleX components, theming, dark mode, templates and a CLI. Its skill teaches the agent to use the `astryx` command when building UI.

**Use it when:** You are building a React UI and want a consistent, accessible component system the agent can drive.

## How it works

```mermaid
flowchart LR
  A["Agent building UI"] --> S["astryx skill"]
  S --> CLI["astryx CLI<br/>find components, docs"]
  CLI --> C["150+ React components"]
  C --> T["Theme tokens + dark mode"]
  T --> UI["Consistent accessible UI"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`astryx`](https://github.com/meta/astryx/blob/HEAD/plugins/astryx/skills/astryx/SKILL.md) | Astryx, a design system and UI library, is available on this computer through the astryx command; use it when building or changing UI, choosing components, layout, styling or theming, working with a design system, or in… |

## Agents (0)

_No agents found._

## Slash commands (2)

`/create-component`, `/create-theme`
