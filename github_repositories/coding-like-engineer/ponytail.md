# DietrichGebert/ponytail

[https://github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) · list: [Coding like an engineer](README.md) · captured 2026-12-03

> Installed in your Claude Code as **ponytail**.

## What it is for

"Lazy senior developer" mode: the smallest change that fully solves the task, with short replies. Comes with audit, review and debt-ledger skills.

**Use it when:** You want minimal diffs, no over-engineering, a whole-repo audit or a lean code review.

## How it works

```mermaid
flowchart LR
  T["Coding task"] --> P["ponytail<br/>lite / full / ultra"]
  P --> M["Smallest complete change"]
  M --> D["shortcut: comments"]
  D --> DEBT["ponytail-debt ledger"]
  R["Repo"] --> AU["ponytail-audit"]
  C["Change / PR"] --> RV["ponytail-review"]
```

## Skills (6)

| Skill | What it does / when to use |
|---|---|
| [`ponytail-audit`](https://github.com/DietrichGebert/ponytail/blob/HEAD/skills/ponytail-audit/SKILL.md) | Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code without tests, slow paths, and what to delete, merge or split. Ranked, each finding explained in plain English. One-shot report… |
| [`ponytail-debt`](https://github.com/DietrichGebert/ponytail/blob/HEAD/skills/ponytail-debt/SKILL.md) | List every `shortcut:` comment (and older `ponytail:` ones) as a debt ledger. One-shot report, changes nothing. Use for "ponytail debt", "what did ponytail defer", "list the shortcuts", /ponytail-debt. |
| [`ponytail-gain`](https://github.com/DietrichGebert/ponytail/blob/HEAD/skills/ponytail-gain/SKILL.md) | Show ponytail's measured savings (code, cost, speed) from the benchmark. One-shot display. Use for /ponytail-gain, "what does ponytail save", "ponytail impact". |
| [`ponytail-help`](https://github.com/DietrichGebert/ponytail/blob/HEAD/skills/ponytail-help/SKILL.md) | Quick reference for ponytail levels, skills and commands. One-shot display. Use for /ponytail-help, "ponytail help", "how do I use ponytail". |
| [`ponytail-review`](https://github.com/DietrichGebert/ponytail/blob/HEAD/skills/ponytail-review/SKILL.md) | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line needed. Reads the connected code, not only the diff. Each finding is ex… |
| [`ponytail`](https://github.com/DietrichGebert/ponytail/blob/HEAD/skills/ponytail/SKILL.md) | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read. Use on any coding task (writing, fixing, refactoring, reviewing, choosing dependencies) and when the… |

## Agents (0)

_No agents found._
