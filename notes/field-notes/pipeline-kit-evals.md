---
title: "Measuring a prompt change in the course_2 pipeline kit"
date: 2026-12-17
tags: [evals, prompts, scorer, golden-set]
source: course_2/pipeline-kit/README.md
---

# Measuring a prompt change in the course_2 pipeline kit

Written up from `course_2/pipeline-kit/README.md` (sections "Measuring a prompt change" and "Known limits"), so lessons can cite it.

## The loop

The kit keeps 5 golden notes in `evals/golden.json`: 4 extraction cases, each with must-have keyword groups, `must_not` traps and a grade cap, and 1 intake case that must come out `excluded`.

1. Edit one prompt (for example `02-extract.md`) and write down what changed.
2. Run only the changed step, only on the golden notes, into a scratch file instead of the real stage file.
3. Score it: `python course_2/pipeline-kit/gate.py eval <scratch facts.jsonl> --label extract-v2`.
4. The score is appended to `evals/history.tsv` (label, file, recall, failures). Compare it with the previous line. Keep the change only if recall rose or failures fell, and nothing else got worse.

## Testing the scorer itself

- Baseline `v1`: recall 16/16, 0 failures.
- A deliberately degraded copy (half the facts removed, C grades raised to A) scored 13/16 with 5 failures. So the scorer does catch a regression.
- But golden note g1 still scored 7/7 with half its facts removed: that case is too easy to tell good output from bad.
- The golden set and the v1 facts came from the same session, so 16/16 is optimistic.

## Takeaway

Before trusting an eval to judge prompt changes, break the output on purpose and check the score drops. A case that still passes on broken output is not testing anything.
