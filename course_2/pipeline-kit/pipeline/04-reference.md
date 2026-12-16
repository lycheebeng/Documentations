# Step 04: Reference page (how-to and look-up)

Read `pipeline/00-rules.md` first.

**Input:** `stages/<stage>/facts.jsonl`, plus the finished `tutorial.md` so this page doesn't contradict it.
**Output:** `stages/<stage>/reference.md`.

This is the page you open **mid-project** with a task in front of you. It doesn't teach or motivate; it tells you what to do.

Shape, in this order:

1. `## Before you start`: a checklist of 3–6 items, each `- [ ] <action>` with tags.
2. `## Before you call it done`: a checklist of 3–8 items.
3. `## Decision rules`: "If <situation>, then <action>" lines, each with tags. These are the thresholds and numbers (3 rounds, 2 PRs, and so on).
4. `## In Claude Code`: recipes. Each is a one-line goal with tags, then a code block (a file, a command or a prompt) copied or adapted from a fact's quote. Adapting means filling in placeholders only.
5. `→ Study it: tutorial.md` (navigation, no tag).

Rules:
- Each line must work on its own, since readers jump in mid-page. No "as above".
- Imperative voice, one action per line.
- Every content line ends with fact tags. Recipe code blocks need none, but the line above each one does.
