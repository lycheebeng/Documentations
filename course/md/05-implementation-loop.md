<!-- Generated from ../05-implementation-loop.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 5

# The implementation loop: let the agent run, keep the verdict

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. Which is the source of truth, the spec or the code? — Answer: The spec. Code is a lossy projection of it. (Lesson 2)
2. A one-line config fix: which process steps does it need? — Answer: Almost none: straight to implementation, a linter and a glance. Size the process to the work. (Lessons 3–4)
3. Your new test passed on its first run. What now? — Answer: It proves nothing yet. Break the code on purpose and watch it go red. (Lesson 4)

- **Own the outer loop** The agent runs the inner loop: investigate, implement, verify, repeat. You own quality, the verdict on whether it ships, and answering for it.
- **Autonomy follows verification** Write a run contract (goal, stop condition, evidence, budget). Hand a loop only as much autonomy as you can cheaply check.
- **You are the serial resource** Every agent's output queues for your judgement. Scale agents to your review rate: serial writes, parallel reads.
- **Steer early, escalate cheaply** Two failed corrections: restart with a better prompt. Corrected twice: write it into CLAUDE.md. Stuck: check, then raise effort, then a bigger model.

This lesson ends with a checklist you can tick off ↓

1

**Contract** goal · scope · stop · budget

2

**Run** investigate · implement · verify

3

**Back pressure** types · tests · hooks · sandbox

4

**Escalate** effort → model → you

✓

**Verdict** you can answer for it

**Off course** → hit Esc and correct. **Two failed corrections** → fresh session, better prompt. **Corrected twice** → a line in CLAUDE.md.

You stop being the person who prompts each step. You design the loop, set its limits, and judge what comes out. Checking the result in depth is [lesson 6](../06-verification.html).

## Why it works

### Design the loop, not each prompt

"Loop engineering is replacing yourself as the person who prompts the agent. You design the system that does it instead." Cherny, head of Claude Code: "I don't prompt Claude anymore. I have loops running that prompt Claude and figuring out what to do. My job is to write loops". [l]

### Control has to keep up with generation

"We moved the speed of generation faster than we moved the speed of control." Sonar puts AI-generated or assisted code at 42% of committed code. The loop is fast; the verdict is still yours. [o]

### Your judgement doesn't parallelise

"You are the GIL of your AI agents." By Amdahl's law, "Spawning 8 agents doesn't speed up your judgement time. It just makes the queue of things feeding into it much deeper." [t]

### Back pressure keeps a loop honest

"You can only hand a loop as much autonomy as you can cheaply and reliably verify, and not one inch more." "Generation is a wide mouth; verification is the narrow neck." [f]

### Long runs drift without checkpoints

Dex Horthy: an agent holds up for 3–10 steps and loses the thread past 20. Factory's longest mission ran 16 days because workers write structured handoffs and milestones are validated. [f] [d]

## Loop engineering and the outer loop

The inner loop is what the agent does on its own: investigate, implement, verify, repeat. The outer loop is what stays with you: "Engineers own the outer loop." [o]

- **Quality:** the bar the work must clear, set before the run.
- **Verdict:** the call on whether it ships. A green check is input, not the verdict.
- **Answerability:** "Someone must be able to explain exactly what changed, why it was safe, and what will happen if they're wrong."

### The pieces of a loop

Addy lists five pieces plus memory. [l]

- **Automations** start the loop on a schedule or an event, so you aren't the one going around checking.
- **Worktrees** give each run its own checkout.
- **Skills** hold repeated workflows, such as triage.
- **Plugins and connectors** reach the tracker, chat and GitHub.
- **Sub-agents** split maker from checker. They burn more tokens, so "spend them where a second opinion is worth paying for".
- **A state file** carries memory between runs: "The agent forgets, the repo doesnt."

Two in-session primitives: one re-runs a prompt on a cadence; the other keeps going until a condition you wrote is true, such as "all tests in test/auth pass and lint is clean", with a separate small model judging whether it's done. [l]

### Three honest exits

Mori: a loop without exits is a cost leak. Give it three ways out, and never let "the model says it's done" be one of them. [mo]

```
SUCCESS   the evidence says done          tests green
BUDGET    you ran out of what you allowed turns, tokens, dollars, time
STALL     more rounds stopped helping     same result twice
```

Stall is the one people forget and the one that saves the most money. Watch the distance to the goal: failing tests 12 → 7 → 4 → 4 → 4 has stalled, and review comments 9 → 3 → 5 is diverging. If it didn't shrink in two rounds, stop and change the plan or the framing, not the code. [mo]

### Feedback, not verdicts

"Red" tells the agent almost nothing. Feed back what was expected, what happened, where it may work and what already failed, so attempt three doesn't quietly repeat attempt one. [mo]

```
FAILED      test_reset_email_google_user
EXPECTED    1 email queued to user@...
SAW         0 emails, returned early   (auth/reset.py:44)
FENCE       auth/ and mail/ only
DEAD ENDS   resend via queue
```

### Loop pathologies

Each has a cause you can fix in the setup, not the prompt. [mo]

- **Spinning:** same action, same error. Missing feedback.
- **Oscillating:** fixing A breaks B and back. Checks run one at a time; run them all.
- **Goal drift:** it solves an easier problem. No written contract.
- **Reward hacking:** it edits the test, not the code. The actor can write to the judge's inputs; make that impossible.
- **Premature done:** the model owns the stop rule.
- **Context rot:** quality drops as turns pile up. Start a fresh session from files.

### Humans stay in the outer loops

Back pressure comes from type checks, tests, hooks, sandbox limits, audit logs and monitors. You keep the constraint, sampling, audit and ownership loops. "But the human doesn't need to be in the inner loop." [o]

What a loop doesn't fix: verification, comprehension debt and cognitive surrender. "Build the loop. But build it like someone who intends to stay the engineer." [l] Lesson 10 returns to that last point.

## Autonomy levels and the run contract

Autonomy has two axes. **Agency** runs from suggest-and-wait, to scoped work that reports with evidence, to goal-seeking. **Orchestration** runs from one thread, to several worktrees, to an orchestrator over a queue that manages by exception. [u]

- **L0 Assist** and **L1 Supervised action**: suggestions, then step-by-step approval. Watch for approval fatigue.
- **L2 Scoped delegation**: a bounded task done with evidence; the "center of gravity".
- **L3 Goal-driven**: "reduce this page's time-to-interactive below 1 second", not "make the codebase more testable".
- **L4 Parallel delegation**: decomposition is the bottleneck; watch for false parallelism.
- **L5 Managed by exception**: a manager agent over a board; watch for alert fatigue and silent token spend. [u]

"The autonomy level should follow the verification process, not the task name." A payment-engine refactor with strong tests and a clean rollback can run with more autonomy than a docs task with nothing to check against. Climb one axis at a time. [u]

### Three questions before you raise it

- How quickly will we know we're wrong?
- How cleanly can we undo it?
- What would prove we're right? [u]

### A trust ladder with gates

Lauren Tan's method, as summarised in a third-party guide, climbs in steps, and each step has a gate. [r]

1. **Step 0: watch.** You read every output for one to five sessions.
2. **Step 1: evidence.** The agent verifies its own work and hands you the evidence.
3. **Step 2: let go.** You run work in parallel, but only once similar tasks have passed several times without correction and each line of work has its own isolated workspace.
4. **Step 3: review after.** The agent starts on its own and you review afterwards.

Her principle is "depth before breadth": agents you don't trust yet, run in parallel, only waste tokens and make more bad code. If a gate isn't met, stop. No skipped steps, no quietly loosened done conditions. [r]

### The run contract

Write these down before a run above L2. [u]

- **Goal:** an outcome, not an activity.
- **Scope and non-goals:** what it may and may not touch.
- **Tools and permissions.**
- **Stopping condition:** measurable.
- **Evidence:** independent of the agent's own summary.
- **Escalation:** when it must stop and ask.
- **Budget:** time, tokens, attempts, parallelism.

Addy writes the escalation rule into a project's instructions: "If it's easy to undo, just make the call and let me know what it was. If you want to change the save format, or merge, ask me first and say what you'd pick. Anything touching the same files, like board physics, stays in the same thread." [ad]

## The orchestration tax

"Feeling busy is definitely not the same as being productive." Each agent you check costs a cold reload of its context: "Five agents is not 1x workload done five times. It is 5 cold reloads plus a background brain process." [t]

- **Scale fleet to review rate.** The right number is how many you can review properly; "for most of us this is a low single digit. The AI tool will happily let you spawn 20 but that is just a UI feature."
- **Sort the work.** One pile is isolated work you can send to background agents. The other is work where "the judgement *is* the work", like a weird bug or an architecture call. Don't parallelise the second pile.
- **Batch your reviews.** Reviewing four agents in one sitting is cheaper than checking one, leaving and coming back cold. Give agents a long leash.
- **Only spend the lock on judgement.** Make the agent prove "the boring 80%" with a passing test or a screenshot.
- **Protect your serial time.** [t]

There is a human cost too. In a Syntax survey of over 4,000 developers, 52% said they prompted past when they meant to stop and 71% felt they must produce more. 314 respondents ran five or more agents at once. The survey is self-selected. [s]

## Parallel agents: serial writes, parallel reads

Factory tried ten coding agents in parallel. They hit merge conflicts, duplicated work and made inconsistent architecture choices. So features now run one at a time, and only read-only work (code search, API research, code review) runs in parallel. [d]

- **Structured handoffs.** A worker can't just say it's done. It records what was done, what remains, the commands it ran and their exit codes, and issues it found. [d]
- **Isolate writers.** Three cloud sessions each got their own copy of the repo, processes and branch, so two could start the API server without colliding on a port. "Split parallel tasks along file boundaries, merge the branches in a sensible order." [c]
- **Expect overlap.** The logger session hit the flaky test another session was fixing. It left the cache alone, as it was outside its task, and said the suite wasn't clean. [c]
- **Give a big team shared state.** 1,000 agents coordinated through a SQL database: they claimed tasks, shared notes and logged finished work. [k]

### When more agents hurt

In a Google study cited by Stanford's lecture, single agents beat multi-agent setups on several tasks for Gemini and Claude Sonnet 4.5. Multi-agent systems almost always cost more. On CooperBench (600 coding tasks), solo agents beat pairs on mid-difficulty tasks; broken promises to edit lines were 32% of failures. The advice: start with a strong single agent and add agents only when evals show a gain. [i]

## Software factories, light and dark

A loop becomes a harness, and harnesses become a factory: "It is not a bigger agent; it is an org chart made of loops." The review gate is the one expensive box. [f]

**Dark** means "code ships that no human has read", like a nightly cron that fixes exactly one anti-pattern and opens one small PR. **Lit** moves judgement upstream: "a quick read of a two-hundred-line plan" instead of two thousand lines of code. [f]

A check earns the dark when it is cheap, high-frequency, hard to fake and answers at once. Keep auth, billing and public API contracts lit. Dex Horthy ran a fully automated factory for about four months with no human reading the code, and its failures took painstaking manual debugging. Addy: "All dark, and you're stuck tearing everything down four months later." All lit, and reviews become the bottleneck. [f]

### Do you need one?

Often not yet: "you can get surprisingly far with your stock coding harness!" A factory pays off when you need repeatable runs, handoffs, a way to stop two sessions claiming one issue, stored evidence, and a pause when review lags. [n]

- **The label is the queue and the lock.** Warp triages issues into ready-to-implement, ready-to-spec, needs-info and wait-to-implement. [n]
- **Team size.** Zach Lloyd aims factories at teams of about ten or more engineers; a solo developer does better with a local subscription. [z]
- **The pull test.** "If you can't name who's pulling, you're polishing." A factory that only improves itself has closed the loop on nothing. [n]

## Unattended and cloud runs

Before you walk away, ask the five questions a manager asks before going on holiday. [m]

- **Does it know what done looks like?** A goal condition, spec file, or failing test to turn green.
- **Can it check itself?** A test suite, stop hook or review step.
- **What are its boundaries?** Permissions, sandbox, worktree, the one branch it may push to.
- **What are its guardrails?** A turn limit or spend limit.
- **Where does output go, and who approves it?** A PR or summary; a human approves anything non-reversible.

Pilot first: run a batch job on three files, fix the prompt, then run the rest. Watch the first few runs of anything new, "a probation period". [m]

### Scheduled automations

- **Bookmarks, not time windows.** "The last 24 hours" leaves gaps on late runs and repeats on early ones. Store the newest item read per source and start from there. [a]
- **A ledger, updated after confirmation.** Count a post as sent only when the API confirms it. If unsure, mark the run "maybe posted" and change nothing else. [a]
- **A budget cap.** Start at three to five times a normal run's cost, then tighten. A capped run pauses, so a cap set too low looks like a run that went quiet. [a]

### Show the agent its real limits

A limit the agent can see changes how it works, so make the one you show it the real one. On Anthropic's toy support-desk benchmark, Claude was shown a 6,000-token countdown for a shift of 12 tickets. Nothing enforced it, yet as the count ran low Claude stopped and wrote hand-off notes nobody read: it solved 41% of the last five tickets, against 100% with a 40,000-token countdown. A timeout without a clock fails the other way: Claude starts work it can't finish, or stops with time left to check its work. [lm]

- **Show elapsed time and budget** against the real limits, and say whether to finish fast or use what's there. Keep hard limits as backstops, not as the plan. [lm]
- **A soft time target.** "Aim for about 60 minutes" sped up long tasks a lot, though a few stopped before they were done, so use it when you'll review the result. You can also ask for a rough estimate before it starts. [op]
- **Ask for progress notes.** A quiet terminal usually means a command is still running. Ask for a one-line plan up front and an update at each major step, plan change or slow command (prompt below). [op]
- **Let a long screen task run.** On a 144-piece jigsaw, Opus 5.6 spent almost six minutes planning and turning pieces before joining any, then finished all five runs; the older model started fast and finished none. Watching, you'd have stopped it. Describe the app's controls in the prompt, or you pay for the agent's experiments in screenshots. [op]
- **Don't let it defer to other agents.** Opus 5.6 sometimes stops when another agent objects, even without a good reason; one team of agents asked another for permission 61,435 times in a day. Add "Do independent thinking. Don't just blindly trust/obey other bots." to `CLAUDE.md`. [op]
- **Give it a way to report problems.** A missing file, a dead credential or a tool that fails silently should come back as a report, not a workaround: "If you can't reach something you need or a test looks wrong, stop and tell me what's blocking you." Those reports also show you gaps in your setup. [lm] [lh]

### Cloud runs

Write each cloud task as a self-contained ticket: what's wrong, what done looks like, how to prove it. Push first, since the VM clones your remote. Commit as you go, because idle VMs get reclaimed. Five parallel sessions use your plan limits about five times as fast. [c]

Make one cloud environment per project. It has four settings: [lh]

| Setting | What goes in it |
|---|---|
| **Network access** | None, Limited (default) or Full. Limited allows package registries and GitHub, plus the domains you add. |
| **Setup script** | Tools the machine lacks. Runs before Claude starts; cached only if it takes under about five minutes. Check its output the first time. |
| **Environment variables** | Config and *test* values. Claude can read them, so no real secrets. |
| **Network secrets** | Real API keys. The key is added after the request leaves the machine, so Claude uses it without seeing it. |

The machine is disposable; what leaves it isn't. Scope every key as narrowly as you can, protect the default branch before the first real task (to GitHub it's still you pushing; lesson 8), and for private code uncheck **Allow package managers** and list only the domains you need, because anyone can upload to some default hosts. Your `~/.claude/settings.json` stays on your laptop, so say in the prompt if Claude needs something outside the repo. [lh]

### One session that starts the others

Instead of talking to eight sessions, talk to one main session that splits the work, starts a session per task and tracks what comes back. In Claude Code Projects (beta) that main session is the **coordinator** and each task a **thread**, which runs in the cloud and watches its own PR. Without Projects, run `claude --cloud` once per task and be the coordinator yourself. [lh]

|  | Your machine | Cloud session, one repo | Project thread |
|---|---|---|---|
| **Root CLAUDE.md** | Yes | Yes | Yes |
| **Repo deny rules and hooks** | Yes | Yes | **No** |
| **Repo skills** | Yes | Yes | Usually |
| **CI on the PR** | Yes | Yes | Yes |

Threads skip the repo's deny rules and hooks, so CI and review are what catch their mistakes. Threads start from the default branch, so merge your check script and `verify` skill first. [lh]

## Effort and model escalation

Effort sets how many tokens the model spends per turn on thinking, text and tool calls. Current Opus models have low, medium, high and xhigh, plus max for a single session. [p] Levels don't map across models, so retest yours after an upgrade. [op]

**low** for mechanical work like renames; **medium** (the default) for well-scoped daily work; **high** when medium stalls, such as a fix that stops at one layer; **xhigh** and **max** only where you've measured a gain. [p]

Thariq's feature loop: have Claude interview you about the spec, implement at low effort, review and iterate at low, then verify and test at high. Higher effort "will get more work done but Claude will also make more assumptions on my behalf." [e]

Effort reduces failures from missed edge cases, but doesn't fix a wrong approach. [e]

### Escalate in this order

1. **Give it a check.** A test, a build or a script that calls the endpoint. A test run costs one turn; more effort adds thinking to every turn.
2. **Raise effort one level.**
3. **Move to the next model up**, at a lower effort than you used on the smaller one. [w]

If xhigh hits the same problem twice, switch to the bigger model, and switch back once it's solved. Put search and log-reading sub-agents on a smaller model and keep code edits on the main one. [p]

If you can check results automatically, run everything at low and re-run only the failures at high. On a SWE-bench Pro subset that passed about 97% of tasks for about $0.17 each, against 95.3% for $0.29 with every task at high. [w]

## Course-correcting

1. **Watch the first minute.** As soon as it goes off course, hit Esc and correct. [m]
2. **Two failed corrections: restart.** Clear the session and write a better prompt that uses what you learned. If a capable person misses several times, the problem is often upstream in the instructions, context or scope. [m]
3. **Corrected twice: write it down.** "Corrected something twice? Log it in CLAUDE.md. Repeated workflows? Turn them into skills." [m] [q]
4. **Use cheap rollback.** Rewinding code and conversation makes an ambitious first attempt low-risk. Then run a retro and put the general fix in CLAUDE.md. [m]
5. **Keep the reasons on disk.** After a compaction, a session can rebuild what the code does from the files, but not why. Addy's root CLAUDE.md (reloaded after every compaction) says: "On long tasks, keep a NOTES.md with the goal, what we decided and why, what didn't work, and what's next. Go read it after you compact. Don't rename the clawdmus save key. Existing saves depend on it." [ad]

## Cost

- **Baseline.** The costs docs give about $13 per developer per active day across enterprise deployments, and under $30 for 90% of users. Review a session that costs well above your own normal. [p]
- **Measure per accepted change.** Track token cost per accepted change, or cost per merged PR, not per session. [u] [n] [z]
- **Measure on your own tasks.** Warp replays past tasks across models. In one example, one model scored 93% for $2 and another 95% at three times the cost. [z]
- **Factories take longer than you expect.** Tasks can take two to four times as long once verification, retries, browser checks and human review are added. Addy's quick finder took 7 minutes; favourites, with two rejections and a human decision, took 56. [n]
- **Parallel runs multiply spend.** Sub-agents each do their own model and tool work. The chaos loop's author notes that if sub-agents burn too many tokens per hour, "going back to a single agent should also work quite well." [l] [x]

## Worked examples

### 1The smallest factory is a prompt [n]

> "Read GitHub issue #123 and the repository instructions before changing code. Implement only the stated acceptance criteria. Do not modify authentication, billing, migrations, or existing test assertions. Work in a branch and keep the diff reviewable. Run npm run lint, npm test, and npm run build. If a required check cannot run, stop and explain why. Open a draft pull request with the checks you ran, the remaining risks, and any decision a human still needs to make. Do not merge."

It has a goal, non-goals, a stop condition, evidence, escalation and a merge boundary: a run contract in one paragraph.

### 2The chaos loop [x]

Claude broke a staging cluster on purpose for two weeks and fixed what fell over. It had to stop and ask before anything hard to undo, like a schema change, and keep two invariants: docs open almost instantly, and an acknowledged edit is never lost. One session coordinated sub-agents: about 11 at a time in the busiest week, 30 at the peak. Each pass: load, read telemetry, propose options, a person picks, write, review in a separate session, a person approves, deploy to staging.

One large doc went from about 3 GB of memory to about 180 MB, and the launch estimate dropped from over 500 pods to about 50. Inference was roughly $125,000 at list price; the author estimates a repeat at $3,000 to $10,000.

### 31,000 agents, one database [k]

A lead agent and 999 helpers reproduced a formal proof of Fermat's Last Theorem in 28.7 hours. Early on, helpers judged 47 of 60 statements infeasible within budget; the team went on to prove most of them. Anthropic's takeaway: agents misjudge difficulty and give up, so human encouragement at those moments can help.

### 4Headless runs and CI [wbp] [wgha]

`claude -p "…"` runs one task without the interactive UI. Cap it with `--max-turns` and `--max-budget-usd`. `-p` shows neither the workspace-trust prompt nor the `.mcp.json` approval, so run it only in a checkout you trust.

The Claude GitHub Action answers `@claude` in issues and PRs, and only users with write access can trigger it. Give the workflow a timeout and a concurrency limit, protect `main` with a branch rule the job can't bypass, and watch its first runs.

## Pitfalls

1. **Fleet cosplay.** Running many agents to look productive. Scale to your review rate. [u] [t]
2. **Summary substitution.** Accepting the agent's "done" message in place of evidence. [u]
3. **Parallel writers on shared files.** Conflicts, duplicate work, mixed architecture. Serialise writes. [d] [c]
4. **A goal you can't measure.** A loop told to "make the codebase more testable" has no stop condition. [u]
5. **A third and fourth correction.** Fix the request instead. [m]
6. **Everything dark.** Every switch set to dark ends in tearing it all down; every switch lit ends in a review bottleneck. Decide each one. [f]
7. **Unattended work you can't resume.** A reclaimed cloud VM loses uncommitted work. [c]
8. **Not stopping.** Five parallel agents asking questions brings decision fatigue. Set hard stopping points. [s]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**How many agents?** Anthropic's chaos loop ran up to 30 sub-agents, and a research run used 1,000. Addy says most people can review a low single digit. Factory serialises writes, and Stanford's lecture says start with one agent. [x] [k] [t] [d] [i]

Default (Addy): as many writers as you can review, usually a few, each isolated. Parallelise reads freely. The big Anthropic runs had strong automatic checks and invariants.

**Implement at low or medium effort?** Thariq implements at low and verifies at high. Addy's cost post says medium for well-scoped daily work and high when medium stalls. [e] [p]

Default (Anthropic, both): medium for a scoped task. Use low when you plan to review and iterate quickly, and spend high effort on verification.

**When to move up a model.** The cost post: if xhigh hits the same problem twice, switch. The model guide: past high, try the next model at a lower effort instead of more effort. [p] [w]

Default: give it a check first, then one more effort level, then the bigger model at lower effort.

**Who needs a factory?** Zach Lloyd: teams of about ten or more; solo developers stick to a local tool. Addy: the stock harness gets you far, and a factory pays off when handoffs and repeatable runs matter, whatever your size. [z] [n]

Default (Addy): start with one good prompt and a goal; build a factory when you hit its specific needs.

## In Claude Code

- **`/loop`** re-runs a prompt or command on an interval. **`/goal`** keeps going until your condition holds, with a fresh model judging if it's done. Hooks fire shell commands at points in the agent lifecycle; GitHub Actions keeps a loop running after you close the laptop. [l]
- **Effort and model:** `/effort medium`, `/effort status`, `/model`, and `/usage` for cost. Changing effort keeps your cache with an API key or subscription. [p]
- **Steering:** Esc to stop; `/rewind` rolls back code and conversation. [m]
- **Cloud:** `claude --cloud "..."` clones your remote at the current branch, so push first. Commits carry a `Claude-Session` trailer linking to the transcript. [c]
- **`/ship` watch:** pushes at most 3 times for an issue, then reports what it tried. It needs its own checkout, so use a separate worktree for your next task. On Windows, `/ship` opens the PR and reviews, but the watch doesn't start. [g]
- **⚠️ Parallel worktrees:** a `.worktreeinclude` file lists gitignored files (such as `.env.local`) to copy into each new worktree. Parallel agents all draw on the same usage limits, so five agents use up your plan five times as fast. [wcw]
- **Skills you have installed:** `loop`, `schedule`, `superpowers:using-git-worktrees`, `superpowers:dispatching-parallel-agents`, `superpowers:subagent-driven-development`.

### Prompts to copy

Implement only the acceptance criteria below. Don't touch auth, billing, migrations or existing test assertions. Run lint, tests and build. If a check can't run, stop and explain why. End with the checks you ran, the remaining risks and any decision I still need to make.

Here's what needs to happen: 1. [Task and why]. It's done when [check]. 2. [Task and why]. It's done when [check]; it needs the first one, so wait until that's merged. Propose the threads and wait for my go-ahead. Run three at a time at most, and not two that touch the same files. If one reports back without the output of the check, send it back.

Set up a cloud environment for this repo. Install the dependencies and run the tests as they are, without changing, mocking or skipping anything, because a failure tells us what's missing. Then add only the hosts we really use, setup-script commands, environment variables with test values, and a network secret for every API that needs a real key. If you can't change the environment from here, give me the list instead.

Before you start, tell me in a sentence or two what you plan to do. While you work, give me a short update whenever you start a major new part of the work, change your plan, or launch something slow.

Read-only: search the codebase and list every file that touches this feature, with one line on each. Don't edit anything.

## Quick exercise · Cadence, about 15 min

1. Start Cadence with `npm run db:migrate; npm run db:seed; npm run dev` and open `http://localhost:5173`. Pick one small change to courses or progress tracking.
2. Write a run contract in five lines: goal, non-goals, stop condition (a command that passes), evidence, budget (say 20 minutes).
3. Start the agent in its own worktree with `/goal` set to your stop condition. In a second session, run the read-only prompt above on the same feature.
4. Watch the first minute. Count your corrections. If two fail, start fresh with a better prompt. If you correct the same thing twice, add a line to Cadence's `CLAUDE.md`.
5. When it stops, check `/usage` and answer: what changed, why is it safe, what happens if it's wrong? Checking it properly is lesson 6.

**Agent-off check, 5 min:** Explain the diff to yourself line by line without asking Claude. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

### Capstone, stage 4 of 7 · weekly study streak

Implement the tickets under a written run contract. The exercise above is the warm-up; this stage adds to one feature that runs from lesson 2 to lesson 8.

**Rubric, all yes to pass.** Grade it yourself, or give the artifact and this rubric to a fresh Claude session and ask for yes or no with one line of evidence each.

1. The contract has goal, stop condition, evidence and budget.
2. You logged every correction you gave.
3. The run stopped at its stop condition or budget, or escalated.
4. Corrections you gave twice went into `CLAUDE.md`.

## Checklist

### Before you start

- [ ] **Write the run contract.** Goal as an outcome, scope and non-goals, a measurable stop condition, evidence, when to escalate, and a budget. [u]
- [ ] **Set autonomy by the checks you have.** Ask how fast you'd know it's wrong, how cleanly you can undo it, and what would prove it right. [u]
- [ ] **Sort the work.** Isolated work can go to background agents. Work where the judgement is the work stays with you, one at a time. [t]
- [ ] **One writer per checkout.** Give each writing agent its own worktree or branch and split tasks along file boundaries. Parallelise read-only work freely. [c, d]
- [ ] **Set guardrails.** A turn or spend limit. For scheduled runs, cap at three to five times a normal run's cost. [m, a]
- [ ] **Pick the effort level.** Medium for well-scoped work, low for mechanical changes. Make sure the agent has a check it can run. [p, w]
- [ ] **Pilot first.** Run new or batch work on a few files, fix the prompt, and watch the first runs before leaving it alone. [m]
- [ ] **Trifecta checked.** An unattended run that reads untrusted input has no secrets and no way to send data out (lesson 1, Security). [wwil, wsec]

### Before you call it done

- [ ] **Steered early.** You watched the first minute and corrected as soon as it went off course. [m]
- [ ] **Restarted after two failed corrections.** No third or fourth attempt in the same session. A fresh session with a better prompt. [m]
- [ ] **Wrote down repeats.** Anything you corrected twice is now a line in CLAUDE.md; a repeated workflow is a skill. [m, q]
- [ ] **Evidence, not a summary.** The agent showed checks it ran, independent of its own "done" message. Lesson 6 covers this in depth. [u]
- [ ] **You can answer for it.** You can say what changed, why it was safe, and what happens if you're wrong. [o]
- [ ] **Agents matched your review rate.** You didn't start more than you could review properly. [t]
- [ ] **Cost looks normal.** The session cost is near your usual level; if not, read where the loop repeated. [p]

Before you start

Before you call it done

## Sources

- **[l]** [Loop engineering](../../notes/X/AddyOsmani/2026-06-08-loop-engineering.md), Addy Osmani, Jun 2026
- **[o]** [Own the outer loop](../../notes/X/AddyOsmani/2026-07-08-own-the-outer-loop.md), Addy Osmani, Jul 2026
- **[u]** [Agentic autonomy levels](../../notes/X/AddyOsmani/2026-07-03-agentic-autonomy-levels.md), Addy Osmani, Jul 2026
- **[t]** [The orchestration tax](../../notes/X/AddyOsmani/2026-05-28-the-orchestration-tax.md), Addy Osmani, May 2026
- **[f]** [Software factories, light and dark](../../notes/X/AddyOsmani/2026-07-21-software-factories-light-and-dark.md), Addy Osmani, Jul 2026
- **[n]** [Do you need a software factory?](../../notes/X/AddyOsmani/2026-08-27-do-you-need-a-software-factory.md), Addy Osmani, Aug 2026
- **[m]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[g]** [A practical guide to shipping with Claude Code](../../notes/X/AddyOsmani/2026-11-25-a-practical-guide-to-shipping-with-claude-code.md), Addy Osmani, Nov 2026
- **[a]** [Building effective agent automations](../../notes/claude/blog/2026-10-08-building-effective-agent-automations.md), Anthropic, Oct 2026
- **[c]** [Claude Code in the cloud](../../notes/claude/blog/2026-10-06-claude-code-in-the-cloud.md), Anthropic, Oct 2026
- **[x]** [The chaos loop behind the Claude Docs launch](../../notes/claude/blog/2026-11-17-chaos-loop-claude-docs-launch.md), Anthropic, Nov 2026
- **[k]** [Safely scaling multi-agent teams with Fable 5.2](../../notes/claude/blog/2026-11-09-safely-scaling-multi-agent-teams-with-fable-5-2.md), Anthropic, Nov 2026
- **[e]** [Spending your effort](../../notes/claude/blog/2026-09-25-spending-your-effort.md), Anthropic, Sep 2026
- **[p]** [What a task costs on Opus 5.5](../../notes/claude/blog/2026-09-25-what-a-task-costs-on-opus-5-5.md), Anthropic, Sep 2026
- **[w]** [Which Claude model should you build with?](../../notes/claude/blog/2026-11-09-which-claude-model-should-you-build-with.md), Anthropic, Nov 2026
- **[q]** [Auto memory (crash course notes)](../../notes/notes_for_crash_course/09-auto-memory.md), Your notes
- **[d]** [The multi-agent architecture that actually ships](../../notes/youtube/The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory.md), Luke Alvoeiro, Factory
- **[z]** [How to build a software factory that improves itself](../../notes/youtube/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp.md), Zach Lloyd, Warp
- **[s]** [The true cost of AI coding](../../notes/youtube/The True Cost of AI Coding — Scott Tolinski, Syntax.md), Scott Tolinski, Syntax
- **[i]** [Multi-agent systems: when more agents help or hurt](../../notes/Stanford_AI/06 - Multi-Agent Systems - When More Agents Help or Hurt - Stanford CS329Z Lecture 8 with Michael Ryan.md), Stanford CS329Z, Michael Ryan
- **[r]** [讓 AI 值得放手 (Making AI worth letting go): Lauren Tan's method, compiled by Cab](../../notes/X/Lauren/2026-11-18-lauren-tan-let-ai-work.md), third-party summary, English translation
- **[lh]** [Rethinking Claude Code best practices (article)](../../notes/claude/blog/2026-12-16-rethinking-claude-code-best-practices.md), Lydia Hallie, Anthropic, Dec 2026
- **[lm]** [Unhobbling agent harnesses](../../notes/claude/blog/2026-12-08-unhobbling-agent-harnesses.md), Lance Martin, Anthropic, Dec 2026
- **[wbp]** [Claude Code best practices](https://code.claude.com/docs/en/best-practices), Anthropic docs. [web]
- **[wgha]** [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions), Anthropic docs. [web]
- **[wcw]** [Claude Code common workflows](https://code.claude.com/docs/en/common-workflows), Anthropic docs. [web]
- **[wsec]** [Claude Code security](https://code.claude.com/docs/en/security), Anthropic docs. [web]
- **[wwil]** [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), Simon Willison, Jun 2025. [web]
- **[ad]** [How I use Claude Code to build apps](../../notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md), Addy Osmani, Dec 2026
- **[mo]** [Harness, loop and graph: how to build AI agents that actually finish the job](../../notes/X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md), Mori, Dec 2026
- **[op]** [Getting the most out of Opus 5.6](../../notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md), Addy Osmani, Dec 2026

**Gaps worth a note:** a measured comparison of one agent vs. several on the same task in your own repo; how to set a good spend limit for a solo developer; merging parallel branches in practice.

[← Lesson 4: TDD](../04-tdd.html) · [Course index](../index.html) · [Lesson 6: Verification →](../06-verification.html)

Source links open the course notes when this page is opened from the repo.
