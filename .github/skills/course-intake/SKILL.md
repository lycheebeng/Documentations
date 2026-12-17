---
name: course-intake
description: Intake new material into the AI 101 course in course/. Reviews unreviewed notes and every other repo file changed since the last intake run, writes a report sorting each idea against the lessons, and after the user approves items, edits the lesson HTML. Use when the user says "intake", adds notes and asks if they belong in the course, or approves items from an intake report.
---

# Course intake

Two phases with the user's approval between them. **Review** writes a report and changes no lesson. **Apply** edits lessons, only for items the user approved; its steps are in [APPLY.md](APPLY.md). If the user is approving items from an existing report, go straight to APPLY.md.

The rules live in [course/README.md](../../../course/README.md): the intake labels (**new**, **better**, **duplicate**, **conflicting**, **out of scope**), how to rank conflicting practices, and the course rules for lesson edits. Read its "Course rules" and "Adding new notes" sections before you start. That README is the single source of truth: when this skill and the README disagree, the README wins.

## Review

1. **Find the material.** Two sources, plus any file the user names:
   - **Notes:** run `python course/check_course.py` from the repo root; every `unreviewed note` line is in scope.
   - **The rest of the repo:** take the date of the last line in `course/INTAKE-LOG.md` and list files changed since then with `git log --since=<date> --name-only --format= | sort -u`. Leave out `course/` itself, `.github/skills/course-intake/` and `media/` images: they are the course and the intake's own output.
   Done when you have both lists; if both are empty and the user named nothing, say so and stop.
2. **Read each file in full**, every section, not only the headings. Skip only images. For a note in another language, read its English version if one exists next to it.
3. **Locate the course's current position for each idea.** Read `course/md/<lesson>.md`, the generated Markdown copies of the lessons, never the HTML. Find candidate lessons with `grep -il` over `course/md/` for the idea's key terms, and with the lesson tags in `course/research/batch-*.md`, then read the matching section. Done when every idea has a lesson and you know what that section already says, quoted or cited by heading.
4. **Sort every idea** with one intake label. For **duplicate**, name the lesson section that already says it. For **conflicting**, rank the practices with the README's order; if the idea would change a course default (the "Default:" lines in "Where sources differ"), dispatch a fresh-context subagent to argue against the change and put its strongest point in the report.
5. **Write the report** to `course/research/batch-<next number>-<short-slug>.md`, in the shape of `batch-10-dec-2026-notes.md`:
   - a verdict table: note, label(s), "worth adding?" with a one-line reason;
   - findings by lesson, each with its label and a citation to the note's section (`Author § heading`);
   - out of scope, with a reason;
   - a recommended order of work.
6. **Map the notes.** Add a row per note to `course/note-map.md`: status `unused` with a pointer to the report for in-scope notes, `out-of-scope` otherwise. Files outside `notes/` get no row; the INTAKE-LOG date marks them reviewed. Lessons cite only `notes/`, so for an in-scope file outside it the report says it must be saved as a field note before it can be applied.
7. **Log the run.** Add one dated line to `course/INTAKE-LOG.md`: how many notes, the verdict counts, the report path, "awaiting approval".
8. **Check.** `python course/check_course.py` prints `course OK`.

Review is done when every file from step 1 has a verdict row, every in-scope idea has a lesson, a label and a citation, and the checker passes. End the turn with a short summary of the verdict table and ask which items to apply. The user's approval is the only way into Apply.
