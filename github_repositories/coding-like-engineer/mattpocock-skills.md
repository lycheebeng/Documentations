# mattpocock/skills

[https://github.com/mattpocock/skills](https://github.com/mattpocock/skills) · list: [Coding like an engineer](README.md) · captured 2026-12-03

> Installed in your Claude Code as **mattpocock-skills**.

## What it is for

Matt Pocock's small, composable skills for real engineering, not vibe coding. They cover grilling a plan, specs and tickets, TDD, diagnosing bugs, domain modeling, deep-module design, code review, PRs and writing for agents.

**Use it when:** You want control over the process with small skills you combine yourself.

## How it works

```mermaid
flowchart LR
  I["Idea"] --> G["grill-me / grilling"]
  G --> S["to-spec"]
  S --> T["to-tickets"]
  T --> IM["implement + tdd"]
  IM --> D["diagnosing-bugs"]
  IM --> CR["code-review"]
  CR --> PR["pr"]
  DM["domain-modeling,<br/>codebase-design"] -.-> IM
```

## Skills (40)

| Skill | What it does / when to use |
|---|---|
| [`ask-matt`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/ask-matt/SKILL.md) | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| [`code-review`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/code-review/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating iss… |
| [`codebase-design`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when an… |
| [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/diagnosing-bugs/SKILL.md) | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. |
| [`domain-modeling`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/domain-modeling/SKILL.md) | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR. |
| [`grill-with-docs`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/grill-with-docs/SKILL.md) | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. |
| [`implement-spec`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/implement-spec/SKILL.md) | Implement the result of /to-spec and /to-tickets in code. |
| [`implement`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/implement/SKILL.md) | Implement a piece of work based on a spec or set of tickets. |
| [`improve-codebase-architecture`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/improve-codebase-architecture/SKILL.md) | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. |
| [`pr`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/pr/SKILL.md) | Use when writing a PR body. |
| [`prototype`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/prototype/SKILL.md) | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like. |
| [`research`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/research/SKILL.md) | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a… |
| [`retro`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/retro/SKILL.md) | Conduct a retrospective on a coding session. |
| [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/setup-matt-pocock-skills/SKILL.md) | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills. |
| [`tdd`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/tdd/SKILL.md) | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. |
| [`to-spec`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/to-spec/SKILL.md) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. |
| [`to-tickets`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/to-tickets/SKILL.md) | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blockin… |
| [`triage`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/triage/SKILL.md) | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. |
| [`wayfinder`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/wayfinder/SKILL.md) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. |
| [`wizard`](https://github.com/mattpocock/skills/blob/HEAD/skills/engineering/wizard/SKILL.md) | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or runn… |
| [`chief-of-staff`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/chief-of-staff/SKILL.md) | Delegate the work to fresh subagents and remember what it taught you in a dated wiki, so the next session picks up the thread. |
| [`claude-handoff`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/claude-handoff/SKILL.md) | Hand the current conversation off to a fresh background agent that picks up the work immediately. |
| [`loop-me`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/loop-me/SKILL.md) | Grill me about specs for the workflows I want to build, within this workspace. |
| [`perfect-docs`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/perfect-docs/SKILL.md) | The target state for a library's documentation site: quick starts, Learn, Guides and Reference, one home per fact, concepts taught in learning-graph order, every code example checked against the source, every export cove… |
| [`setup-ts-deep-modules`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/setup-ts-deep-modules/SKILL.md) | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. User-invoked. |
| [`software-factory`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/software-factory/SKILL.md) | Shared language for designing a software factory: the tasks it runs and the services it plugs into. |
| [`writing-beats`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/writing-beats/SKILL.md) | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. |
| [`writing-fragments`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/writing-fragments/SKILL.md) | Writing, explore: mine raw fragments, no structure yet. |
| [`writing-shape`](https://github.com/mattpocock/skills/blob/HEAD/skills/in-progress/writing-shape/SKILL.md) | Writing, exploit: shape raw material into an article, paragraph by paragraph. |
| [`git-guardrails-claude-code`](https://github.com/mattpocock/skills/blob/HEAD/skills/misc/git-guardrails-claude-code/SKILL.md) | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git pus… |
| [`migrate-to-shoehorn`](https://github.com/mattpocock/skills/blob/HEAD/skills/misc/migrate-to-shoehorn/SKILL.md) | Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data. |
| [`scaffold-exercises`](https://github.com/mattpocock/skills/blob/HEAD/skills/misc/scaffold-exercises/SKILL.md) | Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. Use when user wants to scaffold exercises, create exercise stubs, or set up a new course section. |
| [`setup-pre-commit`](https://github.com/mattpocock/skills/blob/HEAD/skills/misc/setup-pre-commit/SKILL.md) | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typ… |
| [`grill-me`](https://github.com/mattpocock/skills/blob/HEAD/skills/productivity/grill-me/SKILL.md) | A relentless interview to sharpen a plan or design. |
| [`grilling`](https://github.com/mattpocock/skills/blob/HEAD/skills/productivity/grilling/SKILL.md) | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. |
| [`handoff`](https://github.com/mattpocock/skills/blob/HEAD/skills/productivity/handoff/SKILL.md) | Compact the current conversation into a handoff document for another agent to pick up. |
| [`teach`](https://github.com/mattpocock/skills/blob/HEAD/skills/productivity/teach/SKILL.md) | Teach the user a new skill or concept, within this workspace. |
| [`to-questionnaire`](https://github.com/mattpocock/skills/blob/HEAD/skills/productivity/to-questionnaire/SKILL.md) | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| [`wait-what`](https://github.com/mattpocock/skills/blob/HEAD/skills/productivity/wait-what/SKILL.md) | Stop. That last message did not land: re-pitch it. |
| [`writing-for-agents`](https://github.com/mattpocock/skills/blob/HEAD/skills/productivity/writing-for-agents/SKILL.md) | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. |

## Agents (0)

_No agents found._
