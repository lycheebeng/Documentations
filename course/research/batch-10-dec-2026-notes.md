# Batch 10 digest: notes added in December 2026 (intake review)

The eight notes `check_course.py` reported as neither cited nor mapped. Each idea is sorted with the intake labels from the course README: **new**, **better** (replaces weaker text), **duplicate** (adds only a source link), **conflicting** (goes to "Where sources differ") or **out of scope**. No lesson is changed yet; this is the report to approve.

## Verdicts

| Note | Verdict | Worth adding? |
|---|---|---|
| `notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md` | new + conflicting | **Yes, high.** Concrete, Claude Code–specific, one running example; touches lessons 2, 3, 5, 6, 10 |
| `notes/X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md` | new + conflicting | **Yes, high.** Best diagnostic framing of loop failures in the notes; lessons 0, 5, 6 |
| `notes/field-notes/tla-plus.md` | better | **Yes.** Expands lesson 6's one-row TLA+ mention into a usable how-to |
| `notes/field-notes/app-verification-setup-checklist.md` | better | **Yes, small.** Turns lesson 6's "seeded test account" into a setup checklist |
| `notes/field-notes/dynamic-workflows.md` | duplicate + better (one part) | **Partly.** Lesson 3 already has the six patterns; only the finder/checker prompts are new |
| `notes/X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md` | mostly duplicate | **Low.** Written for knowledge workers, not coding; three small eval details only |
| `notes/X/Lauren/2026-11-18-lauren-tan-let-ai-work.md` | better (source swap) | **Yes, trivial.** English text of the Chinese PDF lessons 3–5 already cite |
| `notes/field-notes/sample.md` | out of scope | No. Empty file |

## Findings by lesson

### L0 How agents work
- **New.** Three layers, asked in order when an agent fails: harness (*can it do the work?*), loop (*did it prove the work?*), graph (*what happens next?*). The first "no" is the next fix. A symptom table maps each failure to its layer, e.g. "retries things it already tried → harness (memory)", "retries burn budget on the same error → loop (exits)". (Mori § 1, § 5)
- **New.** "Harnesses rot": every rule was added for a weakness of some model. On each model upgrade, remove each rule on a branch and rerun test tasks; delete it if results hold. Pairs with lesson 10's `prompt-audit`. (Mori § Harnesses rot; Addy § 10 `/doctor prompt-audit`)

### L1 Workshop setup
- **New.** "Write every rule twice": once as guidance in CLAUDE.md, once as a check the agent can't get around (lint rule, CI, permission). Example: "UI never queries the DB" plus a lint that fails if `src/ui/**` imports `src/db/**`. (Mori § Write every rule twice)
- **Duplicate.** Build skills from a finished task ("turn what we just did into a skill… every mistake I corrected you on"), and test a skill in a fresh session. Lesson 1 covers skill writing; add as a source link only. (Greg § 3)

### L2 From idea to spec
- **New.** Describe the *feeling* of the result, not the stack ("carving should feel fast, big jumps should feel huge"); priorities let the agent make the many small decisions itself. Ask for a recording or demo, which forces the agent to use the app. (Addy § 1)
- **Duplicate.** "Can't write that first paragraph? Ask Claude to interview you" (lesson 2 grilling). Greg's brief template (Goal / Context / Done looks like / Avoid / Check your work / ask me questions first) is a close match to the spec shape already taught. Source link only. (Addy § 1; Greg § 1)
- **New.** Decide matters of taste in an artifact with sliders ("three cameras… sliders for anything you had to guess, and a button that copies my choices as a prompt"). (Addy § 4)

### L3 Planning
- **Conflicting.** Addy: "When models were weaker, we figured out how to break work into small pieces, and it's stuck… ask for the whole build." Lesson 3 teaches slicing into small verifiable tasks. Reconcile in "Where sources differ": ambition in the *ask*, slicing still in how the agent works and how you review. Addy is a tie-breaker source, so this needs a fresh-context counter-argument before any default changes. (Addy § 1)
- **New.** Mori's "Building the graph first" mistake: start with one harness and one loop, collect traces, and only split into nodes when traces show it. Agrees with lesson 3's "size the process to the work". (Mori § 7, § 6 step 4)

### L5 The implementation loop
- **New, high value.** Three honest exits: SUCCESS (evidence says done), BUDGET (turns/tokens/time), STALL (same result twice). Stall is the one people forget. "12 → 7 → 4 → 4 → 4 failing tests: stalled, change the plan." (Mori § Three honest exits)
- **New.** Feedback, not verdicts: report EXPECTED / SAW / FENCE / DEAD ENDS instead of "red"; DEAD ENDS stops attempt three repeating attempt one. (Mori § Feedback, not verdicts)
- **New.** Loop ladder L0–L5 (agent loop → verify → review → session → triggered → improvement) and six loop pathologies (spinning, oscillating, goal drift, reward hacking, premature done, context rot) with their cause. Check overlap with Addy's autonomy levels already in lesson 5 before adding. (Mori § The loop ladder, § Loop pathologies)
- **New.** Project instructions that say when to interrupt you ("If it's easy to undo, make the call and tell me. Save format or merge: ask first"). `NOTES.md` kept on long tasks and re-read after compaction; keep the *why* of odd decisions in CLAUDE.md (the `clawdmus` save key story). (Addy § 2, § 9)
- **Duplicate.** Worktree tips (`.worktreeinclude`, own port and DB per worktree), cloud sessions, `/schedule` nightly runs. Lesson 5 already has `.worktreeinclude`; add the per-worktree port/DB tip and source link. (Addy § 7, § 8, § 10)

### L6 Verification
- **Better, top pick.** "Build the app so Claude can use it": seeded randomness, steppable clock, headless runs (36 runs in 10 s). Then `/goal` with a measurable target, what must not change, and "don't let Claude touch the test". (Addy § 3)
- **Better.** Setup checklist: seed script covering empty/full/error/permission states, one-step reset, a test user per role, a dev-only state-shortcut page, and the run command in CLAUDE.md. Replaces the single "seeded test account" line. (field-notes/app-verification-setup-checklist)
- **Better.** TLA+ how-to: states/actions/invariants/counterexample table, the Finish → Restart race that loses a score, "you decide the invariants, the agent drafts them", and always reproduce a counterexample in the real app before fixing. Use property tests first; TLA+ when bugs come from ordering. Expands lesson 6's formal-verification row. (Addy § 6; field-notes/tla-plus — its TLA+ sample is marked as not run in TLC)
- **New.** Evidence ladder: deterministic > observed > independent reviewer > self-report. "A loop is only as strong as the weakest thing it accepts as proof." (Mori § Not all evidence is equal)
- **Better.** Finder/checker prompts: finder reports Where/Steps/Expected/Actual/Evidence; one fresh checker per finding must reproduce with *its own* evidence or the finding is dropped. Lesson 7 names "verifiers that disprove findings" but has no prompt. (field-notes/dynamic-workflows § Finder and checker prompts; Addy § 5)

### L7 Code review
- **Conflicting.** Lauren Tan (quoted by Mori): adversarial review is "mostly a waste of tokens… far better to use those tokens on empirical combined with formal verification." Lesson 7 teaches fresh-context reviewers and verifiers. Belongs in "Where sources differ"; Anthropic/Addy default (use a fresh-context reviewer) stays. (Mori § The loop ladder, L2)
- **Duplicate.** "Give a reviewer almost nothing: feed it the app and ask it to break it"; `/code-review` on a diff. Source link only. (Addy § 5)

### L9 Evals
- **Duplicate, three small additions.** Lesson 9 already has binary grading, held-out cases and judge calibration. Greg adds: read ~30 real sessions and label pass/fail *before* writing tests; run each case three times and look at the spread; write cost and time next to every score. Low priority; Greg is a general-audience source. (Greg § 4)

### L10 Staying the engineer
- **New.** "Ask what Claude was missing": when you have to step in, fix the setup so the next run goes further; when a bug gets past you, ask which check should have caught it and add it with the fix. (Addy TL;DR, § 10)
- **Duplicate.** `taste.md` built from rejections, and a reviewer agent that reads it. Overlaps lesson 10's taste material. (Greg § 5)

## Out of scope
- `notes/field-notes/sample.md`: empty placeholder.
- Greg's Grok Bot setup, morning-email briefings and plan-stacking advice: not about building software.

## Recommended order of work (if approved)
1. Lesson 6: app-verification setup + "build the app so Claude can use it", TLA+ how-to, evidence ladder, finder/checker prompts.
2. Lesson 5: three exits, EXPECTED/SAW feedback, pathologies table.
3. Lesson 0: harness/loop/graph diagnosis; lesson 1: "write every rule twice".
4. "Where sources differ" entries: whole build vs. slicing (L3), adversarial review vs. checks (L7).
5. Swap lessons 3–5 Lauren citations from the PDF to the English note.
6. Source links only for the duplicates.
