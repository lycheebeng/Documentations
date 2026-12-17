# Apply approved intake items

Run only for the items the user approved from an intake report. Everything else stays as it is.

1. **Find each item's place.** Read the target section in `course/md/<lesson>.md` to see the surrounding text, then edit the same section in `course/<lesson>.html`. The HTML is the source; `md/` is regenerated in step 4.
2. **Edit by label**, following the course rules in `course/README.md`:
   - **new**: add it in the lesson's existing section shape, in your own words, with a concrete example (story, number, prompt or template) from the note.
   - **better**: replace the weaker text; keep its citations if they still support it.
   - **duplicate**: add only the source key to the existing claim.
   - **conflicting**: add a paragraph to "Where sources differ" with a `Default (<source>):` line chosen by the README's ranking, or marked *unresolved*.
   Every claim cites a source key `[k]`; add the note to the lesson's `srcs` array (`["k","Title","Author, Mon YYYY","../notes/…"]`) with a key unused in that lesson. Append new checklist rows to the end of `before` or `done`: ticks are stored by row index. For an approved item whose source is outside `notes/`, first write it up in your own words as `notes/field-notes/<slug>.md` (frontmatter `title`, `date`, `source: <repo path>`) and cite that.
3. **Unmap cited notes.** Remove the `course/note-map.md` row of every note that a lesson now cites.
4. **Rebuild and check**, from `course/`:
   - `python build_markdown.py`
   - `python build_checklists.py`, if any `before` or `done` row changed
   - `python check_course.py` prints `course OK`
   - `python build_markdown.py --check` exits 0
5. **Log it.** Update the run's line in `course/INTAKE-LOG.md`: which items were applied, and to which lessons.
6. **Open a PR for review.** Create a branch `intake-<report slug>-<lessons>` from the current branch, commit, push, and open a PR with `gh pr create --base <the branch you started from>`, so the diff holds only this apply. The body lists each applied item (report finding → lesson section) and anything not applied, with the reason, and shows the checker output.

Done when every approved item is in its lesson with a citation, the checker passes, `md/` is fresh and the PR is open. Reply with the PR link and the lessons changed.
