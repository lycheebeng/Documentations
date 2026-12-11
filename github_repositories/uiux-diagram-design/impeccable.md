# pbakaus/impeccable

[https://github.com/pbakaus/impeccable](https://github.com/pbakaus/impeccable) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

A design vocabulary for coding agents. One skill with verbs such as `polish`, `bolder`, `critique` and `audit` steers frontend work and catches AI slop. Helper agents review finish and motion, produce assets, and write DESIGN.md.

**Use it when:** Improving or critiquing an existing frontend; giving design direction in words.

## How it works

```mermaid
flowchart LR
  I["/impeccable init"] --> D["Direction contract"]
  D --> B["Build / redesign"]
  B --> V{"Verbs"}
  V --> P["polish / bolder / simplify"]
  V --> C["critique / audit"]
  C --> FR["finish-reviewer +<br/>motion-reviewer agents"]
  FR --> DOC["documenter -> DESIGN.md"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`impeccable`](https://github.com/pbakaus/impeccable/blob/HEAD/.pi/skills/impeccable/SKILL.md) | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboards, product UI, components, forms, setti… |

## Agents (5)

| Agent | What it does / when to use |
|---|---|
| [`impeccable-asset-producer`](https://github.com/pbakaus/impeccable/blob/HEAD/.grok/agents/impeccable-asset-producer.md) | Produces clean reusable raster assets from approved Impeccable mock references without redesigning the direction. |
| [`impeccable-documenter`](https://github.com/pbakaus/impeccable/blob/HEAD/.grok/agents/impeccable-documenter.md) | Records DESIGN.md and its sidecar from a finished Impeccable build, deriving the design system from the shipped artifact rather than from intentions. |
| [`impeccable-finish-reviewer`](https://github.com/pbakaus/impeccable/blob/HEAD/.grok/agents/impeccable-finish-reviewer.md) | Reviews a finished Impeccable build against its direction contract, the approved comp, and the chosen world's quality bar, returning an ordered list of material fixes. |
| [`impeccable-manual-edit-applier`](https://github.com/pbakaus/impeccable/blob/HEAD/.grok/agents/impeccable-manual-edit-applier.md) | Applies leased Impeccable live manual copy-edit batches to source and returns canonical Apply results. |
| [`impeccable-motion-reviewer`](https://github.com/pbakaus/impeccable/blob/HEAD/.grok/agents/impeccable-motion-reviewer.md) | Reviews captured Impeccable motion for continuity, timing, craft, and reduced-motion behavior, returning evidence-cited material fixes. |

## Slash commands (1)

`/impeccable`
