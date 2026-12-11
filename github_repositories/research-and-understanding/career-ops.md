# career-ops-hq/career-ops

[https://github.com/career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) · list: [Research & understanding](README.md) · captured 2026-12-03

## What it is for

An open-source AI job-search agent. You paste a job ad; it checks whether the posting is still open, scores the fit, tailors your CV and drafts answers, and you press send. Plugins pull leads from Apify, Gmail and Notion, and there is an H-1B sponsor check. (Its agents are for maintaining the repo.)

**Use it when:** Evaluating many job postings with research on each company; job hunting with visa sponsorship needs.

## How it works

```mermaid
flowchart LR
  J["Job ad / lead source<br/>Apify, Gmail"] --> CK["Still open? Fits you?"]
  CK --> SC["Score + research company"]
  SC --> CV["Tailor CV + draft answers"]
  CV --> YOU["You review + send"]
  SC --> TR["Tracker -> Notion"]
  H1B["h1b-sponsor check"] -.-> SC
```

## Skills (5)

| Skill | What it does / when to use |
|---|---|
| [`career-ops`](https://github.com/career-ops-hq/career-ops/blob/HEAD/.grok/skills/career-ops/SKILL.md) | — |
| [`career-ops-plugin-apify`](https://github.com/career-ops-hq/career-ops/blob/HEAD/plugins/apify/skill.md) | How to scan a job source through an Apify actor as a keyed provider. |
| [`career-ops-plugin-gmail`](https://github.com/career-ops-hq/career-ops/blob/HEAD/plugins/gmail/skill.md) | How to pull job leads from a Gmail label into the career-ops pipeline. |
| [`h1b-sponsor`](https://github.com/career-ops-hq/career-ops/blob/HEAD/plugins/h1b-sponsor/skill.md) | — |
| [`career-ops-plugin-notion`](https://github.com/career-ops-hq/career-ops/blob/HEAD/plugins/notion/skill.md) | How to mirror the career-ops tracker to a Notion database and read records back as job leads. |

## Agents (6)

| Agent | What it does / when to use |
|---|---|
| [`address-review`](https://github.com/career-ops-hq/career-ops/blob/HEAD/.github/agents/address-review.agent.md) | Resolve the open CodeRabbit review comments on a pull request that lives on a branch of this repository. Pushes fix commits to that branch, resolves only what it actually fixed, and reports what it left alone. Never adds… |
| [`adopt-pr`](https://github.com/career-ops-hq/career-ops/blob/HEAD/.github/agents/adopt-pr.agent.md) | Adopt an abandoned pull request from an `adoptable` issue. Carries the original commits with their authorship, resolves conflicts, runs the suite, opens one pull request crediting the original author. At most 3 adoption… |
| [`docs-drift`](https://github.com/career-ops-hq/career-ops/blob/HEAD/.github/agents/docs-drift.agent.md) | Find documentation that no longer matches the code after recent changes. Read-only report, no edits, no pull request. |
| [`i18n-sync`](https://github.com/career-ops-hq/career-ops/blob/HEAD/.github/agents/i18n-sync.agent.md) | Re-synchronize one localized mode file with its canonical English version. Structure and untranslated blocks only. Opens a pull request. |
| [`pr-brief`](https://github.com/career-ops-hq/career-ops/blob/HEAD/.github/agents/pr-brief.agent.md) | Read a pull request and write a short brief for a reviewer. Read-only. Never modifies the pull request, never comments. |
| [`repro`](https://github.com/career-ops-hq/career-ops/blob/HEAD/.github/agents/repro.agent.md) | Reproduce a reported bug in a clean environment and report evidence. Never fixes, never opens a pull request, never comments. |

## Slash commands (3)

`/career-ops-interview-intel`, `/career-ops-interview-prep`, `/career-ops`
