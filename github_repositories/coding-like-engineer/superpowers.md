# obra/superpowers

[https://github.com/obra/superpowers](https://github.com/obra/superpowers) · list: [Coding like an engineer](README.md) · captured 2026-12-03

> Installed in your Claude Code as **superpowers**.

## What it is for

Jesse Vincent's complete development method for coding agents. It runs brainstorm, plan, subagent-driven execution, TDD, systematic debugging, code review and finishing the branch, with a meta-skill that makes the agent check for skills first.

**Use it when:** Structured feature work where you want plans written first and executed task by task.

## How it works

```mermaid
flowchart LR
  B["brainstorming"] --> W["using-git-worktrees"]
  W --> P["writing-plans"]
  P --> E["subagent-driven-development<br/>or executing-plans"]
  E --> T["test-driven-development"]
  T --> RQ["requesting-code-review"]
  RQ --> V["verification-before-completion"]
  V --> F["finishing-a-development-branch"]
  D["systematic-debugging"] -.-> E
```

## Skills (15)

| Skill | What it does / when to use |
|---|---|
| [`brainstorming`](https://github.com/obra/superpowers/blob/HEAD/skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in software or out of it (a talk, a business, a renovation). |
| [`diagnosing-superpowers`](https://github.com/obra/superpowers/blob/HEAD/skills/diagnosing-superpowers/SKILL.md) | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it took too long", "why is it so expensive", "what is… |
| [`dispatching-parallel-agents`](https://github.com/obra/superpowers/blob/HEAD/skills/dispatching-parallel-agents/SKILL.md) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| [`executing-plans`](https://github.com/obra/superpowers/blob/HEAD/skills/executing-plans/SKILL.md) | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available |
| [`finishing-a-development-branch`](https://github.com/obra/superpowers/blob/HEAD/skills/finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| [`receiving-code-review`](https://github.com/obra/superpowers/blob/HEAD/skills/receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind… |
| [`requesting-code-review`](https://github.com/obra/superpowers/blob/HEAD/skills/requesting-code-review/SKILL.md) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| [`subagent-driven-development`](https://github.com/obra/superpowers/blob/HEAD/skills/subagent-driven-development/SKILL.md) | Use when executing implementation plans with independent tasks in the current session |
| [`systematic-debugging`](https://github.com/obra/superpowers/blob/HEAD/skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| [`test-driven-development`](https://github.com/obra/superpowers/blob/HEAD/skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code |
| [`using-git-worktrees`](https://github.com/obra/superpowers/blob/HEAD/skills/using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback |
| [`using-superpowers`](https://github.com/obra/superpowers/blob/HEAD/skills/using-superpowers/SKILL.md) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions |
| [`verification-before-completion`](https://github.com/obra/superpowers/blob/HEAD/skills/verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions a… |
| [`writing-plans`](https://github.com/obra/superpowers/blob/HEAD/skills/writing-plans/SKILL.md) | Use when you have a spec or requirements for a multi-step task, before touching code |
| [`writing-skills`](https://github.com/obra/superpowers/blob/HEAD/skills/writing-skills/SKILL.md) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |

## Agents (0)

_No agents found._
