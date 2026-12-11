# Spec: AI 101 course — V1

Status: proposed · Intent: [intent/ai-101-course.md](intent/ai-101-course.md)

## Objective

A markdown course that teaches developers who already code how to build projects well with AI agents. It follows the lifecycle of a project, one module per stage. Each module explains the practice in plain language, gives prompts the reader can copy into their own project, and points to the repos and skills in `github_repositories/` that fit that stage. The course is written from the notes in this repo and links back to them.

**Reader:** a working developer who is new to coding agents (Claude Code or similar). They know git, tests and code review. They don't yet know how to run an agent through those steps.

**Reader stories**
- As a reader, I can follow the modules in order and understand the full loop from setup to shipping.
- As a reader in the middle of a project, I can open the module for my current stage, copy a prompt, and pick a tool.
- As a reader, I can follow a source link to the original note to go deeper.
- As the maintainer, I can tell which notes the course already uses and which it doesn't, so later notes can be added.

## Modules

| # | File | Stage | Covers |
|---|---|---|---|
| 0 | `00-how-llms-work.md` | How LLMs and agents work (short) | Tokens, context window, non-determinism, the agent loop, harness vs model vs environment, what a task costs; why all this makes verification necessary |
| 1 | `01-setup-and-steering.md` | Setup and steering | CLAUDE.md/AGENTS.md, skills and plugins, hooks, rules; permissions, sandboxes and prompt injection; choosing model and effort |
| 2 | `02-context-and-sessions.md` | Context and sessions | Managing the context window, compaction, handoffs between sessions, memory, phase boundaries |
| 3 | `03-spec-and-planning.md` | Spec and planning | Interviewing and grilling, specs, plans, splitting work into tasks |
| 4 | `04-tdd.md` | Test-driven development | Red-green-refactor with an agent, tests as the agent's goal, who writes tests and when |
| 5 | `05-implementation.md` | Implementation and debugging | Small slices, subagents and parallel work, autonomy levels, keeping changes minimal, debugging |
| 6 | `06-code-review.md` | Code review | Reviewing agent output, review agents and skills, what humans still check, comprehension debt |
| 7 | `07-verification.md` | Verification | Does it work: running it, evidence over claims, hooks and checks, agents that game tests |
| 8 | `08-validation-and-evals.md` | Validation and evals | Is it the right thing: evals, run-it-several-times, reading the run log, checking with the user, keeping your judgment |
| 9 | `09-shipping.md` | Shipping | Commits and PRs, CI, the work after you open a PR, approvals, launch checks |

Changed from 8 to 10 modules on 2026-12-09, after the notes were read: the old 01 and 06 were each two topics.

## Project structure

```
course/
  README.md          → What the course is, who it's for, the module path, how to use it while building
  00-how-llms-work.md … 09-shipping.md
  note-map.md        → Every source file and which module(s) use it (see below)
docs/
  SPEC-ai-101-course.md, intent/ai-101-course.md
notes/, github_repositories/ → source material, read only
```

### Module template

Every module uses these headings, in this order:

```markdown
# 04 · Test-driven development

> One sentence: what this stage is for and why it matters more with an agent.

## The idea
Plain-language lesson, 800–1500 words (module 0: under 1000).

## Prompts you can use
3–6 prompts, each with a line saying when to use it, in a fenced block ready to copy.

## Tools for this stage
| Tool (repo / skill) | Use it when | Notes |
|---|---|---|
| superpowers `test-driven-development` | ... | [superpowers](../github_repositories/coding-like-engineer/superpowers.md) |

## Sources
- [Title](../notes/...) — what this module takes from it
```

Writing style: short sentences, second person, a concrete example before the general rule. Claims that come from a source link to it in the text or in Sources. Short quotes are fine if they're attributed. Everything else is new writing, not copied text.

### note-map.md format

One row for each source file under `notes/` (md, pdf, html; `media/` folders excluded) and `github_repositories/` (repo notes, not READMEs):

```markdown
| Source | Modules | Status |
|---|---|---|
| notes/claude/blog/2026-11-16-how-the-claude-code-team-thinks-about-verification.md | 06 | cited |
| notes/youtube/How to Actually Code with AI (ft. Matt Pocock)_v2.md | 02, 03 | cited |
| github_repositories/writing-videoediting/... | — | out-of-scope |
```

Status is one of `cited` (linked from a module), `unused` (on-topic but not used yet) or `out-of-scope` (doesn't fit the lifecycle). The future update skill finds new notes by listing files that have no row here.

## Commands

```
Check: python scripts/check_course.py
```

A small check script, standard library only. It verifies:
1. Every relative link in `course/*.md` resolves to a file.
2. Every source file (as defined above) has a row in `note-map.md`, and every row points to a file that exists.
3. Every module has the five template headings in order.
4. Every note linked from a module's Sources is marked `cited` in `note-map.md` for that module.

## Testing strategy

There is no code to test beyond the check script. The script gets a self-check: one run against a deliberately broken fixture that must fail. Content quality is checked by hand. The maintainer reads each module and confirms the prompts work when pasted into Claude Code on a real project. At least one prompt is tried for each module.

## Boundaries

- **Always:** link claims to source notes with relative paths; recommend only tools that have a note in `github_repositories/`, and describe them as their note does; update `note-map.md` in the same change as the module; run the check script before committing.
- **Ask first:** adding, removing, merging or renaming modules; changing the module template; renaming or moving anything under `notes/`; committing currently untracked notes.
- **Never:** edit files under `notes/` or `github_repositories/` (`github_repositories/` is regenerated by the star-list sync); paste long passages from sources; invent features a tool doesn't have.

## Success criteria

- `course/README.md` and all 10 modules exist and follow the template.
- Each module has a lesson within its word range, at least 3 prompts, at least 2 tools, and at least 3 sources. Module 0 needs only 1 tool, or none if no repo fits.
- `python scripts/check_course.py` passes.
- Every source file has a row in `note-map.md`.
- On GitHub, the course reads in order from the README, and every link works.
- The maintainer has read every module and approved it.

## Out of scope (deferred)

- HTML version of the course: wait until the content settles.
- `/update-course` skill: build it once real modules exist to test it on. V1 only provides `note-map.md` for it.
- The concept-level `INDEX.md` and GitHub Action from `docs/learning-pipeline-plan.html`: `note-map.md` covers the file-level need for now, and the pipeline can build on it later.
- Exercises: not wanted.
- Notes off the lifecycle path (writing and video editing, UI/UX and diagrams, career tools): marked `out-of-scope` in the map, not taught.

## Open questions

1. **Untracked notes.** `notes/X/Lauren/` is untracked, and the rename to `notes/online_resources/` is not committed yet. Links to them will be broken on GitHub until they are. Should they be committed as part of this work?
2. **Folder name.** Is `course/` the right place, or do you prefer something like `ai-101/`?
3. ~~**Module boundaries.**~~ Resolved: 10 modules; debugging stays inside `05-implementation.md`.
4. ~~**Folder typo.**~~ Resolved: renamed to `notes/online_resources/`, and course links updated.
