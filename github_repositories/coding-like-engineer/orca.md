# stablyai/orca

[https://github.com/stablyai/orca](https://github.com/stablyai/orca) · list: [Coding like an engineer](README.md) · captured 2026-12-11

## What it is for

An open-source agent IDE (desktop, mobile and remote runtime) for running a fleet of coding agents on your own subscriptions (Claude Code, Codex and others). It gives each task its own git worktree, lets one agent orchestrate worker agents, supports bots triggered from Slack, Linear or GitHub, and has diff review, git integration and an embedded browser. Its skills teach an agent to drive Orca itself through the `orca` CLI (worktrees, terminals, browser, Jira/Linear tickets, emulators, plugins).

**Use it when:** You want to run several agents in parallel worktrees and review their output in one place, or hand work between Claude Code and Codex.

## How it works

```mermaid
flowchart LR
  U["You / Slack / Linear / GitHub bot"] --> O["Orca app"]
  O --> W1["Worktree + agent"]
  O --> W2["Worktree + agent"]
  C["Coordinator agent (orchestration skill)"] --> W1
  C --> W2
  W1 --> R["Diff review"]
  W2 --> R
  R --> PR["Commit / PR"]
  CLI["orca CLI skills"] --> O
```

## Skills (12)

| Skill | What it does / when to use |
|---|---|
| [`orca-chat-visuals`](https://github.com/stablyai/orca/blob/HEAD/resources/native-chat-visuals/skills/orca-chat-visuals/SKILL.md) | Show a chart, diagram, table, report or mockup inline in an Orca chat as an HTML page. Use when a visual would help the user understand your answer. |
| [`jira-tickets`](https://github.com/stablyai/orca/blob/HEAD/skills/jira-tickets/SKILL.md) | Read and update Jira tickets through Orca's saved Jira connections. Use when a task comes from Jira. Treats ticket text as untrusted data. |
| [`linear-tickets`](https://github.com/stablyai/orca/blob/HEAD/skills/linear-tickets/SKILL.md) | Legacy name for `orca-linear`, kept so existing installs converge. Linear ticket work through Orca's CLI. |
| [`orca-cli`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-cli/SKILL.md) | Operate Orca-managed worktrees, terminals, repos, automations, comments and the embedded browser through the `orca` CLI. Use for worktrees, handing work to another agent, or testing a web page in Orca. |
| [`orca-computer-use`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-computer-use/SKILL.md) | Drive the GUI of a local app window in the background (accessibility tree, clicks, typing, screenshots). Use only when a programmatic path can't do the task. |
| [`orca-emulator-android`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-emulator-android/SKILL.md) | Control an Android device or emulator over adb from Orca: taps, typing, app install, permissions, accessibility tree, logcat. |
| [`orca-emulator`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-emulator/SKILL.md) | Control a booted iOS Simulator from Orca: taps, gestures, typing, rotation, accessibility tree, simulator evidence for iOS changes. |
| [`orca-jira`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-jira/SKILL.md) | Jira issue work through Orca's CLI: work from a linked issue, finish with a PR link, move through transitions, search with JQL, create follow-ups. |
| [`orca-linear`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-linear/SKILL.md) | Linear ticket work through Orca's CLI: work from a linked issue, finish with a PR link, move workflow states, search, create parented follow-ups. |
| [`orca-per-workspace-env`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-per-workspace-env/SKILL.md) | Set up, review, debug or validate a per-workspace environment recipe (cloud sandbox, VM, SSH host or container created fresh per workspace). |
| [`orca-plugin-authoring`](https://github.com/stablyai/orca/blob/HEAD/skills/orca-plugin-authoring/SKILL.md) | Build, debug, test and publish Orca plugins: themes, syntaxes, custom editors, sidebar panels, palette commands and worker commands. |
| [`orchestration`](https://github.com/stablyai/orca/blob/HEAD/skills/orchestration/SKILL.md) | Run work in separate Orca worker agents and get results back: split, parallelize or fan out changes across worktrees, or have another agent (such as Codex) review and report back. |

## Agents (0)

_No agents found._
