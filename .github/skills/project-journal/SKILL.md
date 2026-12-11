---
name: project-journal
description: Records and summarizes what was done in an AI project, why, the expected output, alternatives considered and why this path was chosen. Use after completing a step, making a design/tech decision, or when the user says "log this", "journal", "summarize what we did", or is preparing to explain the project in an interview.
---

# Project Journal

Maintain an interview-ready log of the project in `docs/JOURNAL.md` (create `docs/` and the file if missing). Append new entries at the bottom; never rewrite old ones except to fix errors or update `Actual outcome`.

## When to run
- After finishing a meaningful step (feature, model/library choice, data pipeline, prompt design, eval, deployment).
- When a design or technology decision is made.
- On request: "log this", "summarize progress", "interview prep".

## Procedure
1. Gather facts from the current conversation, changed files, and test/run output. Do not invent results; if an outcome isn't verified, write "Not yet verified".
2. If the "why" or "alternatives" aren't evident, ask the user briefly (ask_user) rather than guessing.
3. Append an entry using the template below.
4. Update the `Summary` table at the top of the file (one row per entry).
5. Report the entry title and file path in one or two lines.

## Entry template

```markdown
## [YYYY-MM-DD] <Short title>

**What was done:** <1-3 sentences; files/components touched>

**Why (problem / goal):** <the problem this solves and how it fits the project>

**Expected output:** <what should happen / be observable if it works>

**Actual outcome:** <what happened, with evidence: test result, metric, output; or "Not yet verified">

**Alternatives considered:**
| Option | Pros | Cons |
|---|---|---|
| <alt 1> | | |
| <alt 2> | | |

**Why this path:** <decision rationale tied to constraints: cost, time, data size, latency, simplicity, accuracy, learning value>

**Trade-offs / risks:** <what we gave up, known limitations, what could go wrong>

**Evidence:** <metrics, eval scores, cost, latency, token usage; before/after if something changed; commit/files: `<hash or paths>`. Write "None yet" if absent>

**AI concepts demonstrated:** <e.g. RAG, embeddings, prompt engineering, fine-tuning vs. in-context, evaluation, guardrails>. Define each term in one plain sentence the first time it appears in the journal.

**Interview talking point:** <one or two sentences you could say aloud>

**Likely follow-up questions:**
1. <e.g. "Why not fine-tune instead?"> - <short answer>
2. <e.g. "How would this scale?"> - <short answer>
3. <e.g. "What would you do differently?"> - <short answer>

**Next steps:** <follow-ups>
```

## File header (create once)

```markdown
# Project Journal

## Summary
| Date | Title | Key decision |
|---|---|---|

---
```

## Quality bar
- Be specific: name the actual library, model, parameter, or dataset used.
- Alternatives must be real options someone would plausibly choose, with an honest reason for rejection.
- Prefer concise, plain language the user can explain from memory.
- Include failures and pivots; they are strong interview material.

## Failures and pivots
When something broke or the approach changed, add an entry titled `[date] Pivot: <what>` using the same template, with "Why (problem / goal)" describing what failed and "Why this path" describing the new direction. Do not hide failures.

## Summary mode
If asked to "summarize the project", read `docs/JOURNAL.md` and produce: problem statement, architecture overview (Mermaid diagram, kept current), top 5 decisions with rationale, results, lessons learned, and likely interview questions with short answers. Save to `docs/INTERVIEW_SUMMARY.md` if the user wants it persisted.

Support audience modes from the same journal:
- **Pitch (1 min):** problem, approach, result, one standout decision.
- **Walkthrough (5 min):** architecture, key decisions with alternatives, results, lessons.
- **Deep dive:** per-decision trade-offs, evidence, failures, scaling and improvement ideas.

## Decision records
For major decisions (model, architecture, data strategy), also create `docs/decisions/NNNN-<slug>.md` with Context, Options, Decision, Consequences, and link it from the journal entry. Keep minor steps in the journal only.

## Honesty check
On "audit journal" or before summarizing, list every claim with "Not yet verified" or "None yet" evidence and flag it, so unsupported claims aren't presented in an interview.
