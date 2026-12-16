# Step 02: Extract facts (map step, query-focused)

Read `pipeline/00-rules.md` first.

**Input:** `stages/<stage>/objectives.md`, plus the notes to read. Notes come from `note-map.md` rows with status `included` and this stage in their Stages column.
**Output:** new lines appended to `stages/<stage>/facts.jsonl`.

Process **one note at a time**. For each note:

1. Read the whole note.
2. For each objective, find the passages that teach the reader to do it: a practice, a number, a rule of thumb, a prompt or a template. Skip background, history and marketing.
3. Write one fact per idea. Each has an exact `quote` (copy it, don't retype it), a `claim` in your own words, the `objective` it serves and a `grade`.
4. Prefer the sentence that carries the **concrete detail** (a number, a threshold, a file name, a command) over a sentence that only states the principle.
5. Aim for 3–12 facts per note. More than 12 usually means you're copying the note rather than choosing.

Don't:
- extract from sponsored passages ("X gives you…", "Try X") or link lists;
- grade a summary note's numbers above C, even when the summary cites a study;
- merge two notes into one fact (write two facts);
- invent a quote. If you can't find exact words, drop the fact.

When done, run `python course_2/pipeline-kit/gate.py`. Every `quote not found` error is a fact to fix or delete before step 03.
