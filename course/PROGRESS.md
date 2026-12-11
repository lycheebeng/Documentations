# Course progress (on hold)

Last updated: 2026-12-09. Paused at the user's request until their token limit resets.

## Done

- **Lesson 6 (Verification), draft v2**: `06-verification.md` is the source and `06-verification.html` is generated from it.
  - Published as the artifact "AI 101 Verification", slug `57976dec-d771-48c7-9f3d-123bcbb00ce2`, version `1796814653-08b8`, private.
  - It is the template for every other lesson: its shape, its depth and its 21 reference-style sources.
- **README.md rules updated**:
  - The lesson shape.
  - Depth before brevity: condense, don't append.
  - Per-batch research digests go in `research/`.
- **`research/` folder** created. It's empty.

## Done: research digests (2026-12-09, Sonnet, all 9 written)

All 9 digests are in `research/`. The lessons will be written on Opus. Next is step 2 below.

| Batch | Output file | Notes covered (under `notes/`) |
|---|---|---|
| 1 | `research/batch-1-anthropic-blog-a.md` | `claude/blog`, from `04-10…` to `09-28-automating-eval…` (11 files) |
| 2 | `research/batch-2-anthropic-blog-b.md` | `claude/blog`, from `09-28-building-with-sonnet-5-5…` to `11-24-the-work-after-you-open-a-pr` (10 files) |
| 3 | `research/batch-3-articles-crashcourse.md` | `claude/article` (4), `online_resrouces` (3), `notes_for_crash_course` (15), `X/Lauren` (1 PDF) |
| 4 | `research/batch-4-addy-a.md` | `X/AddyOsmani`, from `03-21` to `07-21` (12) |
| 5 | `research/batch-5-addy-b.md` | `X/AddyOsmani`, from `08-03` to `12-08` (12) |
| 6 | `research/batch-6-youtube-a.md` | `youtube`, the first 12 in alphabetical order ("AI Agents - The Most Valuable Skill" … "Is the Agent Harness Dead") |
| 7 | `research/batch-7-youtube-b.md` | `youtube`, the last 11 ("Jev CEO" … "Lance Martin") |
| 8 | `research/batch-8-stanford.md` | `Stanford_AI`, lectures 02–13, plus a proposed reading order for track A |
| 9 | `research/batch-9-github-repos.md` | `github_repositories` (all of it), plus a skill map: which skill pack covers which practice |

Skip the `.html` duplicates in `claude/blog`.

**Digest format**:

1. **Sources**: what each file says, and which lessons it feeds.
2. **Findings by lesson** (L0–L10, LA, and UI for batch 9). Each bullet gives the practice, a concrete example, number, prompt or template, and the note's path and section.
3. **Disagreements** between sources.
4. **Out of scope**.

Each agent replies with only the path, the line count and its top 5 findings.

## Next steps (when resuming)

1. Relaunch the 9 digest subagents as set out in the table above.
2. Check the digests for coverage gaps.
3. Write lessons 0–5, 7–10 and A in the same shape and depth as lesson 6, possibly with one writer subagent per lesson. Update lesson 6 if the digests add anything.
4. Generate the HTML for each lesson and publish them as artifacts.
5. Afterwards, build the `course-intake` skill, which logs to `INTAKE-LOG.md`.

## Open questions for the user

- Is lesson 6's depth right as the template for the other lessons?
- Should the course stay markdown-first, with HTML generated from it, or switch to HTML only?

## Digest caveats to check before writing lessons

- Batch 2: the first five notes' bullets were written from the agent's compacted memory, not a re-read. Spot-check their quotes and section headings against the sources.
- Batch 4: conflicting figures. The Anthropic learning gap appears as "17%" in one note and "17 points" in another, and Shaw/Nave appears as 73% in one and nearly 80% in another. The browsers note is out of scope.
- Batch 8: section names for lectures 02, 03, 05, 06 and 07 were written from memory and may not match the real headings. Benchmark numbers are speaker claims.
- Batch 7: the citations and figures were not re-checked against the notes. Verify every number before using it.
- Batch 3: Lauren's PDF is in Chinese and was read with pdftotext, so its quotes are the agent's translations. Some section labels were written from memory.
- Batch 1: the citations are approximate and the figures were not re-checked. Coverage of L4 (TDD) is thin.
- Batch 9: the notes are auto-generated catalogues, so the findings are what skills claim to do, not proof that they work. ECC was skimmed, and long tables and the folder READMEs were not fully read.
- Batch 5: quotes and section names were not re-checked. Several numbers are Anthropic's own reports.

## 2026-12-10: the user chose HTML

- The user said "proceed to create html format", so the new lessons are written straight to HTML with no markdown version. `06-verification.md` remains as lesson 6's old source.
- `index.html` has been built, and lesson 6 now links to the index and to lessons 5, 7 and 8.
- 11 Opus writer agents are writing `00-…html` through `10-…html` and `a-agent-theory.html`. Their shared brief is `research/WRITER-BRIEF.md`: lesson 6 as the template, figures checked against the notes.
- Next: check the pages, then publish the whole course as one multi-file artifact (index.html plus all lessons).

## 2026-12-10: course published
- All 11 lessons written (Opus), validated: script parses, nav anchors and cross-links resolve, storage keys unique.
- Published as one multi-file artifact "AI 101": slug a451e6ad-3d03-47c5-97dd-76569f522068, version 1796865009-1add, read: owner. URL https://claude.ai/artifact/MHsfxgwiWRD8CBAypF3apF
- Old single-page lesson 6 artifact (57976dec-…) is superseded; delete or leave.
- All lessons are 42–61 KB (target was 30–40). Trim later if they read long.
- Writers' unverified/left-out claims are listed in each lesson's "Where sources differ" or omitted; ⚠️ markers in L1 (hook config), L2 (ADR template), L3, L4 (skill-file details), L7 (receiving-review steps).
- Next: read-through by user; course-intake skill.

## 2026-12-11: changes from the research review
- Applied the 12 recommendations in `reports/AI coding agents course review.md` to every lesson: "How to learn" section (L0), security section and MCP vs CLI (L1), brownfield planning (L3), headless/CI runs (L5), extra checks (L6), slopsquatting and DORA (L7), disclosing agent work (L8), measuring (L10); recall boxes L3–L10; agent-off checks; capstone stages L2–L8; "Second read" tags on "Where sources differ"; 7 new checklist rows.
- New web sources use `w` keys and are marked ⚠️: they still need intake.
- New `build_checklists.py` generates `checklists.html`; `check_course.py` now checks recall boxes and allows http sources.
- The published artifact is now stale; republish when approved.
