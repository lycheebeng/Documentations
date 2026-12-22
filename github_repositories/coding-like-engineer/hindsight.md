# hindsightai/hindsight

[https://github.com/hindsightai/hindsight](https://github.com/hindsightai/hindsight) · list: [Coding like an engineer](README.md) · captured 2026-12-22

## What it is for

Long-term memory for agents that aims to make them learn, not only recall: a server (self-hosted or cloud) with retain, recall and reflect operations, clients, an MCP server and integrations for coding agents. The five `.claude/skills` entries (`code-review`, `figure`, `hs-release`, `ship-it`, `triage`) are for working on the Hindsight repo itself. Copies of the same skill shipped for several bots are listed once.

**Use it when:** An agent needs to remember decisions, preferences and lessons across sessions, or you are adding memory to your own AI app.

## How it works

```mermaid
flowchart LR
  A["Agent / app"] --> R["retain"]
  R --> B["Memory bank"]
  B --> C["recall: relevant context"]
  B --> F["reflect: reason over memory"]
  C --> A
  F --> A
```

## Skills (20)

| Skill | What it does / when to use |
|---|---|
| [`code-review`](https://github.com/hindsightai/hindsight/blob/HEAD/.claude/skills/code-review/SKILL.md) | Review changed code against project standards. Checks for missing tests, dead code, type safety, lint issues, and coding conventions. Run after completing any implementation work. |
| [`figure`](https://github.com/hindsightai/hindsight/blob/HEAD/.claude/skills/figure/SKILL.md) | Draw an animated figure (boxes, arrows, moving data) as one self-contained SVG for a GitHub README, PR, issue or blog post. Use when a change or an explanation needs a diagram — how a request flows, what a background job… |
| [`hs-release`](https://github.com/hindsightai/hindsight/blob/HEAD/.claude/skills/hs-release/SKILL.md) | Cut a core Hindsight release (vX.Y.Z) and open the changelog + blog PR. Use when asked to cut/start a release, bump the version, or publish a new Hindsight version. |
| [`ship-it`](https://github.com/hindsightai/hindsight/blob/HEAD/.claude/skills/ship-it/SKILL.md) | Take a PR from review to merged — run the repo's code-review skill on it in a loop (review, fix, re-review) until nothing is left to fix, applying ALL fixes on the PR branch, wait for CI green, then squash-merge. Use whe… |
| [`triage`](https://github.com/hindsightai/hindsight/blob/HEAD/.claude/skills/triage/SKILL.md) | Triage a GitHub issue or a reported problem — check it is real and not by design (code, git history, PRs, Hindsight memory), find the code and patterns to reuse, build a proof-of-concept fix and prove it solves the probl… |
| [`hindsight-memory`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/agent-plugin/skills/hindsight-memory/SKILL.md) | Long-term memory for the agent via Hindsight. Use to recall relevant past context before answering, retain durable facts as you learn them, and reflect over accumulated memory for the "why" behind a decision. Load whenev… |
| [`hindsight-coding-agent-setup`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/coding-agents/skill/hindsight-coding-agent-setup/SKILL.md) | Install, update, configure and troubleshoot this machine's Hindsight coding-agent memory plugin (the 🧠 banner). Use when the user wants to install or upgrade it, change its settings (per-repo opt-in/out, bank names, git… |
| [`hindsight-coding-agent`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/coding-agents/skill/hindsight-coding-agent/SKILL.md) | Everyday use of this machine's Hindsight coding-agent memory — the plugin behind the 🧠 banner. Use when the user says "store/remember this in hindsight", asks what the memory or its pages are, or a memory needs correcti… |
| [`hindsight-recall`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/cursor/skills/hindsight-recall/SKILL.md) | Search long-term memory for relevant context from past coding sessions using Hindsight MCP tools |
| [`bot-handoff`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/grok-bot/skills/bot-handoff/SKILL.md) | Keep a durable record of work passed between Bots in the shared Hindsight memory bank. Use when handing work to another Bot, when picking up work another Bot started, and when a finding would help other Bots, including B… |
| [`memory-context`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/grok-bot/skills/memory-context/SKILL.md) | Load relevant long-term memory from Hindsight before starting work. Use at the start of every task or request, before planning or answering, and whenever the user mentions people, projects, decisions, preferences or anyt… |
| [`memory-reflect`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/grok-bot/skills/memory-reflect/SKILL.md) | Answer questions about history, habits and past decisions by reasoning over Hindsight memory. Use when asked what was decided about something, how something is usually done, what changed over time, or what is known about… |
| [`memory-retain`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/grok-bot/skills/memory-retain/SKILL.md) | Save what was learned to Hindsight long-term memory. Use when a task finishes, when the user states a fact, decision or preference, and when you discover something a later run or another Bot would need. |
| [`memory-setup`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/grok-bot/skills/memory-setup/SKILL.md) | Set up and check Hindsight long-term memory for this Bot. Use the first time a Bot uses Hindsight, when the user asks to connect or check memory, or whenever a Hindsight tool call fails. |
| [`routine-memory`](https://github.com/hindsightai/hindsight/blob/HEAD/hindsight-integrations/grok-bot/skills/routine-memory/SKILL.md) | Carry state between runs of a scheduled routine using Hindsight memory. Use when creating or editing a routine, to write the recall and retain steps into the routine's own instructions, and at the start and end of every… |
| [`hindsight-architect`](https://github.com/hindsightai/hindsight/blob/HEAD/skills/hindsight-architect/SKILL.md) | Expert memory architect. Understands your application, identifies where memory adds value, and produces an implementation plan with bank config, tag schema, and code. |
| [`hindsight-cloud`](https://github.com/hindsightai/hindsight/blob/HEAD/skills/hindsight-cloud/SKILL.md) | Store team knowledge, project conventions, and learnings from tasks. Use to remember what works and recall context before new tasks. Connects to Hindsight Cloud. |
| [`hindsight-docs`](https://github.com/hindsightai/hindsight/blob/HEAD/skills/hindsight-docs/SKILL.md) | Complete Hindsight documentation for AI agents. Use this to learn about Hindsight architecture, APIs, configuration, and best practices. |
| [`hindsight-local`](https://github.com/hindsightai/hindsight/blob/HEAD/skills/hindsight-local/SKILL.md) | Store user preferences, learnings from tasks, and procedure outcomes. Use to remember what works and recall context before new tasks. |
| [`hindsight-self-hosted`](https://github.com/hindsightai/hindsight/blob/HEAD/skills/hindsight-self-hosted/SKILL.md) | Store team knowledge, project conventions, and learnings from tasks. Use to remember what works and recall context before new tasks. Connects to a self-hosted Hindsight server. |

## Agents (0)

_No agents found._
