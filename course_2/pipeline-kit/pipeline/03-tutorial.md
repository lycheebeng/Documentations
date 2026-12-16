# Step 03: Tutorial page (reduce step, learning track)

Read `pipeline/00-rules.md` first.

**Input:** `stages/<stage>/objectives.md` and `stages/<stage>/facts.jsonl`. Nothing else.
**Output:** `stages/<stage>/tutorial.md`.

This is the page you **study once**, in order. It teaches. Look-ups belong in `reference.md` (step 04).

Shape:

1. `# <Stage>: tutorial`, then 2–3 lines on what the reader will be able to do. Cite the facts that motivate it.
2. One section per objective, headed `## O1. <objective>`, in objective order. In each section:
   - The idea in 2–5 short paragraphs or bullets, each ending in fact tags.
   - At least one concrete example (a number, a story, a command or a template) taken from a fact.
   - **Check:** the check from `objectives.md`, restated, with the facts it tests.
3. `## Where sources differ`: conflicts between facts. State which side is the default and why (grade, then source, then recency), citing both sides. If there's no conflict, write one cited line saying the sources agree.
4. `## Recall`: 3–5 questions answerable only from this page. Each cites the fact that holds the answer. Put the answers in a collapsed `<details>` block.
5. `→ Next: reference.md` (navigation, no tag).

Rules:
- Every content line ends with fact tags (`[f03]`). The gate fails the page otherwise.
- Use only facts whose `objective` matches the section, or `-` facts that clearly fit. Don't pad.
- Mark grade C facts in the text ("a talk summary reports…") so the reader knows how much weight to give them.
- If an objective has under 2 facts, say so in its section (with an `⚠️` line) and don't fill the gap from memory.
