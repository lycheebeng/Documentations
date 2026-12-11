# danyuchn/first-principles-skill

[https://github.com/danyuchn/first-principles-skill](https://github.com/danyuchn/first-principles-skill) · list: [Coding like an engineer](README.md) · captured 2026-12-09

## What it is for

A first-principles thinking skill (a fork of tt-a1i/first-principles-skill) that adds a Phase 0, "Delete First": before solving a problem, ask whether it should be done at all. Then it runs Problem Essence → Challenge Assumptions → Ground Truths → Reason Upward → Validate. Triggers on `/first-principles`, "first principles", 第一性原理, 這件事該不該做.

**Use it when:** A decision or design feels driven by convention or habit and you want to check if it is needed at all before building it.

## How it works

```mermaid
flowchart LR
  Q["Problem / decision"] --> D["0. Delete first: should it exist?"]
  D -->|no| X["Drop it"]
  D -->|yes| E["1. Problem essence"]
  E --> A["2. Challenge assumptions"]
  A --> G["3. Ground truths"]
  G --> U["4. Reason upward"]
  U --> V["5. Validate"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`first-principles-skill`](https://github.com/danyuchn/first-principles-skill/blob/HEAD/SKILL.md) | First-principles decomposition: ask whether the requirement should exist, strip to ground truths, rebuild the minimal solution. Triggers: 第一性原理, first principles, 這件事該不該做. |

## Agents (0)

_No agents found._
