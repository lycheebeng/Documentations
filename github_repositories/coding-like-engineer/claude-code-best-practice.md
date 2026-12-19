# shanraisshan/claude-code-best-practice

[https://github.com/shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) · list: [Coding like an engineer](README.md) · captured 2026-12-19

## What it is for

A reference repo for going "from vibe coding to agentic engineering" with Claude Code. It has a concepts table linking each feature (subagents, commands, skills, hooks, MCP, plugins, settings, memory, sessions, context window and more) to official docs, a best-practice write-up and a working example, plus tips from Boris Cherny and talks/presentations. Most of its skills and agents are small demos (Dubai weather, Pakistan time) that show one pattern, such as a command → agent → skill orchestration. The RPI workflow folder has reusable role agents.

**Use it when:** You want to learn or check how a Claude Code feature is meant to be used, with a minimal working example to copy.

## How it works

```mermaid
flowchart LR
  F["Claude Code feature"] --> D["Official docs"]
  F --> BP["best-practice/*.md"]
  F --> IM["Working example in .claude/"]
  IM --> WF["Demo workflow:<br/>command → agent → skill → SVG"]
  IM --> RPI["RPI role agents:<br/>PM, engineer, reviewer, UX"]
```

## Skills (9)

| Skill | What it does / when to use |
|---|---|
| [`agent-browser`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/skills/agent-browser/SKILL.md) | Browser automation CLI for AI agents. Use when the user needs to interact with websites, including navigating pages, filling forms, clicking buttons, taking screenshots, extracting data, testing web a… |
| [`presentation-structure`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/skills/presentation/presentation-structure/SKILL.md) | Knowledge about the presentation slide format, weight system, navigation, and section structure. |
| [`presentation-styling`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/skills/presentation/presentation-styling/SKILL.md) | Knowledge about CSS classes, component patterns, and syntax highlighting in the presentation. |
| [`vibe-to-agentic-framework`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/skills/presentation/vibe-to-agentic-framework/SKILL.md) | The conceptual framework behind the "vibe coding to agentic engineering" presentation. |
| [`time-skill`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/skills/time-skill/SKILL.md) | Display the current time in Pakistan Standard Time (PKT, UTC+5). Use when the user asks for the current time, Pakistan time, or PKT. |
| [`weather-fetcher`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/skills/weather-fetcher/SKILL.md) | Instructions for fetching current weather temperature data for Dubai, UAE from Open-Meteo API. |
| [`weather-svg-creator`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/skills/weather-svg-creator/SKILL.md) | Creates an SVG weather card showing the current temperature for Dubai. Writes the SVG to orchestration-workflow/weather.svg and updates orchestration-workflow/output.md. |
| [`time-fetcher`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/agent-teams/.claude/skills/time-fetcher/SKILL.md) | Instructions for fetching current Dubai time via bash command. |
| [`time-svg-creator`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/agent-teams/.claude/skills/time-svg-creator/SKILL.md) | Creates an SVG time card showing the current time for Dubai. Writes the SVG to agent-teams/output/dubai-time.svg and updates agent-teams/output/output.md. |

## Agents (15)

| Agent | What it does / when to use |
|---|---|
| [`development-workflows-research-agent`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/agents/development-workflows-research-agent.md) | Research agent that fetches GitHub repos, counts agents/skills/commands, gets star counts, and analyzes Claude Code workflow repositories. |
| [`presentation-claude-code`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/agents/presentation-claude-code.md) | Updates, rearranges or fixes the Claude Code best-practice presentation (slides, structure, styling). |
| [`presentation-claude-gemini`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/agents/presentation-claude-gemini.md) | Updates, rearranges or fixes the Claude-Gemini CLI presentation. |
| [`presentation-vibe-coding`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/agents/presentation-vibe-coding.md) | Updates or fixes the "vibe coding to agentic engineering" presentation. |
| [`time-agent-pkt`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/agents/time-agent.md) | Use this agent to display the current time in Pakistan Standard Time (PKT, UTC+5). |
| [`weather-agent`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/.claude/agents/weather-agent.md) | Use this agent PROACTIVELY when you need to fetch weather data for Dubai, UAE. This agent fetches real-time temperature by invoking the weather-fetcher skill via the Skill tool. |
| [`time-agent`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/agent-teams/.claude/agents/time-agent.md) | Use this agent to fetch the current time for Dubai, UAE (Asia/Dubai timezone, UTC+4) using its preloaded time-fetcher skill. |
| [`code-reviewer`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/code-reviewer.md) | Meticulous, constructive reviewer for correctness, clarity, security, and maintainability. |
| [`constitutional-validator`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/constitutional-validator.md) | Validates roadmap items, features, and technical decisions against the project's constitution, principles, and core values. Ensures all proposals align with the mission, established methodology, and d… |
| [`documentation-analyst-writer`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/documentation-analyst-writer.md) | Analyzes existing documentation and creates new or updated documentation that strictly follows the project-specific documentation standards defined in claude.md. |
| [`product-manager`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/product-manager.md) | Turns a high-level ask into a crisp, exec-ready PRD with acceptance criteria and scope. |
| [`requirement-parser`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/requirement-parser.md) | Analyzes feature request descriptions and extracts structured requirements, goals, constraints, and metadata for downstream planning agents. |
| [`senior-software-engineer`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/senior-software-engineer.md) | Pragmatic IC who plans sanely, ships small reversible slices with tests, and writes clear PRs. |
| [`technical-cto-advisor`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/technical-cto-advisor.md) | Aligns technology decisions with engineering principles and organizational standards, acting as a CTO who evaluates technical recommendations against established engineering… |
| [`ux-designer`](https://github.com/shanraisshan/claude-code-best-practice/blob/HEAD/development-workflows/rpi/.claude/agents/ux-designer.md) | Produces a concise, accessible UX brief with flows, states, and annotations. |
