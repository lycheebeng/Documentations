# tt-a1i/archify

[https://github.com/tt-a1i/archify](https://github.com/tt-a1i/archify) · list: [UI/UX, diagrams & design](README.md) · captured 2026-12-03

## What it is for

Turns an idea, question, plan or repo into an interactive, explorable HTML visual. It has 10 diagram types, architecture diagnosis, story walkthroughs with video, and PR/MR walkthroughs. (It also includes some skills for maintaining Archify itself.)

**Use it when:** Explaining a repo or a PR visually, or mapping out a plan you want to share.

## How it works

```mermaid
flowchart LR
  In["Idea / repo / PR"] --> A["archify skill"]
  A --> T{"Type"}
  T --> AR["Architecture / data-flow"]
  T --> SQ["Sequence / lifecycle / ERD"]
  T --> TL["Timeline / tree"]
  In2["Branch diff"] --> PR["archify-pr walkthrough"]
  AR --> H["Interactive HTML"]
  SQ --> H
  TL --> H
  PR --> H
```

## Skills (6)

| Skill | What it does / when to use |
|---|---|
| [`archify-review`](https://github.com/tt-a1i/archify/blob/HEAD/.agents/skills/archify-review/SKILL.md) | Review Archify issues, PRs, or code through value, cost, and impact to support evidence-based maintenance decisions. Use for issue triage, change reviews, and code quality assessments. |
| [`archify-tuning`](https://github.com/tt-a1i/archify/blob/HEAD/.agents/skills/archify-tuning/SKILL.md) | Improve Archify diagram accuracy, visual quality and complete authoring speed with fewer repairs. Use for generation experiments or evaluating changes to layout, routing, diagnostics, authoring instructions and acceptanc… |
| [`simplify-codebase`](https://github.com/tt-a1i/archify/blob/HEAD/.agents/skills/simplify-codebase/SKILL.md) | Simplification audit or authorized codebase simplification whose stated objective is to remove accidental complexity. Use for evidence-backed deletion or consolidation of dead code, duplicate state, redundant APIs or lay… |
| [`test-value`](https://github.com/tt-a1i/archify/blob/HEAD/.agents/skills/test-value/SKILL.md) | Improve test value and feedback cost when auditing slow, flaky, redundant or brittle tests; choosing tests during implementation; or reviewing test changes before a commit or PR. Keep ordinary implementation and pre-comm… |
| [`archify-pr`](https://github.com/tt-a1i/archify/blob/HEAD/archify-pr/SKILL.md) | Explain git branch changes, diffs, and GitHub pull requests or GitLab merge requests with visual architecture, workflow, sequence, ERD, or lifecycle walkthroughs. When a pull request carries material architectural, flow,… |
| [`archify`](https://github.com/tt-a1i/archify/blob/HEAD/archify/SKILL.md) | Create validated architecture, workflow, sequence, data-flow, lifecycle/state, ERD, class, tree, timeline, and waterfall diagrams as explorable standalone HTML with dark/light themes, motion and image/SVG/WebM export. Ac… |

## Agents (0)

_No agents found._
