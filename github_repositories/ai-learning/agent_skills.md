# janestreet/agent_skills

[https://github.com/janestreet/agent_skills](https://github.com/janestreet/agent_skills) · list: [AI learning](README.md) · captured 2026-12-09

## What it is for

Agent skills exported from Jane Street's internal repository. At capture it has one skill, `socratic-tutor`, which turns an LLM into a strict personal tutor that teaches a topic through questions: diagnostic placement, a skill map with levels 0-5, one question at a time, spaced review and a final assessment. It works with any coding agent that reads `SKILL.md`, or paste the body into a chatbot prompt. The authors say they are not accepting new skills or text-changing pull requests.

**Use it when:** You want an AI tutor that drills you to mastery on a topic ("teach me X", "quiz me", "drill me").

## How it works

```mermaid
flowchart LR
  U["teach me X"] --> G{"Really a tutoring session?"}
  G -- no --> A["Answer normally"]
  G -- yes --> M["Break topic into subskills"]
  M --> D["Diagnostic questions"]
  D --> L["Skill map levels 0-5"]
  L --> Q["One question at a time + spaced review"]
  Q --> F["Final assessment"]
```

## Skills (1)

| Skill | What it does / when to use |
|---|---|
| [`socratic-tutor`](https://github.com/janestreet/agent_skills/blob/HEAD/socratic-tutor/SKILL.md) | Structured Socratic tutoring when you explicitly ask to be taught, quizzed or drilled to mastery: diagnostic placement, skill map with levels 0-5, spaced review, final assessment. Not for one-off "explain X" questions. |

## Agents (0)

_No agents found._
