# Prompt: build the reference library in course_2

> Draft for review. Edit anything, then tell me to run it.

## Goal

Build a **reference library** in `course_2/` as static HTML, in the same style as `course/`. I open it while building a project to answer "how do I…" and "what should I…" questions, and I can also read it straight through.

## Inputs and limits

- **Source:** the ~100 notes in `notes/`. They are **read-only**: never change, move or delete anything there.
- **Reuse:** `course_2/pipeline-kit/` (fact extraction, `gate.py`, eval set) where it fits. Don't rebuild what it already does.
- **Don't use as sources:** `course/` pages or `course/research/batch-*.md`. They are already summaries of the notes.
- **Privacy:** no private project details (names, paths, client info) appear in library pages.

## Steps (stop and report after each ⏸)

1. **Demand.**
   - Read my Claude Code session transcripts in `~/.claude/projects/*/*.jsonl`.
   - Pull out the questions I asked and the places I got stuck or repeated myself while building.
   - Rank them by how often they come up (top tasks).
   - Freeze about 30, in my own wording with project details removed, into `course_2/findability-questions.md`. Keep this file local; don't commit it.
   - Write no library page before this file exists. ⏸ *I review the questions.*

2. **Structure.**
   - Card-sort the notes into topics, and build a second tree by clustering.
   - Test both trees against the frozen questions: which one puts each answer where I'd look first?
   - Propose the winning topic tree, a glossary (one name per concept), and a note → topic map. Every note is mapped at least once, or excluded with a reason.
   - List the gaps: questions I asked that no note answers. ⏸ *I approve the tree and choose which topics come first.*

3. **First slice: 2 topics.** Each topic page has:
   - an explanation (why), a how-to (steps) and a reference checklist;
   - a "Where sources differ" section;
   - an "as of" date;
   - the list of notes it uses, with a link to each.

   For the source rules, run the experiments in the next section.

4. **Check.**
   - Write or extend a checker script for: working links, every note covered, every page dated and sourced.
   - Run the findability test and the spot-check below. ⏸ *Report the results and recommendations; I decide whether to scale up.*

5. **Scale.** Build the remaining topics in the order I chose, re-running the checker after each batch.

## Settle by experiment (prototype, measure, recommend)

| Choice | Experiment | Measure |
|---|---|---|
| Sourcing level | Build one topic at **Light** (note links per section) and at **Medium** (claim-level links for numbers, commands and strong claims) | Build effort vs unsupported claims found by a fresh-agent spot-check |
| Topic tree | Hand-sorted vs clustered | Share of the frozen questions placed correctly |
| Page shape | One long page per topic vs separate explain and reference pages | Clicks to the answer |
| Search | Pagefind vs no search | Questions answered within 3 clicks or one search |

## Verify

- Check tool-specific claims (hooks, skills, settings, commands) against the current official Claude Code docs at code.claude.com. Correct any outdated claim and note that it differs from the note.
- Check numbers and strong claims against the note. When the note is a summary (for example in `youtube/`), check against its `source:` URL.
- Mark anything that doesn't come from my notes as such.

## Left to me (don't decide these)

- Visual style.
- Which topics to build first.
- Whether to include non-coding notes, such as `Stanford_AI`.
- How much the library is for reading versus lookup.

## Done means

- A **fresh agent that didn't write the pages** answers ≥ 90% of the frozen questions within 3 clicks or one search, using only the library.
- A fresh-agent spot-check of 30 random claims finds ≤ 1 that its source doesn't support.
- The checker script passes.
- `git status notes/` shows no changes.
