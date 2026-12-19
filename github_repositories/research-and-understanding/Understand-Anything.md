# KnowifyLab/Understand-Anything

[https://github.com/KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) · list: [Research & understanding](README.md) · captured 2026-12-03

## What it is for

A multi-agent pipeline that turns a codebase, knowledge base or doc set into an interactive knowledge graph and dashboard. You can explore, search, chat with it, get guided tours, explain diffs and onboard to the domain.

**Use it when:** You join a new codebase or doc set and need the big picture fast.

## How it works

```mermaid
flowchart LR
  P["Project / docs"] --> SC["project-scanner"]
  SC --> FA["file / architecture /<br/>domain analyzers"]
  FA --> G["Knowledge graph"]
  G --> GR["graph-reviewer"]
  G --> D["understand-dashboard"]
  G --> CH["understand-chat"]
  G --> T["tour-builder -> onboarding tour"]
```

## Skills (9)

| Skill | What it does / when to use |
|---|---|
| [`understand-chat`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-chat/SKILL.md) | Use when you need to ask questions about a codebase or understand code using a knowledge graph |
| [`understand-dashboard`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-dashboard/SKILL.md) | Launch the interactive web dashboard to visualize a codebase's knowledge graph |
| [`understand-diff`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-diff/SKILL.md) | Use when you need to analyze git diffs or pull requests to understand what changed, affected components, and risks |
| [`understand-domain`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-domain/SKILL.md) | Extract business domain knowledge from a codebase and generate an interactive domain flow graph. Works standalone (lightweight scan) or derives from an existing /understand knowledge graph. |
| [`understand-explain`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-explain/SKILL.md) | Use when you need a deep-dive explanation of a specific file, function, or module in the codebase |
| [`understand-figma`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-figma/SKILL.md) | Analyze a Figma file via the Figma REST API and generate an interactive design knowledge graph (pages, screens, components, component sets, instances, design tokens) with a kind:"design" dashboard. |
| [`understand-knowledge`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-knowledge/SKILL.md) | Analyze a Karpathy-pattern LLM wiki knowledge base and generate an interactive knowledge graph with entity extraction, implicit relationships, and topic clustering. |
| [`understand-onboard`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand-onboard/SKILL.md) | Use when you need to generate an onboarding guide for new team members joining a project |
| [`understand`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/skills/understand/SKILL.md) | Analyze a codebase to produce an interactive knowledge graph for understanding architecture, components, and relationships |

## Agents (12)

| Agent | What it does / when to use |
|---|---|
| [`architecture-analyzer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/architecture-analyzer.md) | Analyzes a codebase's file structure, summaries, and import relationships to identify logical architectural layers and assign every file to exactly one layer. |
| [`article-analyzer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/article-analyzer.md) | Analyzes markdown files using pre-parsed structural data and LLM inference to extract knowledge graph nodes and edges (entities, claims, implicit relationships, topic clustering). |
| [`assemble-reviewer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/assemble-reviewer.md) | Reviews the output of merge-batch-graphs.py for semantic issues the script cannot catch. Recovers dropped nodes/edges and fills cross-batch gaps. |
| [`code-lesson-writer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/code-lesson-writer.md) | Writes detailed learning explanations for the tour-covered files in the dashboard code viewer. For each detailed file it reads the actual source and splits it into explained segments aligned with line ranges. |
| [`container-namer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/container-namer.md) | Groups the files of large architectural layers into small, named feature groups, so the dashboard can show a real name instead of "Cluster A" for each container. |
| [`design-analyzer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/design-analyzer.md) | Analyzes Figma structural nodes (pages, screens, components, instances, tokens) from a deterministic manifest and adds semantic enrichment — concise summaries, tags, and a screen's purpose — plus conservative `related` e… |
| [`domain-analyzer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/domain-analyzer.md) | Analyzes codebases to extract business domain knowledge — domains, business flows, and process steps. Produces a domain-graph.json that maps how business logic flows through the code. |
| [`file-analyzer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/file-analyzer.md) | Analyzes batches of source files to produce knowledge graph nodes and edges. Extracts file structure, functions, classes, and relationships using a two-phase approach: structural extraction script followed by LLM semanti… |
| [`graph-reviewer`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/graph-reviewer.md) | Validates knowledge graphs for correctness, completeness, and quality. Runs systematic checks and renders approval or rejection decisions. |
| [`knowledge-graph-guide`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/knowledge-graph-guide.md) | Use this agent when users need help understanding, querying, or working with an Understand-Anything knowledge graph. Guides users through graph structure, node/edge relationships, layer architecture, tours, and dashboard… |
| [`project-scanner`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/project-scanner.md) | Scans a codebase directory to produce a structured inventory of all project files, detected languages, frameworks, import maps, and estimated complexity. |
| [`tour-builder`](https://github.com/KnowifyLab/Understand-Anything/blob/HEAD/understand-anything-plugin/agents/tour-builder.md) | Designs guided learning tours through codebases, creating 5-15 pedagogical steps that teach project architecture and key concepts in logical order. |
