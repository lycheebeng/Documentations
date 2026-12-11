# JuliusBrussee/caveman

[https://github.com/JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) · list: [Saving tokens & agent workflows](README.md) · captured 2026-12-03

## What it is for

"Why many token when few do trick." Makes the agent say less and read less while keeping code exact, at intensity levels caveman, ultracave and megacave. Extras cover compressing memory files, terse commits and reviews, token stats, and a cavecrew of investigator, builder and reviewer subagents.

**Use it when:** Long sessions where verbose replies burn your budget; compressing CLAUDE.md or other memory files.

## How it works

```mermaid
flowchart LR
  T["Task"] --> L{"Level"}
  L --> C1["caveman"]
  L --> C2["ultracave"]
  L --> C3["megacave"]
  C1 --> O["Short output, exact code"]
  CC["cavecrew"] --> I["investigator"] --> B["builder"] --> R["reviewer"]
  CP["caveman-compress"] --> MEM["Smaller memory files"]
  ST["caveman-stats"] --> SV["Tokens saved"]
```

## Skills (22)

| Skill | What it does / when to use |
|---|---|
| [`cavecrew`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/cavecrew/SKILL.md) | When to delegate to `cavecrew-investigator` (locate code), `cavecrew-builder` (1-2 file edit) or `cavecrew-reviewer` (diff review) instead of working inline or using `Explore`. Their output is compressed, so main context… |
| [`caveman-commit`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-commit/SKILL.md) | Write a Conventional Commits message compressed to intent only. Use for "write a commit", "commit message", /commit or /caveman-commit. |
| [`caveman-compress`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-compress/SKILL.md) | Compress a memory file such as CLAUDE.md or a todo list into caveman format to save input tokens, keeping a readable backup. Sends the file's text to the configured model provider. Trigger: /caveman-compress. |
| [`caveman-discover`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-discover/SKILL.md) | Find and label every LLM workflow in the repository so Caveman Cloud groups spend by workflow instead of one bucket. Use for "discover workflows" or breaking LLM spend down by workflow. |
| [`caveman-evidence-review`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-evidence-review/SKILL.md) | Read-only review of Caveman Cloud evidence: cost, Cave Score, workflows, traces, latency, errors, routing, savings. Use when asked what Caveman found or where LLM spend goes. |
| [`caveman-explore`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-explore/SKILL.md) | Read-only repository explorer for cold-start orientation, broad cross-file localization, or when a direct search failed. Skip it when the exact file or symbol is already named. Returns path:line citations only; its reads… |
| [`caveman-help`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-help/SKILL.md) | Quick-reference card for the three caveman skills and their commands. Trigger: /caveman-help or "caveman help". |
| [`caveman-learn`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-learn/SKILL.md) | Act on a Caveman learn report - review the ranked token sinks, apply cost-lowering fixes with per-edit consent, and report what those fixes returned. Use when asked to lower an agent's token cost, what caveman has saved,… |
| [`caveman-manage`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-manage/SKILL.md) | Inspect Caveman Cloud's experiment lifecycle and block unsafe execution. Use when asked to start, approve, cancel, promote or roll back a Caveman experiment. |
| [`caveman-optimize`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-optimize/SKILL.md) | Turn a Caveman optimization observation into an operator-chosen candidate with a paired baseline evaluation. Use when asked to inspect or evaluate a Caveman optimization report. Needs explicit approval. |
| [`caveman-review`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-review/SKILL.md) | Compressed code review - one line per finding with location, problem and fix. Use for /caveman-review, "review this PR", or "review the diff". |
| [`caveman-setup`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-setup/SKILL.md) | Wire a repository through the Caveman Cloud gateway so every LLM request is measured, with no behavior change. Use for "set up caveman" or adding LLM spend observability. |
| [`caveman-stats`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman-stats/SKILL.md) | Show recorded output and cache-read token usage and mode attribution for the current Claude Code session, or locate the host's native usage report. Trigger: /caveman-stats. |
| [`caveman`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/caveman/SKILL.md) | Terse caveman voice: answer first, fluff gone, every technical fact kept. Use for /caveman, "caveman mode", "talk like caveman", "be brief", "less tokens". Stays on until "stop caveman" or "normal mode". |
| [`investigate-first`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/investigate-first/SKILL.md) | Diagnose ambiguous failures before editing. Use for unknown causes, intermittent behavior, performance regressions, or investigations needing evidence-ranked hypotheses. |
| [`lean-build`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/lean-build/SKILL.md) | Build feature work with high overbuilding risk. Use for new behavior, product slices, or integrations where repository reuse, strict scope, and an explicit stop condition matter. |
| [`megacave`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/megacave/SKILL.md) | Caveman in Classical Chinese: 文言文 register, far fewer characters, technical terms verbatim. Invoke only with /megacave or /caveman wenyan. Stays on until "stop caveman" or "normal mode". |
| [`migration`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/migration/SKILL.md) | Implement reversible compatibility-safe transitions. Use for schema, data, API, protocol, configuration, or dependency migrations requiring rollback and preservation proof. |
| [`safe-refactor`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/safe-refactor/SKILL.md) | Restructure code while preserving behavior. Use for extraction, consolidation, ownership moves, or cleanup where verification must bracket structural edits. |
| [`surgical-patch`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/surgical-patch/SKILL.md) | Fix bugs and small behavior changes at the narrowest responsible layer. Use when regression proof, preserved surrounding behavior, and task-relevant tests matter. |
| [`ultracave`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/ultracave/SKILL.md) | Caveman at maximum compression: fragments, one word when one word is enough, each fact once. Invoke only with /ultracave or /caveman ultra. Stays on until "stop caveman" or "normal mode". |
| [`verify-and-stop`](https://github.com/JuliusBrussee/caveman/blob/HEAD/skills/verify-and-stop/SKILL.md) | Prove existing work meets acceptance conditions without expanding scope. Use for validation-only tasks, completion checks, focused gate runs, and last-mile proof. |

## Agents (3)

| Agent | What it does / when to use |
|---|---|
| [`cavecrew-builder`](https://github.com/JuliusBrussee/caveman/blob/HEAD/agents/cavecrew-builder.md) | Surgical 1-2 file edit. Typo fixes, single-function rewrites, mechanical renames, comment removal, format-preserving tweaks. Hard refuses 3+ file scope. Returns caveman diff receipt. Use when scope is bounded and obvious… |
| [`cavecrew-investigator`](https://github.com/JuliusBrussee/caveman/blob/HEAD/agents/cavecrew-investigator.md) | Read-only code locator. Returns file:line table for "where is X defined", "what calls Y", "list all uses of Z", "map this directory". Output is caveman-compressed, one row per hit, to keep main-thread context small. Refu… |
| [`cavecrew-reviewer`](https://github.com/JuliusBrussee/caveman/blob/HEAD/agents/cavecrew-reviewer.md) | Diff/branch/file reviewer. One line per finding, severity-tagged, no praise, no scope creep. Output format `path:line: <emoji> <severity>: <problem>. <fix>.` Use for "review this PR", "review my diff", "audit this file".… |

## Slash commands (9)

`/caveman-init`, `/caveman-commit`, `/caveman-compress`, `/caveman-help`, `/caveman-review`, `/caveman-stats`, `/caveman`, `/megacave`, `/ultracave`
