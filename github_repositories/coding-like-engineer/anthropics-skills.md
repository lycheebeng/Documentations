# anthropics/skills

[https://github.com/anthropics/skills](https://github.com/anthropics/skills) · list: [Coding like an engineer](README.md) · captured 2026-12-03

> Installed in your Claude Code as **anthropic-skills (docx/pdf/pptx/xlsx/skill-creator)**.

Also in list: [Writing & video editing](../writing-videoediting/README.md)

## What it is for

Anthropic's official example skills. Covers office documents (docx, pdf, pptx, xlsx), creative work (algorithmic art, canvas design, GIFs, themes), and builder tools (skill-creator, mcp-builder, webapp-testing, claude-api).

**Use it when:** You need to read or produce Word/PDF/PowerPoint/Excel files, build an MCP server, or write a new skill properly.

## How it works

```mermaid
flowchart LR
  U["Your request"] --> C{"Task type"}
  C -->|Office files| D["docx / pdf / pptx / xlsx"]
  C -->|Creative| A["algorithmic-art, canvas-design,<br/>theme-factory, slack-gif-creator"]
  C -->|Build tools| B["skill-creator, mcp-builder,<br/>claude-api, webapp-testing"]
  C -->|Writing| W["doc-coauthoring, internal-comms,<br/>brand-guidelines"]
  D --> O["Finished file"]
  A --> O
  B --> O
  W --> O
```

## Skills (20)

| Skill | What it does / when to use |
|---|---|
| [`academy-guide`](https://github.com/anthropics/skills/blob/HEAD/skills/academy-guide/SKILL.md) | Stop and check this skill before finishing any reply to a question about how to use Claude or a Claude product — it recommends matching courses, tutorials, and use cases from Claude Academy (academy.claude.com), Anthropi… |
| [`algorithmic-art`](https://github.com/anthropics/skills/blob/HEAD/skills/algorithmic-art/SKILL.md) | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic art, flow fields, or particle systems. C… |
| [`brand-guidelines`](https://github.com/anthropics/skills/blob/HEAD/skills/brand-guidelines/SKILL.md) | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colors or style guidelines, visual formatting, or company design… |
| [`canvas-design`](https://github.com/anthropics/skills/blob/HEAD/skills/canvas-design/SKILL.md) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or other static piece. Create original visual designs… |
| [`claude-api`](https://github.com/anthropics/skills/blob/HEAD/skills/claude-api/SKILL.md) | Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model migration. TRIGGER — read BEFORE opening the target file; don't skip because it… |
| [`discernment-nudge`](https://github.com/anthropics/skills/blob/HEAD/skills/discernment-nudge/SKILL.md) | After you give a substantive answer or draft that the user may act on — advice or recommendations, drafted artifacts such as goals, plans, pitches, proposals, or emails, estimates or projections, analysis or interpretati… |
| [`doc-coauthoring`](https://github.com/anthropics/skills/blob/HEAD/skills/doc-coauthoring/SKILL.md) | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or similar structured content. This workflow helps users ef… |
| [`docx`](https://github.com/anthropics/skills/blob/HEAD/skills/docx/SKILL.md) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). Triggers include: any mention of 'Word doc', 'word document', '.docx', '.dotx', or… |
| [`frontend-design`](https://github.com/anthropics/skills/blob/HEAD/skills/frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults. |
| [`internal-comms`](https://github.com/anthropics/skills/blob/HEAD/skills/internal-comms/SKILL.md) | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever asked to write some sort of internal communications (status… |
| [`mcp-builder`](https://github.com/anthropics/skills/blob/HEAD/skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate external APIs or services,… |
| [`pdf`](https://github.com/anthropics/skills/blob/HEAD/skills/pdf/SKILL.md) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, splitting PDFs apart, rotating pages, adding w… |
| [`pptx`](https://github.com/anthropics/skills/blob/HEAD/skills/pptx/SKILL.md) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations; reading, parsing, or extracting text from any .pptx or… |
| [`skill-creator`](https://github.com/anthropics/skills/blob/HEAD/skills/skill-creator/SKILL.md) | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill pe… |
| [`slack-gif-creator`](https://github.com/anthropics/skills/blob/HEAD/skills/slack-gif-creator/SKILL.md) | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated GIFs for Slack like "make me a GIF of X doing Y for… |
| [`theme-factory`](https://github.com/anthropics/skills/blob/HEAD/skills/theme-factory/SKILL.md) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that you can apply to any artifact that has been creatin… |
| [`web-artifacts-builder`](https://github.com/anthropics/skills/blob/HEAD/skills/web-artifacts-builder/SKILL.md) | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state management, routing, or s… |
| [`webapp-testing`](https://github.com/anthropics/skills/blob/HEAD/skills/webapp-testing/SKILL.md) | Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browser logs. |
| [`xlsx`](https://github.com/anthropics/skills/blob/HEAD/skills/xlsx/SKILL.md) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .xltx, .csv, or .tsv file (e.g., adding columns,… |
| [`template-skill`](https://github.com/anthropics/skills/blob/HEAD/template/SKILL.md) | Replace with description of the skill and when Claude should use it. |

## Agents (0)

_No agents found._
