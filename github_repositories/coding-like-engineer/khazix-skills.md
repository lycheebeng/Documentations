# KKKKhazix/khazix-skills

[https://github.com/KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) · list: [Coding like an engineer](README.md) · captured 2026-12-19

## What it is for

A Claude Code plugin of seven skills by the Chinese AI writer Khazix (数字生命卡兹克). It covers asking other local AI CLIs for a second opinion, turning a one-line idea into a /goal brief an agent can run alone, tidying docs and agent memory after work, deep product/company research, Chinese AI news, long-form WeChat writing and a read-only disk-space report. The skill descriptions are in Chinese.

**Use it when:** You want a second opinion from another model, a self-contained /goal brief, or a clean-up pass that brings CLAUDE.md, docs and memory back in line with the code.

## How it works

```mermaid
flowchart LR
  I["One-line idea"] --> L["leader"]
  L --> G["/goal brief:<br/>done-state, evidence, boundaries"]
  G --> W["Agent works"]
  W --> C["agent-cast:<br/>Codex / Gemini / other CLI review"]
  C --> W
  W --> N["neat-freak:<br/>sync docs, CLAUDE.md, memory"]
```

## Skills (7)

| Skill | What it does / when to use |
|---|---|
| [`agent-cast`](https://github.com/KKKKhazix/khazix-skills/blob/HEAD/agent-cast/SKILL.md) | Lets your current coding agent call other AI CLIs installed on the machine (Claude, Codex, Gemini/Antigravity or any ACP tool) for an independent plan, a review, delegated work in an isolated copy, or a second opinion. Ne… |
| [`aihot`](https://github.com/KKKKhazix/khazix-skills/blob/HEAD/aihot/SKILL.md) | Live Chinese AI news from AIHOT (aihot.news): daily and weekly reports, the hottest events, search, and Codex/Claude quota resets. No API key needed. |
| [`hv-analysis`](https://github.com/KKKKhazix/khazix-skills/blob/HEAD/hv-analysis/SKILL.md) | "Horizontal-vertical" deep research on a product, company, concept, technology or person: a causal history from birth to today plus a side-by-side comparison with current competitors. Needs web access; default output i… |
| [`khazix-writer`](https://github.com/KKKKhazix/khazix-skills/blob/HEAD/khazix-writer/SKILL.md) | Writes long-form WeChat Official Account articles in Khazix's voice: drafting, continuing an article, or turning material into a long piece. Not for short posts or research. |
| [`leader`](https://github.com/KKKKhazix/khazix-skills/blob/HEAD/leader/SKILL.md) | Turns a one-line idea into a goal brief an AI agent can run to the end on its own, ready for /goal: purpose, done-state, evidence, anti-cheat checks, boundaries, trade-offs and unknowns. Asks at most 5 questions. |
| [`neat-freak`](https://github.com/KKKKhazix/khazix-skills/blob/HEAD/neat-freak/SKILL.md) | End-of-work knowledge clean-up (/neat): brings project docs, CLAUDE.md/AGENTS.md rule files, agent memory and leftover temp files in line with the actual code, and audits whether the rules are being followed. |
| [`storage-analyzer`](https://github.com/KKKKhazix/khazix-skills/blob/HEAD/storage-analyzer/SKILL.md) | Read-only disk-usage scan for macOS, Windows or Linux. Finds the biggest space users and sorts each into green (safe to clean), yellow (needs a human) or red (keep), as an interactive HTML report with confirmed one-click… |

## Agents (0)

_No agents found._
