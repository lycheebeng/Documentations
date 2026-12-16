# Step 05: Citation-support judge (semantic gate)

Run this in a **fresh session**, not the one that wrote the pages: a writer is a poor judge of its own work.

**Input:** `stages/<stage>/tutorial.md`, `reference.md` and `facts.jsonl`.
**Output:** a report in chat, plus fixes in a later step. This step never edits the pages.

For every line that has fact tags:

1. Look up each tagged fact's `quote`. Ignore its `claim`, since the claim is the writer's paraphrase and may already be wrong.
2. Judge the line against the quotes alone:
   - **supported**: the quotes say it.
   - **partial**: the line adds a detail, number, scope or certainty the quotes don't have. Name the extra part.
   - **unsupported**: the quotes don't say it.
3. Also flag any line that presents a grade C fact as settled.

Report only partial and unsupported lines, as a table: `file:line | verdict | the extra or missing part | suggested fix`. End with counts: supported / partial / unsupported.

The stage passes when it has 0 unsupported lines and partial lines make up under 5% of the total.
