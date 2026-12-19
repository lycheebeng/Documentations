# MiniMax-AI/minimax-code

[https://github.com/MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

MiniMax's open-source agentic coding harness, `mcode` (MIT). It has a TUI, headless `mcode exec`, TypeScript and Python SDKs, an ACP server, "Bunny" multi-workline coordination (preview), programmatic tool calling through a QuickJS `run_code` tool, bring-your-own-key for OpenAI/Anthropic/Gemini-style APIs, explore/worker/verifier subagents and `/btw`, `/goal` and `/review` commands. Its tech report claims Claude Code-level quality with 57% fewer tokens. It ships built-in skills for office files, deep research, website deploys, computer use and 23 Feishu/Lark tools; five skills only help maintain the repo itself.

**Use it when:** You want an open-source alternative coding harness, especially to run cheaper models, script it headless, or work with Feishu/Lark.

## How it works

```mermaid
flowchart LR
  U["You: TUI / mcode exec /<br/>SDK / ACP client"] --> H["mcode harness<br/>any model, BYOK"]
  H --> SK["Built-in skills<br/>docs, research, deploy, Lark"]
  H --> RC["run_code (QuickJS)<br/>batched tool calls"]
  H --> SA["Subagents:<br/>explore, worker, verifier"]
  H --> B["Bunny coordinator<br/>parallel worklines"]
  SA --> H
  B --> H
```

## Skills (49)

| Skill | What it does / when to use |
|---|---|
| [`cli-guide`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/.agents/skills/cli-guide/SKILL.md) | Navigate and change the MiniMax Code command tree, interactive TUI, headless exec, ACP adapters, or their in-process runtime connection. Use when implementing or debugging CLI behavior in this repository. |
| [`cross-layer-drift-sweep`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/.agents/skills/cross-layer-drift-sweep/SKILL.md) | Check completed cross-layer changes for stale fields, defaults, types, contracts or wording across storage, runtime, adapters, TUI and documentation. Use after a rename or contract change with downstream consumers. |
| [`retro`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/.agents/skills/retro/SKILL.md) | Extract evidence-backed lessons from a completed development session and propose focused improvements to repository guidance. Use when the user asks for a retrospective or to capture reusable lessons. |
| [`testing-workflow`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/.agents/skills/testing-workflow/SKILL.md) | Select and report verification for MiniMax Code changes using the repository's declared test suites and CI gates. Use when validating code, skills, documentation, build tooling or source-distribution… |
| [`verify-all-runtime-sinks`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/.agents/skills/verify-all-runtime-sinks/SKILL.md) | Verify that runtime-affecting schema, prompt, identity, adapter, cache or rename changes reach every affected consumer. Use before declaring runtime validation complete when alternate entry points or… |
| [`control-in-app-browser`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime-v2/assets/agents/mavis/skills/control-in-app-browser/SKILL.md) | Control the current chat's session-scoped Browser provider, the default browser for web pages in this app, for opening, navigating, inspecting visible or interactive… |
| [`minimax-code-product`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime-v2/assets/agents/mavis/skills/minimax-code-product/SKILL.md) | Route questions about the MiniMax Code or Mavis product itself: product identity and ownership; Desktop/Electron, Web/H5, CLI/TUI surfaces; inst… |
| [`bunny-task`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime-v2/assets/skills/bunny-task/SKILL.md) | The coordinator's own task spaces and task model: list, read, create and update a space, read and write its context.md brief, and list or set the model tasks run… |
| [`code-review`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/code-review/SKILL.md) | Review code changes (behind the `/review` command). |
| [`cu-desktop`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/cu-desktop/SKILL.md) | Computer Use desktop operation guide. Auto-injected when CU mode is enabled. |
| [`deep-research`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/deep-research/SKILL.md) | Use for complex, open-ended Deep Research tasks that require external information verification, such as market/industry analysis and technical… |
| [`deploy-website`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/deploy-website/SKILL.md) | Deploy a website the agent built so it is reachable online. |
| [`docx`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/docx/SKILL.md) | Read, create and edit Word .docx documents. |
| [`edit-deployed-website`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/edit-deployed-website/SKILL.md) | Change a website that was already deployed with deploy-website. |
| [`init`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/init/SKILL.md) | Bootstrap a coding project for AI agents — generate the root `AGENTS.md` (per agents.md spec, consumed by OpenCode/Codex/Cursor/Aider/Devin/Gemini CLI/…). |
| [`lark-tools`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/SKILL.md) | Feishu/Lark full-capability access via the official `lark-cli` (terminal) plus native local-runtime Feishu channel binding/status. Entry point for the lark-* skills below. |
| [`lark-approval`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-approval/SKILL.md) | Feishu approval API: approval instances and approval tasks. |
| [`lark-attendance`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-attendance/SKILL.md) | Feishu attendance: query your own check-in records. |
| [`lark-base`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-base/SKILL.md) | Feishu Base (multi-dimensional tables): read and edit tables and records. |
| [`lark-calendar`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-calendar/SKILL.md) | Feishu calendar: full management of calendars and events (meetings). |
| [`lark-contact`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-contact/SKILL.md) | Feishu contacts: org structure, people info and employee search. |
| [`lark-doc`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-doc/SKILL.md) | Feishu docs: create and edit documents, including from Markdown. |
| [`lark-drive`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-drive/SKILL.md) | Feishu Drive: manage files and folders, upload and download. |
| [`lark-event`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-event/SKILL.md) | Feishu event subscription: listen to events (messages, contacts, …) in real time over a WebSocket connection. |
| [`lark-im`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-im/SKILL.md) | Feishu messaging: send and reply to messages, search chats and manage group chats. |
| [`lark-mail`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-mail/SKILL.md) | Feishu Mail: read and send email. |
| [`lark-minutes`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-minutes/SKILL.md) | Feishu Minutes: list and query meeting recordings and transcripts. |
| [`lark-openapi-explorer`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-openapi-explorer/SKILL.md) | Find native Feishu/Lark OpenAPI endpoints in the official docs that the CLI does not wrap yet. |
| [`lark-shared`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-shared/SKILL.md) | Shared setup and conventions (auth, identity) used by the other lark-* skills. |
| [`lark-sheets`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-sheets/SKILL.md) | Feishu Sheets: create spreadsheets, write headers and data, and edit them. |
| [`lark-skill-maker`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-skill-maker/SKILL.md) | Create a custom lark-cli skill that wraps Feishu API calls into a reusable skill. |
| [`lark-slides`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-slides/SKILL.md) | Feishu Slides: read and manage presentation pages as XML. |
| [`lark-task`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-task/SKILL.md) | Feishu Tasks: create to-dos, view and update tasks and task lists. |
| [`lark-vc`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-vc/SKILL.md) | Feishu video meetings: query meeting records and their outputs (summaries, to-dos). |
| [`lark-whiteboard-cli`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-whiteboard-cli/SKILL.md) | Draw architecture diagrams, flowcharts, mind maps and timelines on a Feishu whiteboard. |
| [`lark-whiteboard`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-whiteboard/SKILL.md) | Query and edit whiteboards inside Feishu docs, including exporting them as preview images. |
| [`lark-wiki`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-wiki/SKILL.md) | Feishu Wiki: manage knowledge spaces, members and document nodes. |
| [`lark-workflow-meeting-summary`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-workflow-meeting-summary/SKILL.md) | Workflow: collect the meeting minutes in a time range and produce a structured summary report. |
| [`lark-workflow-standup-report`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/lark-tools/cli-skills/lark-workflow-standup-report/SKILL.md) | Workflow: combine calendar agenda and your open tasks into a schedule and to-do summary for a given day. |
| [`llm-call`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/llm-call/SKILL.md) | Call a configured LLM model directly through the local script using provider settings from config.yaml. Use when the user wants a raw model call. |
| [`mcode-tools-master`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/mcode-tools-master/SKILL.md) | Must be loaded before running any `mcode-tools` Bash command; explains the `mcode-tools` CLI that is on PATH. |
| [`pdf`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/pdf/SKILL.md) | Unified PDF skill — generate, reformat, fill, and read PDFs. Covers text-to-PDF (reports, resumes, proposals), LaTeX thesis, Ma… |
| [`pptx`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/pptx/SKILL.md) | Read, create, and edit PowerPoint PPTX/PPT presentations: parsing, summarizing, extracting content, inspecting themes/layouts, creating new decks with PptxGe… |
| [`resume-codex`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/resume-codex/SKILL.md) | Pick up and continue a session that was started in Codex. |
| [`skill-creator`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/skill-creator/SKILL.md) | Create a new Mavis skill with a short eval-driven loop. Use when the user asks to create a skill, turn a repeated workflow into a skill, or build a new reusable proc… |
| [`skill-refiner`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/skill-refiner/SKILL.md) | Refine an existing Mavis skill with evidence-driven minimal patches. Use when a skill has a concrete problem (wrong instructions, outdated steps, missing edge cas… |
| [`visual-page`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/visual-page/SKILL.md) | Proactively create a visual HTML page when plain text cannot effectively convey the information, e.g. diagrams (flowcharts, arch… |
| [`x-link-reader`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/x-link-reader/SKILL.md) | Read X/Twitter content from x.com or twitter.com URLs. Use when the user shares an X or Twitter link (tweet or profile) and asks about its content. Also use when webfetch… |
| [`xlsx`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime/assets/skills/xlsx/SKILL.md) | Spreadsheet skill — read, edit, create, and convert .xlsx/.xlsm/.csv/.tsv files. Trigger when a spreadsheet file is the primary input or output: editing columns… |

## Agents (4)

| Agent | What it does / when to use |
|---|---|
| [`greeting`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime-v2/assets/agents/greeting.md) | Internal prompt for the app's opening greeting (a Chinese copy, greeting-zh.md, also exists). No frontmatter. |
| [`memory-v2-consolidation`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime-v2/assets/agents/memory-v2-consolidation.md) | Internal prompt that merges and tidies stored memories. No frontmatter. |
| [`memory-v2-extraction`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime-v2/assets/agents/memory-v2-extraction.md) | Internal prompt that pulls memories out of a conversation. No frontmatter. |
| [`memory-v2-migration`](https://github.com/MiniMax-AI/minimax-code/blob/HEAD/packages/local-runtime-v2/assets/agents/memory-v2-migration.md) | Internal prompt that moves old memories to the v2 format. No frontmatter. |
