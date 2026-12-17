# Batch 11 digest: everything committed after 11 Dec 2026 (intake review)

Scope: every file added or changed in commits after 11 Dec 2026 (7ebba21 to 835aea9), not only `notes/`. `check_course.py` reported **no unreviewed notes**: every new note under `notes/` was already sorted in [batch 10](batch-10-dec-2026-notes.md). The rest are your own working files outside `notes/`, so under the course rules they can't be cited as they are. They need a copy in `notes/field-notes/` first (the route the TLA+ and setup-checklist notes took), or the lesson text gets marked `⚠️ Not from your notes`.

## Verdicts

| File(s) | Verdict | Worth adding? |
|---|---|---|
| `notes/field-notes/*.md`, Addy Dec 15 `.md`, Mori, Greg | already reviewed | Batch 10. Lesson 6 items applied; the rest are still waiting for approval |
| `notes/X/AddyOsmani/*.html` (4 files) | duplicate | **No.** One-page HTML summaries of `.md` notes that are already cited or mapped; nothing new |
| `course_2/pipeline-kit/` (README, `evals/`, `gate.py`) | new | **Yes, small.** A real worked example for lesson 9: a prompt change scored against a golden set, plus a test of the scorer itself |
| `course_2/pipeline-kit/pipeline/00-rules.md` | better (course tooling, not a lesson) | **Maybe.** A/B/C evidence grades and verbatim-quote gate would sharpen the README's intake ranking and `check_course.py` |
| `github_repositories/coding-like-engineer/cursor-plugins.md` | new | **Yes, one row.** pstack (`/poteto-mode`) is installed but missing from lesson 1's skill packs map |
| `github_repositories/SOP-skill-alternatives.md`, `SOP-build-workflow-playbook-alternatives.md` | duplicate | **Low.** Same job as lesson 1's skill packs map, organised by your SOP steps instead; link from lesson 1 at most |
| `course_2/library-prompt.md`, `course_2/pipeline-kit/pipeline/01–06`, `stages/verification/*` | out of scope | No. A parallel course project built from the same notes; its prompt forbids using `course/` as a source, and vice versa would be circular |
| `.github/scripts/sync_star_lists.py`, `github_repositories/sync-report.md`, catalogue READMEs | out of scope | No. Catalogue sync tooling |
| `.github/skills/course-intake/*`, `course/md/`, `course/research/batch-10…`, `INTAKE-LOG.md`, `note-map.md`, lesson 6 | out of scope | No. The intake work itself |

## Findings by lesson

### L1 Workshop setup
- **New.** Skill packs map, new row or an addition to an existing row: pstack's `/poteto-mode` routes a task to one of 22 playbooks (bug fix, perf, feature, refactor, overnight run, shipping) and calls 24 one-rule `principle-*` skills as steps need them; installable in Claude Code. Fits "Writing skills"/"Debugging" rows or a new "Whole-workflow packs" row. (cursor-plugins § What it is for)
- **Duplicate.** The SOP alternatives table (each of 11 workflow steps → SOP skill, best installed alternative, best catalogue-only one, "swap when") overlaps the skill packs map. A link only, if anything. (SOP-skill-alternatives § Step flow)

### L9 Evals
- **New.** Test the scorer before you trust it. The pipeline-kit baseline scored 16/16; a deliberately degraded copy (half the facts removed, C grades raised to A) scored 13/16 with 5 failures, so the scorer catches regressions. The same check exposed a weak case: golden note g1 still scored 7/7 with half its facts removed. Lesson 9 calibrates judges against people but never sabotages the input to see the grader go red. (pipeline-kit README § Measuring a prompt change, § Known limits)
- **New.** A prompt-change loop: edit one prompt, run it on the golden cases only into a scratch file, score it, append a line (label, recall, failures) to `history.tsv`, keep the change only if recall rose or failures fell and nothing else got worse. A one-person version of lesson 9's regression suite. (pipeline-kit README § Measuring a prompt change)
- **Duplicate.** "Golden set and facts came from the same session, so 16/16 is optimistic" restates lesson 9's held-out-cases point. (pipeline-kit README § Known limits)

### Course tooling (not a lesson)
- **Better.** `00-rules.md` grades evidence A (measured, checkable method), B (first-hand practice report), C (secondhand, summarised, sponsored or opinion), and settles conflicts by grade first. The course README ranks by "evidence" without defining it. Adopting the grades would make the intake ranking repeatable. (00-rules § Evidence grades, § Conflicts)
- **Better.** Gate 1 checks every quote appears verbatim in its note; `check_course.py` only checks that a cited file exists. Lesson claims have no quotes, so this would mean a design change, not a port. (pipeline-kit README § Gates)

## Out of scope
- `course_2/` stages and prompts: a separate synthesis of the same notes. Pulling its pages into `course/` would cite a summary of a summary.
- Catalogue sync tooling and the intake skill's own files.

## Recommended order of work (if approved)
1. Copy the two lesson 9 findings into `notes/field-notes/pipeline-kit-evals.md` (your own write-up, so it can be cited), then add them to lesson 9 as a worked example.
2. Lesson 1: add pstack to the skill packs map, citing the catalogue note (path outside `notes/`, so mark it `⚠️ Not from your notes` or move the note).
3. Decide separately whether the course README should adopt the A/B/C evidence grades.
