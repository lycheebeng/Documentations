# AI 101: Building with Coding Agents

A course for developers who can code but are new to building with coding agents. It is ordered by the stages of a real project, so reading it in order teaches the workflow. While building, open the lesson for the stage you're in and use its checklist. Terms are defined in [GLOSSARY.md](../GLOSSARY.md).

## Lessons

| # | Lesson | Status | Main source notes |
|---|---|---|---|
| 0 | [How coding agents work](00-how-agents-work.html): harness vs model, context window, cost and effort | draft | `notes_for_crash_course/02–04`, Anthropic blogs, Lance Martin |
| 1 | [Setting up the workshop](01-workshop-setup.html): CLAUDE.md, skills, hooks, memory, subagents | draft | Anthropic "steering", "how we use skills", Armin Ronacher |
| 2 | [From idea to spec](02-idea-to-spec.html): grilling and shared vocabulary | draft | Matt Pocock, `notes_for_crash_course/10`, Sean Grove |
| 3 | [Planning](03-planning.html): slicing work into small verifiable tasks | draft | Addy agent-skills, superpowers |
| 4 | [TDD with an agent](04-tdd.html) | draft | Matt Pocock `tdd`, superpowers |
| 5 | [The implementation loop](05-implementation-loop.html): autonomy, loops, parallel agents | draft | Addy "loop engineering", "autonomy levels", "orchestration tax" |
| 6 | [Verification: evidence before claims (includes debugging)](06-verification.html) | draft | see the lesson's Sources |
| 7 | [Code review](07-code-review.html): agent review + human judgment | draft | Anthropic "solving code review", Addy "agentic code review" |
| 8 | [Shipping and after the PR (validation)](08-shipping-and-validation.html) | draft | "the work after you open a PR", "practical guide to shipping" |
| 9 | [Evals](09-evals.html): when your project itself uses AI | draft | "demystifying evals", Uber evals, Terminal-Bench, Sayash Kapoor |
| 10 | [Staying the engineer](10-staying-the-engineer.html): judgment, taste, learning | draft | Addy "cognitive surrender", "earning judgment", Laurie Voss |
| A | [Optional: agent theory](a-agent-theory.html) | draft | `notes/Stanford_AI` |

## Course rules

These rules apply to anyone editing the course, human or agent.

- **Lesson shape**, in this order: TL;DR (ending with a one-line pointer to the checklist) → Why → topic sections (techniques, each with a concrete example from the notes) → Worked examples → Pitfalls → Where sources differ → In Claude Code → Quick exercise (Cadence) → Checklist → Sources. [Lesson 6](06-verification.html) is the model. Depth over brevity: every key point gets a concrete example (a story, number, prompt or template) from the notes. Condense repetition rather than append, and split a lesson only if it stops being usable as a reference.
- **Research digests.** `research/` holds per-batch digests of every note, sorted by lesson. Lesson writers start there and reopen a note only for detail.
- **Own words, cited.** Lessons summarise in their own words and link every key claim to a source note. Notes in `notes/` are never edited.
- **Defaults.** When sources disagree, the default follows Anthropic or Addy Osmani. The disagreement is shown in "Where sources differ".
- **Gaps.** Material from web sources is marked `<b>[web]</b>`; material from installed skill files or docs names its source in the sentence. Learner-facing text never mentions intake or "your notes". Each lesson lists "Gaps worth a note".
- **Claude only.** Principles are tool-agnostic, but the "In Claude Code" section names only Claude Code skills and commands.
- **HTML is the source.** Each lesson is one HTML file; all pages share `course.css`, so edit styles there, never in a page. `md/` holds a generated Markdown copy of every lesson for agents to read (no CSS or JS, about 40% smaller). Read `md/`, edit the HTML, then rerun `python build_markdown.py`. Never edit `md/` by hand.
- **Recall boxes.** Lessons 3–10 open with a `note recall` box: three questions on earlier lessons, answers in `<details>`. The checker enforces it.
- **Web sources.** Sources not from `notes/` use keys starting with `w`, an `http` URL as the path, and the note "[web]". The `w` key prefix is how intake finds them; keep intake status off the page.
- **Exercises.** Every exercise ends with a five-minute agent-off check. Lessons 2–8 also carry one stage of the capstone (a weekly study streak) with a yes/no rubric.
- **Checklists page.** `checklists.html` is generated: rerun `python build_checklists.py` after changing any lesson's `before` or `done` rows. Append new rows at the end, since ticks are stored by row index.
- **Check before you finish.** Run `python check_course.py` (add `--root <repo>` if `notes/` isn't next to this folder). It checks section order, that every `[x]` citation has a Sources entry, that every source file exists, and that every note is either cited or listed in [note-map.md](note-map.md). It skips `index.html`, `checklists.html` and `http` sources. `--selftest` proves the checks work. Then run `python build_markdown.py --check`: it fails if `md/` no longer matches the lessons.

## What this version adds (course_general)

This is the Matt Pocock course plus the parts of the Addy Osmani course it lacked:

- **Lesson 6:** the debugging loop is now sourced (reproduce, read the real errors, find the root cause with competing explanations, fix once at the cause), with "write your own hypothesis first, but keep it out of the prompt".
- **Lesson 8:** "Working is not the same as right": validate against the spec and with the person who asked.
- **Lesson 5:** Lauren Tan's trust ladder with gates, and "depth before breadth".
- **Lesson 1:** the skill map gains rows for browser checks, quality bar, shipping, and validation and evals, plus more verification and review tools.
- **Smaller additions:** the wrong-red vs right-red example (lesson 4); handoff hygiene, the "still true next month?" test and the compaction story (lesson 0); the GitClear numbers (lesson 7).
- **`check_course.py` and `note-map.md`**, adapted from the Addy course's checker.

## Adding new notes (intake)

Use the `course-intake` skill ([.github/skills/course-intake](../.github/skills/course-intake/SKILL.md)): say "intake my new notes". It reads the lessons through `md/` and edits the HTML only after you approve.

It reviews every note `check_course.py` reports as unreviewed and every other repo file changed since the last `INTAKE-LOG.md` entry. Material from outside `notes/` is saved as a field note before a lesson cites it. It sorts each idea as **new**, **better** (replaces weaker text), **duplicate** (adds only a source link), **conflicting** (goes to "Where sources differ") or **out of scope** (logged only). For a conflict it ranks the practices by evidence, then source (Anthropic/Addy break ties), then recency, then fit for a solo developer using Claude Code. If that doesn't settle it, both practices are kept and marked *unresolved*. A change to a default first gets a fresh-context counter-argument. The result is a report for you; nothing changes until you approve. Each run adds a line to `INTAKE-LOG.md`.
