# rohitg00/ai-engineering-from-scratch

[https://github.com/rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) · list: [AI learning](README.md) · captured 2026-12-09

## What it is for

A free, MIT-licensed AI engineering course: 542 lessons in 20 phases, from math to autonomous agents, in Python, TypeScript, Rust, Julia and Go. Most lessons have you build the small version first, then show where production tools do the same work. Its skills turn a coding agent into a tutor (placement quiz, lesson-by-lesson teaching, phase quizzes, mock interviews, Claude and MCP certification prep) and draw figures in the course style. The lesson outputs, example projects and interview-question files in the repo are course content, not skills or agents, so they are not counted.

**Use it when:** Learning AI engineering step by step with an agent that teaches, quizzes and tracks your progress (`npx skills add rohitg00/ai-engineering-from-scratch`).

## How it works

```mermaid
flowchart LR
  S["start-learning"] --> L["LEARNING.md plan"]
  F["find-your-level"] --> L
  L --> LE["learn: one lesson per run"]
  LE --> Q["check-understanding quiz"]
  Q --> B["build-project"]
  LE --> LS["lesson-screen figures"]
  B --> I["interview-prep"]
  LE --> T["learn-mcp / learn-agent-skills / certifications"]
```

## Skills (19)

| Skill | What it does / when to use |
|---|---|
| [`blueprint-figure`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/blueprint-figure/SKILL.md) | Draws static SVG figures for lessons, READMEs and manuals in the course look: paper panel, blueprint accent, nine figure kinds, fixed hue meanings, eight arrow styles, and legibility checks. |
| [`build-project`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/build-project/SKILL.md) | Hands-on project tutor. Guides one stage of a real project per session: read the lesson, predict, write the code, run the stage grader, reflect, record progress. Gives hints, never full solutions. |
| [`check-understanding`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/check-understanding/SKILL.md) | Phase quiz for a completed phase (0-19) of the course. Use for "quiz me" or "am I ready for the next phase". |
| [`claude-certification`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/claude-certification/SKILL.md) | Tutor and onboarding for the four Claude certification tracks (CCAO-F, CCDV-F, CCAR-F, CCAR-P): lessons, practical labs, scored artifacts, diagnostic or mock exam, and remediation of weak domains. |
| [`course-guide`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/course-guide/SKILL.md) | Topic router for the curriculum. Give it a topic, question or bug and it points to the exact lessons and the next command. |
| [`course-style`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/course-style/SKILL.md) | Shared visual and writing reference for course pages, figures and manuals: colour tokens, fonts, FIG_ labels, plain technical English rules, accessibility and reduced-motion defaults. |
| [`find-your-level`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/find-your-level/SKILL.md) | 10-question placement quiz across 5 knowledge areas that maps your AI/ML knowledge to a starting phase. |
| [`interview-prep`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/interview-prep/SKILL.md) | Mock interview coach for AI engineering roles. Asks one question or incident scenario, waits for your answer, grades it against the interview bank, and sends each gap to the lessons that teach it. |
| [`isometric-explainer`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/isometric-explainer/SKILL.md) | Builds an interactive isometric machine page where each station stands for one step of a process (loop, pipeline, cache, queue), driven by a tested state model. |
| [`learn-agent-skills`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/learn-agent-skills/SKILL.md) | Focused tutor for the Agent Skills Engineering path: create, discover, invoke, secure, evaluate, package and port skills. One lesson per invocation. |
| [`learn-mcp`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/learn-mcp/SKILL.md) | Focused tutor for the Model Context Protocol path: build, secure, debug and operate MCP clients, servers, transports, gateways and registries. Records wire evidence per lesson. |
| [`learn-reverse-engineering`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/learn-reverse-engineering/SKILL.md) | Focused tutor for reading compiled programs: file formats, disassembly, control flow, lifting, debugging, symbolic execution and AI-assisted analysis. Only for programs you wrote or may analyze; declines protection bypass. |
| [`learn`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/learn/SKILL.md) | Interactive lesson tutor. Reads LEARNING.md, fetches the next lesson, teaches it section by section in the terminal, quizzes, and records progress. Works cloned or over raw GitHub URLs. |
| [`lesson-screen`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/lesson-screen/SKILL.md) | Opens a browser lesson screen beside the terminal with the lesson's figures, code traces and clickable predictions; builds figures on the fly. Needs Node.js 20+. |
| [`mcpa-certification`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/mcpa-certification/SKILL.md) | Tutor and onboarding for the MCPA (Model Context Protocol Associate) certification: lessons, labs, diagnostic, full mock and remediation. |
| [`motion-figure`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/motion-figure/SKILL.md) | Builds figures that move or respond to the reader in three tiers: SMIL animation and slider widgets, interactive mechanism figures, and WebGL dither bands. |
| [`start-learning`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/start-learning/SKILL.md) | One-time onboarding: interviews you, runs the placement quiz, and writes LEARNING.md, the study plan that `learn` follows. |
| [`write-manual`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/skills/write-manual/SKILL.md) | Writes a long technical manual on one subject at one pinned version, from offline captures with ranked sources and an audit that must report TOTAL 0. |
| [`ai-engineering-from-scratch`](https://github.com/rohitg00/ai-engineering-from-scratch/blob/HEAD/site/agent-skills/ai-engineering-from-scratch/SKILL.md) | Search-and-read skill for the course website (no key or login): lessons, glossary terms, practice tasks, interview questions and cheat sheets. Use for "how does X work" questions about AI engineering. |

## Agents (0)

_No agents found._
