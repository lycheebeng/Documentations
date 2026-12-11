# nextlevelbuilder/ui-ux-pro-max-skill

[https://github.com/nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

A searchable design-intelligence database: styles, palettes, font pairings and UX rules for many stacks. Its Design System Generator derives a design system from your project's requirements. Extra skills cover brand, banners, slides, shadcn/Tailwind styling, plus a design-review agent.

**Use it when:** Choosing a style, palette or fonts for a new UI, or reviewing a page against UX rules.

## How it works

```mermaid
flowchart LR
  R["Project requirements"] --> G["Design System Generator"]
  DB["Style / color / font /<br/>UX rule database"] --> G
  G --> T["Tokens + components"]
  T --> UI["ui-styling<br/>shadcn + Tailwind"]
  UI --> DR["design-review agent"]
```

## Skills (7)

| Skill | What it does / when to use |
|---|---|
| [`banner-design`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/banner-design/SKILL.md) | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or supplied visuals. Actions: design, create, generate banner. Platforms: Facebook,… |
| [`brand`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/brand/SKILL.md) | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing assets, brand compliance, style guides. |
| [`design-system`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/design-system/SKILL.md) | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales, component specs, strategic slide creation. Use for design t… |
| [`design`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/design/SKILL.md) | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, MuAPI, or UberLLM AI), corporate identity program (50 deliverables, CIP mockups), HTML presentations… |
| [`slides`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/slides/SKILL.md) | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| [`ui-styling`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/ui-styling/SKILL.md) | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual designs. Use when building user interfaces, implementing… |
| [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/.claude/skills/ui-ux-pro-max/SKILL.md) | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components, design systems, accessibility, interaction, respon… |

## Agents (1)

| Agent | What it does / when to use |
|---|---|
| [`design-review`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/HEAD/stack/.claude/agents/design-review.md) | Expert design reviewer for web UI. Use PROACTIVELY after any front-end change and before calling UI work complete, or when the user asks to review/audit a page, screen, or PR for visual quality, responsiveness, or access… |

## Slash commands (2)

`/design-plan`, `/design-review`
