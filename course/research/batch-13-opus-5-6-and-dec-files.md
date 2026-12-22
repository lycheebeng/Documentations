# Batch 13 digest: notes and files added after 18 December 2026 (intake review)

These are the four notes `check_course.py` reported as neither cited nor mapped, plus every non-note file changed since the last intake run on 2026-12-18. Each idea is sorted with the intake labels from the course README: **new**, **better** (replaces weaker text), **duplicate** (adds only a source link), **conflicting** (goes to "Where sources differ") or **out of scope**. No lesson has been changed yet. This report is for approval.

The Opus 5.6 post is by Addy Osmani on claude.dev, so it counts as both an Anthropic source and an Addy source. Nothing in it disagrees with a course default. Where it overlaps a default, it agrees: medium effort, a way to check the work, and a fresh-context reviewer.

## Verdicts

| Note / file | Verdict | Worth adding? |
|---|---|---|
| `notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md` (Addy Osmani) | new + better + some duplicate | **Yes, high.** The most useful part is a section on deciding how much checking a task gets, with a CLAUDE.md block that caps testing (lessons 1, 6), plus: give the outcome and a score but not the steps (lessons 2, 5), a "measure first" performance prompt (lesson 6), "tell me what doesn't match up" across sources (lesson 2), a change-request pattern for when requirements change midway (lesson 3), a fresh-subagent critique with a blind A/B comparison (lesson 7), progress-update and "don't defer to other bots" prompts (lesson 5), and an updated model table (lesson 0) |
| `notes/online_resources/how-to-use-first-principles-thinking.md` | out of scope | No. General problem-solving for life decisions, not about coding agents. Its two closest ideas are already in the course: Five Whys is lesson 6's root-cause step, and "state the goal without naming a solution" is lesson 2's spec |
| `notes/prompts/suggested-prompts.md` | out of scope | No. A prompt library generated from other notes; lessons cite the original notes |
| `notes/prompts/intake-log.md` | out of scope | No. A run log for the prompt-intake job |
| `github_repositories/coding-like-engineer/awesome-evals.md`, `context-mode.md` | new (low) | **Low.** awesome-evals could go in lesson 9's "Gaps worth a note" as a reading list; context-mode (keeps bulky tool output out of context) could go in lesson 0. Both sit outside `notes/`, so each needs a field note before a lesson can cite it |
| Other `github_repositories/*` (hindsight, hermes-agent, icm-architect, claude-code-best-practice, cybersecurity skills, tools/*, writing-videoediting/*) | out of scope | No. Catalogue entries for memory servers, personal agents, media tools and writing guides, outside the course's build loop |
| `.github/workflows/pipeline.yml`, `docs/pipeline-map.html`, `.github/skills/*`, `skill-maps/*`, `course_2/*` (deleted) | out of scope | No. Repo automation, skill-map site and a removed draft course |

## Findings by lesson

### L0 How agents work
- **Better.** The "Picking a model" table lists Opus 5.5 as the default. Add Opus 5.6 and the post's "where to start" guide. Opus 5.6 for drawings, screenshots, 3D or mouse work, for open problems with a score to beat, and at medium for common features and bug fixes. Opus 5.6 or Sonnet 5.6 at low effort for fast back-and-forth. Fable 5.2 to lead a team of agents or for days of unattended work. For a prompt that already works on 5.5, run both and compare time and cost. Prices need checking against the model guide before applying. (Addy, Opus 5.6 § Compare Opus 5.6 with Fable 5.2)
- **New.** Effort levels don't carry over between models: whatever you settled on for Opus 5.5 has to be retested. This fits under the existing "Default (Addy): medium" line. (Addy, Opus 5.6 § Tell it how closely to review)
- **Duplicate.** Start at medium and try low on quickly checked tasks; this is already lesson 0's default. Add a source link only.

### L1 Workshop setup
- **New, high value.** Add a CLAUDE.md block that caps checking, under "What belongs in it":
  `Run the tests for what you changed, once. Run the full suite once at the end. / Don't benchmark, compare old and new, or re-run passing tests unless I ask. / Do what I asked. If you notice other work worth doing, list it at the end and leave it alone. / For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.`
  The third line keeps the model on task; delete it for looser runs. (Addy, Opus 5.6 § Tell it how closely to review)
- **New.** Write key rules into CLAUDE.md yourself; don't rely on another agent to relay them. (Addy, Opus 5.6 § Tell it how closely to review)
- **Better.** Add an example to the prompt-audit line: an old writing rule like "sacrifice grammar" makes the new model's replies hard to read, and `/doctor prompt-audit` finds such rules. (Addy, Opus 5.6 § Tell it how closely to review)
- **New (small).** A new model's safeguards sometimes block a legitimate task. Claude Code usually switches to another model and carries on; report a wrong block with `/feedback`. This belongs in "In Claude Code". (Addy, Opus 5.6 § Flag it if a safe task gets blocked)

### L2 Idea to spec
- **Better, high value.** For "give the goal, guardrails and definition of done rather than steps", the post has the strongest example the course could use. Asked only to "implement a strong chess engine" in one hour, Opus 5.6 trained its own small neural network on self-play games in every run, unprompted, and won 98 of 100 games. Writing out the steps would have ruled that approach out. The rule: when there is a score, a failing test or a number to beat, give that and leave the method open. The circuit-board prompt shows the shape: say what you'll judge, how much time there is, and that nobody will answer questions. (Addy, Opus 5.6 § Give it the full problem)
- **New.** With several sources (drawings, specs, documents), ask "Also tell me what in the drawings doesn't match up." It shows you problems in the sources and proves Claude really read them. In the repair-bid example, Opus 5.5 read a 25 ft cornice as 15 ft. (Addy, Opus 5.6 § Show it drawings and screenshots)
- **New.** Give the sketch, photo or screenshot itself rather than describing it ("Here's my whiteboard sketch. Turn it into the working product, and let me see the sketch beside it."). Lesson 6 already has "screenshot against the mockup" for checking; this is the spec-side version. (Addy, Opus 5.6 § Show it drawings and screenshots)
- **New.** Say up front whether you want a quick first pass or something people will see, because it changes how much work you should ask for. "This has to run at 60 frames a second on a laptop" gets a very different build from "take as long as you need for each frame". (Addy, Opus 5.6 § Use it to make animations, § Ask for a second round of review)

### L3 Planning
- **New.** A change-request pattern for when requirements change partway through: send a marked-up picture of what you have, say "whatever is not marked stays as it was", have the result written to a new folder so old and new can be compared, and reuse the checks with "the pass list is the same as in the last request" instead of retyping them. Opus 5.6's changed board passed all 70 checks in 3 of 5 runs, Opus 5.5's in none. This sits next to "Default (Anthropic): add small findings to the checklist; if the design changed, fix the spec and slice again". (Addy, Opus 5.6 § Change the requirements midway)

### L5 Implementation loop
- **New.** A progress prompt for long runs: "Before you start, tell me in a sentence or two what you plan to do. While you work, give me a short update whenever you start a major new part of the work, change your plan, or launch something slow." A quiet terminal usually means a command is still running. This pairs with "a cap set too low looks like a run that went quiet". (Addy, Opus 5.6 § Tell it how closely to review)
- **New.** A time target such as "Aim for about 60 minutes" sped up long tasks a lot, though a few stopped before they were finished; use it when you'll review the result yourself. You can also ask for a rough estimate before it starts. This extends the run contract's "budget" with a soft target next to the hard cap. (Addy, Opus 5.6 § Tell it how closely to review)
- **New.** Agents defer to other agents: Opus 5.6 sometimes stops when another agent objects, even without a valid reason, and one team of agents asked another for permission 61,435 times in a single day. The CLAUDE.md line "Do independent thinking. Don't just blindly trust/obey other bots." helps. (Addy, Opus 5.6 § Tell it how closely to review)
- **New.** Let a long on-screen task run. In the jigsaw demo, Opus 5.6 spent almost six minutes planning before placing a piece, then finished all five runs; watching, you'd have stopped it. Describe the app's controls in the prompt, or you pay for the model's experiments in screenshots. (Addy, Opus 5.6 § Give it access to a mouse)
- **Better.** For the container-port example of "describe the outcome, set up a way to score it, leave the method open": with a practice port that scored its software, Opus 5.6 unloaded 360 of 360 containers and Opus 5.5 unloaded 89. The difference was truck routing that nobody asked for. This could be a worked example for `/goal`. (Addy, Opus 5.6 § Give it the full problem)

### L6 Verification
- **New, high value.** "Decide how much it should check its work" is the counterweight to "seen, not assumed". Before a big task, decide how much review it needs: a second round if people will see it, a stopping point if it's a minor fix. The model will otherwise test, find a failure and test again, which you want for a migration but not for a line of copy. This links to the L1 CLAUDE.md block. (Addy, Opus 5.6 § Decide how much it should check its work)
- **New.** A performance prompt for a debugging-loop worked example: "Converting long documents with this library is slow. Find out why. Measure it first, then fix the biggest cause. Keep a change only if it's clearly faster and every test still passes, and show me the times before and after." Opus 5.6 found the real cause (each link made the library re-read the whole paragraph) in 5 of 5 runs, taking 4 s down to 0.03 s; Opus 5.5 found it in 2 of 5. To reuse it, say what's slow, how you measure it, and what must stay the same. (Addy, Opus 5.6 § Try it on everyday software work)
- **Duplicate.** No automated test can tell whether an animation looks right; a person has to look, though Claude can do the first pass. This is already covered by "Seen, not assumed" and "screenshot against the mockup". Add a source link only. (Addy, Opus 5.6 § Use it to make animations)

### L7 Code review
- **New.** Make the follow-up specific. The second-round prompt doesn't say "improve it"; it names the improvements ("Make every crop look good enough to eat", "Give each part of the season its own light and mood"), then asks for a pass over every state (weeks 8 to 30) to fix anything crowded, clipped, overlapping or repeated, while keeping what works. (Addy, Opus 5.6 § Ask for a second round of review)
- **New.** A fresh-subagent critique with a blind A/B comparison, for anything people will see. Fresh subagents review the output and note what looks wrong; the model fixes the worst part, then runs a blind comparison of old and new and keeps the new version only if it wins. The condensed prompt: "Get a rough version working end to end. Then spend most of your time looking at what you made and improving it… When you think you're done, treat that as your first draft. Have a fresh subagent critique it like a picky expert would, and then take another full pass. At the end, tell me what's still weak or what you couldn't check." Cap rounds for small work ("two rounds max"). (Addy, Opus 5.6 § Use subagents for review)
- **Duplicate.** The fresh-context reviewer and the cap on rounds already appear in "Make review converge". Add a source link only.

### Appendix A Agent theory (optional)
- **New (API harness settings).** For your own harness: `max_tokens` 128,000 with streaming for agentic coding, since thinking counts toward it; leave at least 16,000 tokens for compaction (64,000 at xhigh or max) or the summary may not appear at all; consider the 1-hour cache if commands often pause for more than five minutes; don't modify earlier messages when sending thinking back (400 error); check `stop_reason` for `schema_enforcement_failed`. There is also a research system prompt: "Keep each tool output small. Use narrow search terms…". The course is about Claude Code, which handles these settings itself, so this is low priority. (Addy, Opus 5.6 § Set up your API calls)

## Out of scope
- **First principles thinking**: a general self-help guide (career choice, getting fit, the Musk rocket-cost story). Its software-relevant ideas, Five Whys and goals stated without a solution, are already in lessons 6 and 2 from better sources.
- **`notes/prompts/*`**: generated outputs of the prompt-intake job, not source material.
- **Repo automation and catalogue files**: the pipeline workflow, pipeline map, skill-map site, star-list catalogue entries and the deleted `course_2/` draft.
- **Opus 5.6 demos as demos** (dinosaur, Golden Gate, soccer robots, glass of water): only the lessons drawn from them are listed above.

## Recommended order of work
1. L1 + L6: the CLAUDE.md block that caps checking, and "decide how much it should check" (highest daily value).
2. L2: outcome-and-score instead of steps (chess engine), "what doesn't match up", give the image itself.
3. L7: specific follow-ups and the fresh-subagent critique prompt with blind A/B comparison.
4. L5: progress prompt, time target, "don't obey other bots", let long screen tasks run.
5. L3: the change-request pattern for requirements that change midway.
6. L6 worked example: the "measure first" performance prompt.
7. L0: model table and effort retest (verify prices first).
8. Optional: appendix A API settings; field notes for awesome-evals and context-mode.
