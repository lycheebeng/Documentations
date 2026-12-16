# course_2: a measured synthesis pipeline over `notes/`

This folder turns the notes in `notes/` (read-only) into two kinds of page per project stage. Every claim is traced back to a note:

- **`tutorial.md`**: study once. It is built by backward design: objectives, then checks, then content.
- **`reference.md`**: open it mid-project. It holds checklists, decision rules and Claude Code recipes.

Built so far: one stage, `stages/verification/`. Scale to more stages only after the prompts score well on the eval set.

## The chain

```text
01-objectives ─► 02-extract ─► facts.jsonl ─► 03-tutorial ─┐
 (no notes yet)   (per note,     (gate 1:       04-reference ─┼─► gate 2 ─► 05-judge (fresh session)
                  query-focused)  verbatim                    │   (tags)    (does the quote support
                                  quotes)                     │              the sentence?)
06-intake (each new note) ─► note-map.md (gate 3: every note screened, reasons given)
```

| Step | Prompt | Writes |
|---|---|---|
| Shared rules | `pipeline/00-rules.md` | grades A/B/C, fact format, citation format, conflict rule |
| 1 | `pipeline/01-objectives.md` | `stages/<s>/objectives.md` |
| 2 | `pipeline/02-extract.md` | `stages/<s>/facts.jsonl` |
| 3 | `pipeline/03-tutorial.md` | `stages/<s>/tutorial.md` |
| 4 | `pipeline/04-reference.md` | `stages/<s>/reference.md` |
| 5 | `pipeline/05-judge.md` | a report (no edits) |
| 6 | `pipeline/06-intake.md` | a proposed `note-map.md` row, applied only after you approve it |

To run a step, start a Claude Code session in the repo and say: "Follow `course_2/pipeline-kit/pipeline/02-extract.md` for stage verification, notes: …".

## Gates (`python course_2/pipeline-kit/gate.py`)

1. **Facts**: every quote appears verbatim in its note, after markdown links, emphasis and whitespace are normalised. Every grade is A, B or C, and ids are unique.
2. **Pages**: every content line cites known facts as `[fNN]`, and the tutorial has a section for every objective.
3. **Note map**: every note on disk is listed, and every decision has a reason.

`python course_2/pipeline-kit/gate.py selftest` shows the gates catch broken input. Citation *support* needs judgment, so step 05 checks it, not the script.

## Measuring a prompt change

`evals/golden.json` holds 5 golden notes:

- 4 extraction cases, each with must-have keyword groups, `must_not` traps (for example, the sponsored Sonar passage) and a grade cap;
- 1 intake case that must come out `excluded`.

1. Edit a prompt, for example `02-extract.md`, and note the change.
2. Run the changed step on the golden notes only, writing to a scratch file instead of the stage file.
3. Score it: `python course_2/pipeline-kit/gate.py eval <scratch facts.jsonl> --label extract-v2`
4. Compare the new line in `evals/history.tsv` (label, file, recall, failures) with the last one. Keep the change only if recall rose or failures fell, and nothing else got worse.

Baseline: `v1`, recall 16/16, 0 failures. A deliberately degraded copy (half the facts removed, C grades raised to A) scored 13/16 with 5 failures, so the scorer does catch regressions.

## Living review

When a note lands in `notes/`, run `python course_2/pipeline-kit/gate.py init-map`; gate 3 fails until you do. Then run step 06 on the note. Intake screens it against the inclusion criteria, grades it, and sorts each idea into new, better, duplicate, conflicting or needs-new-objective. It proposes changes; nothing changes until you approve. `note-map.md` is the PRISMA-style record of what was identified, screened, included and excluded, and why.

## Known limits

- The golden set and the v1 facts came from the same session, so 16/16 is optimistic. Review `evals/golden.json` yourself; g1 is too easy (it still scored 7/7 with half its facts removed).
- Step 05 (the judge) has not been run on the verification pages yet.
- Gate 1 does not check quotes in PDFs.
- The optional RAG "ask my notes" mode is not built.
