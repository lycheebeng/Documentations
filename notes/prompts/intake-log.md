# Prompt intake log

One line per note checked by the `prompt-intake` skill (`.github/skills/prompt-intake/SKILL.md`), run by the prompt-intake job in `.github/workflows/pipeline.yml` on every push to main that adds notes.

2026-12-19  all 115 notes in notes/  first full scan, ~90 candidates; see suggested-prompts.md "What was filtered out"
2026-12-19  notes/X/AddyOsmani/2026-12-18-testing-for-coding-agents.md  found 2, added 1 (10) | dropped: "$100 order should cost $100, $101 → $90.90" is an example of a spec, not a prompt
2026-12-19  sweep of all notes for prose prompts (no new notes since last run)  found 3, added 1 (4) | added: notes/X/AddyOsmani/2026-08-27-do-you-need-a-software-factory.md issue-to-draft-PR loop | dropped: notes/claude/blog/2026-07-24-the-new-rules-of-context-engineering-for-claude-5-generation-models.md two system-prompt lines quoted as then/now examples; notes/claude/blog/2026-09-28-building-with-claude-sonnet-5-5.md verify-before-done system-prompt text for API builders, not a user prompt
2026-12-22  "Claude Opus 5.6" prompt screenshot (author unknown, no note file)  found 17, added 3 (5, 5, 10) | dropped: shape, plan_first, verify, long_runs, report and similar overlap with sections 3-5 and 7; audit ("top 10 issues" after every task) invites padding; role and start only make sense inside the full prompt
2026-12-22  notes/online_resources/how-to-use-first-principles-thinking.md  found 0, added 0 | dropped: none; the "Rule:" quotes are advice to the reader, not prompts to send to an agent
