---
title: "Dynamic workflows in Claude Code"
date: 2026-12-16
tags: [claude-code, workflows, subagents, orchestration]
source: notes/claude/blog/2026-06-02-a-harness-for-every-task-dynamic-workflows-in-claude-code.md
---

# Dynamic workflows in Claude Code

A dynamic workflow is many subagents run as a team, where Claude designs the team for the task in front of it.

- **Subagent:** one helper, one job, one report back.
- **Dynamic workflow:** a planned team of subagents with a structure, built for this one task.

Source: [A harness for every task: dynamic workflows in Claude Code](../claude/blog/2026-06-02-a-harness-for-every-task-dynamic-workflows-in-claude-code.md)

## How it works

- Claude writes a small JavaScript script on the spot that starts subagents (`agent()`) and combines them (`parallel()`, `pipeline()`).
- Each subagent has its own clean context; the script collects the results.
- Claude can choose the model for each subagent and run a subagent in its own worktree.
- If the run is interrupted, resuming the session continues where it stopped.

## The problem it solves

One Claude in one long chat hits three failure modes on big tasks:

| Problem | What happens |
|---|---|
| **Laziness** | Stops early, e.g. handles 35 of 50 items and says done. |
| **Self-preference** | Grades its own work too generously (same reason as "don't let Claude touch the test"). |
| **Goal drift** | Over many turns and compactions, the original requirements and "don't do X" rules get lost. |

A workflow avoids them: each agent gets a small, focused job in a fresh context, and different agents do the checking.

## The six patterns

| Pattern | Idea | Example |
|---|---|---|
| **Classify-and-act** | One agent sorts items, then each type goes to a different handler | Triage bug reports |
| **Fan-out-and-synthesize** | Split into many pieces, one agent each, then merge the results | "Rename User to Account everywhere" |
| **Adversarial verification** | A separate critic agent checks each agent's output | Verify every claim in a blog post |
| **Generate-and-filter** | Produce many ideas, then filter, de-duplicate and keep the best | Brainstorm feature ideas |
| **Tournament** | Several agents try the same task differently; a judge picks a winner | "Name this CLI tool, top 3" |
| **Loop until done** | Keep sending agents until a stop condition holds | "Until no new findings" |

### Example: why "disprove it"

Addy Osmani's prompt for stress-testing his game:

```text
Use a workflow to stress test all nine zones of the mountain: land
upside down, hit rails sideways, pause in midair. Delegate each finding
to a new agent that attempts to disprove it. Output only findings that
can be reproduced.
```

- **Bug hunters over-report.** An agent told to find bugs will find some: guesses ("might clip through the floor"), misreadings of intended behaviour, and one-offs that never happen again. Checking those by hand wastes your time and hides the real bugs.
- **A new agent does the disproving** because the finder believes in its own finding (self-preference). A fresh skeptic tries to make the bug *not* happen. A real bug survives; a guess or fluke gets dropped.
- **"Only findings that can be reproduced"** is the pass/fail rule for the skeptic: a fact, not an opinion. What comes back is a short list of real bugs, each with steps to reproduce it.
- This is the same maker/checker split as `/goal` and "don't let Claude touch the test": the one who makes a claim should not be the one who approves it.

### Finder and checker prompts

The checker does **not** get the same prompt as the finder. The finder's job is "go look for trouble"; the checker's job is "here is one claim, try to prove it wrong". Make the finder's report usable as the checker's input.

**Step 1: the finder reports in a checkable form** (steps, expected, actual):

```text
Play through all nine zones. Try: land upside down, hit rails sideways,
pause in midair.

For each bug, report:
- Where: zone and spot
- Steps: exact actions to trigger it, in order
- Expected: what should happen
- Actual: what happened instead
- Evidence: the log line, score, or screenshot that shows it
```

**Step 2: one fresh checker per finding**, given only the report, not the finder's chat:

```text
Someone claims this is a bug. Your job is to try to prove them WRONG.

Claim:
  Where: zone 3, the second rail
  Steps: hit the rail sideways at full speed
  Expected: rider grinds the rail
  Actual: rider falls through the floor
  Evidence: position log shows y = -40

Do this:
1. Follow the steps exactly and see what happens.
2. Try to explain it away: is it intended behaviour? Did the steps
   leave something out? Does it only happen once?
3. Give one verdict:
   - CONFIRMED: you reproduced it. Include your own evidence.
   - NOT A BUG: it's intended, or the claim misread what happened. Say why.
   - CAN'T REPRODUCE: you followed the steps and it didn't happen.
```

| | Finder | Checker |
|---|---|---|
| **Gets** | the whole thing and a list of things to try | **one** claim with steps |
| **Job** | find as many problems as possible | try to **disprove** this one |
| **Mindset** | "Something's broken somewhere" | "I don't believe this until I see it" |
| **Output** | a list of claims with steps | a verdict, plus **its own** evidence |

The key line is **"include your own evidence"**: the checker cannot just agree, it must reproduce the bug itself or the finding is dropped.

Notes:

- **"Fresh" means no knowledge of the finder's reasoning, not no knowledge of the task.** The checker gets the claim, the rule for what counts as a problem, and access to the code or app.
- **The checker only removes fake problems; it cannot find missed ones.** For that, use several finders with different angles, or a separate "what did the others miss?" pass.
- **Use both only when it is worth the extra work**: many findings, false alarms that are costly to chase, or important work (security, data loss, money, shipping). For two or three findings, check them yourself.

**In a workflow you don't write these prompts yourself.** Addy's one line ("delegate each finding to a new agent that attempts to disprove it") makes Claude write both. To tighten it, add the report format:

```text
Use a workflow to stress test all nine zones: land upside down, hit rails
sideways, pause in midair. Each finding must include steps, expected, actual
and evidence. Delegate each finding to a new agent that tries to disprove it
by following the steps itself. Output only CONFIRMED findings, with the
checker's evidence.
```

## How to use it

Ask in plain words, or include **"ultracode"** to make sure Claude builds a workflow:

```text
Use a workflow to go through all the notes in notes/X and check every
image link works. Fix the broken ones and report a table.
```

- **Budget:** "use a workflow, keep it under 50k tokens" caps the cost.
- **Quick workflow:** it can be small, e.g. "quick workflow: have 2 agents argue for and against this plan."
- **Reuse:** press **s** in the workflow panel to save it to `~/.claude/workflows`, or put the script in a skill (tell Claude to treat it as a template, not a script to run word for word).
- **Pair with `/goal`** for a strict stop condition, or **`/loop`** to repeat it on a schedule.

## When not to use it

Most everyday tasks. A workflow uses many more tokens; a normal coding change does not need five reviewers. The test: **does this really need more compute?** Use one when the task is:

- **large and repetitive** (many files or items),
- **needs a fair judge** (review, ranking, verification), or
- **long enough** that one chat would drift or give up.

## Fork, subagent or workflow?

| Situation | Use |
|---|---|
| Unrelated new topic | `/clear` or a new session |
| Side question, same background, keep chatting | `/fork` |
| One heavy job, only the result matters | Subagent |
| Second opinion on finished work | Subagent with a reviewer type |
| Many parts, needs structure or a fair judge | Dynamic workflow |
| History is long but the task continues | `/compact` |

## Ideas for this repo

- Check or re-fetch every saved note in `notes/`.
- Verify claims in the course pages against their source notes.
- Rank the skills in `github_repositories/` for a given task.
