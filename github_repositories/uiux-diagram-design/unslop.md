# heydamir/unslop

[https://github.com/heydamir/unslop](https://github.com/heydamir/unslop) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

Turns vibecoded, AI-looking UI into a designed interface with its own character. It finds the slop first (purple gradients, glows, emoji labels, shouty copy, uneven spacing), proposes a direction from your product, then fixes the screen pass by pass like a designer's redline review. Works on React, Vue, Svelte, Tailwind or plain HTML/CSS, and on a live site from just a URL. Can also render a before/after "story video" (needs Playwright + ffmpeg). ~25k stars, CC-BY-4.0.

**Use it when:** An existing screen you (or an agent) built looks generic and you want it fixed in place.

Install: `claude plugin install unslop --marketplace heydamir/unslop`, then `/unslop this dashboard`.

## How it works

```mermaid
flowchart LR
  In["Screen / code / URL"] --> A["Audit: find the slop"]
  A --> D["Propose a direction (you steer)"]
  D --> P["Fix passes: spacing, color, icons, copy, type, layout, details, visuals, motion"]
  P --> Out["Redesigned UI"]
  P -.-> V["Optional story video"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`unslop`](https://github.com/heydamir/unslop/blob/HEAD/skills/unslop/SKILL.md) | Turns vibecoded, AI-looking UI into a designed interface. Finds a direction from the product, then fixes spacing, color, icons, copy, type, layout, details, visuals and motion in that order; can generate a hero visual with an image tool. Use when asked to unslop, polish or redesign a screen that shows AI tells. |

## Agents (0)

_No agents found._
