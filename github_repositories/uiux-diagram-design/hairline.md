# lucasmarkes/hairline

[https://github.com/lucasmarkes/hairline](https://github.com/lucasmarkes/hairline) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

A library of thirty-three isometric line figures that react to the pointer (a tray of cards, a field of pillars, an exploded app window, a dot matrix, a conveyor belt, a turntable, a keyboard, a phone in layers...). Zero dependencies, ESM, React 18+ optional; also installs via shadcn and works in plain DOM / Svelte. An `intensity` option tunes each gesture. Two skills let an agent draw new figures or convert your SVGs. Live demo: hairline.lucasmarkes.com. ~4.3k stars, MIT.

**Use it when:** A landing page or hero needs a tasteful interactive illustration instead of a stock image or gradient blob.

Install: `npm i @lucasmarkes/hairline` (or `npx shadcn@latest add https://hairline.lucasmarkes.com/r/hairline.json`).

## How it works

```mermaid
flowchart LR
  Lib["@lucasmarkes/hairline (33 figures)"] --> R["React: <Terrain />"]
  Lib --> V["Vanilla: terrain(el, opts)"]
  Idea["Idea"] --> C["hairline-create skill"] --> H["New figure as one HTML file"]
  Svg["Your SVG icon/logo"] --> A["hairline-adopt skill"] --> F["Isometric figure with a pointer gesture"]
```

## Skills (2)

| Skill | What it does / when to use |
|---|---|
| [`hairline-create`](https://github.com/lucasmarkes/hairline/blob/HEAD/skills/hairline-create/SKILL.md) | Draws one new isometric line figure that answers the pointer, in Hairline's style and engine, handed over as a single self-contained HTML file. Use for `/hairline-create [idea]`. |
| [`hairline-adopt`](https://github.com/lucasmarkes/hairline/blob/HEAD/skills/hairline-adopt/SKILL.md) | Rebuilds an existing SVG (icon, logo, illustration) as an isometric Hairline figure with a pointer gesture. Use for `/hairline-adopt <file.svg> [what the pointer does]`. |

## Agents (0)

_No agents found._
