# thedotmack/claude-mem

[https://github.com/thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) · list: [Saving tokens & agent workflows](README.md) · captured 2026-12-03

## What it is for

A persistent memory plugin. It captures what happened in each coding session, compresses it, and injects the relevant context into future sessions so the agent does not re-learn your project. It includes search, timeline reports, handoff, standups and learn-codebase skills.

**Use it when:** You work on the same project over many sessions and keep re-explaining context.

## How it works

```mermaid
flowchart LR
  S["Session activity"] --> H["Hooks capture observations"]
  H --> C["Compress + store<br/>local DB"]
  C --> Q["mem-search / timeline-report"]
  C --> INJ["Inject relevant memory<br/>into next session"]
  INJ --> NS["New session starts informed"]
```

## Skills (36)

| Skill | What it does / when to use |
|---|---|
| [`community-sweep`](https://github.com/thedotmack/claude-mem/blob/HEAD/.claude/skills/community-sweep/SKILL.md) | Land community pull requests as the contributor and answer community issues on thedotmack/claude-mem. Takes stock of every open PR (the owner's own included, except the ones the owner marked experimental) and community i… |
| [`claude-mem-install`](https://github.com/thedotmack/claude-mem/blob/HEAD/claude-mem-cursor/skills/install/SKILL.md) | Use this when setting up claude-mem on Cursor: local or remote worker, local host-login observer or remote cmem.ai inference. |
| [`host-observer`](https://github.com/thedotmack/claude-mem/blob/HEAD/claude-mem-grok-bot/skills/host-observer/SKILL.md) | Use this when fulfilling claude-mem observer jobs on Grok Bot: reply only skip_summary or one full observation XML, never prose. |
| [`agent-cost-report`](https://github.com/thedotmack/claude-mem/blob/HEAD/cowork/skills/agent-cost-report/SKILL.md) | Believable agent cost report for any period, default the last 7 full days PT, not counting today. Measured tokens from Claude Code transcripts priced at OpenRouter list prices (ESTIMATED), measured provider spend when a… |
| [`mem-search`](https://github.com/thedotmack/claude-mem/blob/HEAD/cowork/skills/mem-search/SKILL.md) | This skill should be used when the user asks to "search memory", "what do you remember about X", "check claude-mem", "mem search", "find past observations", "what did we do last session", or wants prior-session context a… |
| [`mem-setup`](https://github.com/thedotmack/claude-mem/blob/HEAD/cowork/skills/mem-setup/SKILL.md) | This skill should be used when the user asks to "set up claude-mem", "pair claude-mem", "connect cmem", "add my cmem key", "set up cloud sync in Cowork" or in the Claude app, or provides cmem.ai Connect values (sync toke… |
| [`dashboard-chat-best-practices`](https://github.com/thedotmack/claude-mem/blob/HEAD/integrations/eve/template/.agents/skills/dashboard-chat-best-practices/SKILL.md) | Apply dashboard-grade chat UX patterns in the Eve chat template. Use when changing Next.js Cache Components/PPR behavior, static shell layout, Suspense bootstrap boundaries, theme hydration, auth display hydration, signe… |
| [`eve-chat-template-eve`](https://github.com/thedotmack/claude-mem/blob/HEAD/integrations/eve/template/.agents/skills/eve-chat-template-eve/SKILL.md) | Work safely on Eve-specific internals in the Eve chat template. Use when changing the Eve agent, withEve routes, eveChannel auth, useEveAgent, ClientSession/SessionState, persisted event logs, stream/resume behavior, con… |
| [`openclaw`](https://github.com/thedotmack/claude-mem/blob/HEAD/openclaw/SKILL.md) | — |
| [`babysit`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/babysit/SKILL.md) | Watch a pull request or review cycle until it is ready to merge. Use when asked to babysit, monitor, or keep checking PR comments, reviews, and CI until all actionable issues are resolved. |
| [`backup-setup`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/backup-setup/SKILL.md) | Set up, check, or restore local claude-mem database snapshots. Use when the user says "set up backups", "back up my memories", "backup status", or "restore my database". |
| [`build-and-release`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/build-and-release/SKILL.md) | Fully automate building and releasing a coding task. |
| [`ccs-align`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/ccs-align/SKILL.md) | Run the CCS Align seat's hourly breathing cycle — prove the local claude-mem worker is healthy, pull needle observations through search → timeline → get_observations, land them in a seat-owned middle cache via atomic gra… |
| [`childhood`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/childhood/SKILL.md) | Babysit a shipped release after merge, publication, or deployment. Verify published packages, production behavior, installed plugins, and late CI or user reports until the observation window is clean; use babysit for PR… |
| [`cloud-sync`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/cloud-sync/SKILL.md) | Set up or check claude-mem cloud sync with cmem.ai Pro. Use when the user says "set up cloud sync", "sync my memories", "cmem pro", "cloud backup", "sync status", or wants their memory database backed up or synced to the… |
| [`design-is`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/design-is/SKILL.md) | Audit a design against Dieter Rams' ten "Good design is..." principles, then hand off a /make-plan prompt for one of three outcomes — new design, refine design, or redesign. Use when the user says "audit this design", "d… |
| [`do`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/do/SKILL.md) | Execute a phased implementation plan using subagents. Use when asked to execute, run, or carry out a plan — especially one created by make-plan. |
| [`handoff`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/handoff/SKILL.md) | Generate a HANDOFF.md that captures goal, current state, files touched, failed attempts, and next steps — so a fresh Claude session can continue exactly where this one left off. Use when sessions are getting long, Claude… |
| [`how-it-works`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/how-it-works/SKILL.md) | Explain how claude-mem captures observations, when memory injection kicks in, and where data lives. Use when the user asks "how does claude-mem work?" or "what is this thing doing?". |
| [`knowledge-agent`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/knowledge-agent/SKILL.md) | Build and query AI-powered knowledge bases from claude-mem observations. Use when users want to create focused "brains" from their observation history, ask questions about past work patterns, or compile expertise on spec… |
| [`learn-codebase`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/learn-codebase/SKILL.md) | Prime a codebase by reading every source file in full. Use when starting work on a new or unfamiliar project, or when the user asks to "learn the codebase", "read the codebase", "prime", or "get up to speed". |
| [`make-plan`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/make-plan/SKILL.md) | Create a detailed, phased implementation plan with documentation discovery. Use when asked to plan a feature, task, or multi-step implementation — especially before executing with do. |
| [`mode-creator`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/mode-creator/SKILL.md) | Interactively create, install, activate, and verify custom claude-mem modes, including domain-specific observation types, concept tags, optional Telegram alerts, bot setup, worker restart, and startup-context verificatio… |
| [`oh-my-issues`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/oh-my-issues/SKILL.md) | Cluster a GitHub issue backlog by root cause into a small set of plan-master issues, redirect children with a standardized comment, and bundle architectural-fix PRs that close clusters atomically. Use when an issue track… |
| [`owner-goals`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/owner-goals/SKILL.md) | Map what the owner wants from the prompts they typed themselves (prompts an agent wrote are left out), then sort it into focus areas, asks and rules, each with dated quotes, and save them to My Work (areas as My Focus su… |
| [`pathfinder`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/pathfinder/SKILL.md) | Map a codebase into feature-grouped flowcharts, identify duplicated concerns across features, and propose a unified architecture. Use when asked to "find the ideal path," unify duplicated systems, or audit architecture b… |
| [`release`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/release/SKILL.md) | Fully automate a release with version-bump and childhood. |
| [`request-progress`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/request-progress/SKILL.md) | Group recent conversations into overall requests, review each one's progress from memory, sort each into one of the owner's focus areas and group each area's requests into sub focuses, and write the build story, so My Wo… |
| [`screenpipe`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/screenpipe/SKILL.md) | Search screen and audio history recorded by Screenpipe and optionally save selected context into claude-mem. Use when the user asks to recall desktop activity, a meeting, or something seen in another app through Screenpi… |
| [`smart-explore`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/smart-explore/SKILL.md) | Token-optimized structural code search using tree-sitter AST parsing. Use instead of reading full files when you need to understand code structure, find functions, or explore a codebase efficiently. |
| [`standup`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/standup/SKILL.md) | Facilitate a read-only standup across git worktrees, branches, or PRs to compare changes and produce one consolidation plan. |
| [`timeline-report`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/timeline-report/SKILL.md) | Generate a "Journey Into [Project]" narrative report analyzing a project's entire development history from claude-mem's timeline. Use when asked for a timeline report, project history analysis, development journey, or fu… |
| [`version-bump`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/version-bump/SKILL.md) | Maintainer release workflow for the thedotmack/claude-mem repository only. Handles version increments across package.json, marketplace.json, plugin.json manifests, build verification, git tagging, GitHub releases, and ch… |
| [`weekly-digests`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/weekly-digests/SKILL.md) | Generate a serial week-by-week narrative digest of a project's full claude-mem timeline. Splits the timeline into per-ISO-week files, then runs one consecutive subagent per week — each receiving the prior week's carry-fo… |
| [`what-the`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/what-the/SKILL.md) | What the? Use when the user wants a plain-English breakdown of something technical — the who, what, where, why, and when. |
| [`wowerpoint`](https://github.com/thedotmack/claude-mem/blob/HEAD/plugin/skills/wowerpoint/SKILL.md) | Turn one document into a kawaii NotebookLM slide deck. Use for "wowerpoint this", "make a deck about <file>", "turn this report into slides", or any request to render a single document as shareable narrative slides. |

## Agents (0)

_No agents found._

## Slash commands (1)

`/anti-pattern-czar`
