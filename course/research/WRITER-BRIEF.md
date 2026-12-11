# Lesson writer brief (shared by all lessons)

You write one lesson of "AI 101", a course for a developer new to coding agents who uses it mostly as a reference. Output is ONE self-contained HTML file. No markdown version.

## Template
Read `D:\AI\Ideas_and_documentations_matt\course\06-verification.html` in full first. It is the model for structure, depth, tone and design. Copy its `<head>`, CSS and `<script>` verbatim, then change only content and these:
- kicker: `AI 101 · Lesson N` (no "of 10")
- `<title>` and `<h1>`
- the `.tldr` (4 items) and the `.track` gauge: 4–5 stations that show this lesson's process, plus a `.loop` line and `.trackcap` (drop the `.vv` box unless it fits)
- nav anchors to match your sections
- the checklist arrays in the script, and the localStorage key: `ai101-lN-checks-v1` (N = lesson number or `a`)
- the `srcs` array (sources)
Add a small "← Course index" link to `index.html` and prev/next lesson links at the bottom (`NN-slug.html`, filenames below).

Section order: TL;DR → Checklist (before you start / before you call it done) → Why → topic sections (each technique gets a concrete example from the notes) → Worked examples → Pitfalls → Where sources differ → In Claude Code → Quick exercise (Cadence, ~15 min) → Sources.

## Content rules
- **Source material:** start from the digests in `D:\AI\Ideas_and_documentations_matt\course\research\batch-*.md` (all 9). Use grep to find your lesson's `### L<N>` sections in every digest, plus anything else on your topic. Read the digest caveats at the bottom of `course\PROGRESS.md`.
- **Check every number, quote and prompt against the original note** in `D:\AI\Ideas_and_documentations_matt\notes\` before using it. The digests were written fast and some figures or section names are wrong. If a note disagrees with the digest, trust the note. If you can't find it in a note, don't use it.
- **Depth beats brevity:** every key point gets a concrete story, number, prompt or template. Match lesson 6's density, about 30–40 KB of HTML.
- **When sources disagree:** Anthropic and Addy Osmani win by default, and the disagreement goes in "Where sources differ".
- **Material not from the notes:** mark it `⚠️ Not from your notes`.
- **Claude Code** appears only in the "In Claude Code" section. Everywhere else, write tool-agnostic.
- **Exercise:** uses Cadence, the reader's own learning app. It runs with `npm run db:migrate; npm run db:seed; npm run dev` at http://localhost:5173 and has courses and progress tracking.
- **Sources:** each one shows the note's path as text, because links to notes won't resolve when hosted. Use reference-style source keys like `[a]`, as lesson 6 does.
- **Scope:** stay inside your lesson and point to other lessons by number and link instead of repeating them.
- **Notes:** never edit anything under `notes/`.
- **Style:** plain, short sentences in your own words. No marketing tone.

## Lesson files (for cross-links)
00-how-agents-work.html · 01-workshop-setup.html · 02-idea-to-spec.html · 03-planning.html · 04-tdd.html · 05-implementation-loop.html · 06-verification.html · 07-code-review.html · 08-shipping-and-validation.html · 09-evals.html · 10-staying-the-engineer.html · a-agent-theory.html · index.html

## When done
Open the file and check that it is valid: every tag is closed, the script parses, and the anchors match the nav. Reply with ONLY the file path, its size, and any claim you couldn't verify and therefore left out or marked.
