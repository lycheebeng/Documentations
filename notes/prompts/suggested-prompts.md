---
title: "Suggested prompts from the notes, by situation"
date: 2026-12-19
tags: [prompts, claude-code, workflow, cheatsheet]
source: every .md file under notes/ (115 notes scanned)
---

# Suggested prompts from the notes, by situation

Every copy-ready prompt the notes recommend, sorted by **the moment in your work when you'd reach for it**. Square brackets are slots to fill in. Prompts written for a specific project (a snowboarding game, a checkout page) are kept as written: swap in your own nouns.

How this list was made, and what was left out, is at the [bottom](#what-was-filtered-out).

**Jump to:** [1. Starting something unfamiliar](#1-starting-something-unfamiliar) · [2. A question of taste](#2-a-question-of-taste-make-an-artifact) · [3. Planning](#3-planning-before-code) · [4. Handing off a task](#4-handing-off-a-task-define-done) · [5. Steering a long run](#5-steering-a-long-run) · [6. Big or parallel work](#6-big-or-parallel-work-subagents-and-workflows) · [7. Checking the work](#7-checking-the-work) · [8. Understanding and sharing](#8-understanding-and-sharing-the-result) · [9. Editing data by hand](#9-editing-data-that-is-awkward-in-text) · [10. Hardening the repo](#10-hardening-the-repo-once-per-project) · [11. Memory, skills and taste files](#11-keeping-memory-skills-and-taste-files-useful) · [12. Recurring and cloud work](#12-recurring-and-cloud-work) · [Slash commands](#slash-commands-the-notes-recommend)

---

## 1. Starting something unfamiliar

**When:** you're new to the part of the code or the domain, and you don't know what to ask yet. Say who you are and what you already know.

```text
I'm working on adding a new auth provider but I know nothing about the auth modules in this codebase. Can you do a blind spot pass to help me figure out my relevant unknown unknowns and help me prompt you better.
```

```text
I don't know what color grading is but I need to grade this video. Can you teach me to understand my unknown unknowns about color grading, so that I can prompt better?
```

**When:** you have a problem but not a scope yet, and you want ideas to react to.

```text
Here's my rough problem: users churn after onboarding. Search the codebase and brainstorm 10 places we could intervene, from cheapest to most ambitious. I'll tell you which ones resonate.
```

**When:** you've brainstormed, but things are still ambiguous.

```text
Interview me one question at a time about anything ambiguous, prioritize questions where my answer would change the architecture.
```

**When:** you can't describe what you want, but some code somewhere already does it. Source code beats screenshots as a reference.

```text
This Rust crate in vendor/rate-limiter implements the exact backoff behavior I want. Read it and reimplement the same semantics in our TypeScript API client.
```

Sources: [field guide to finding your unknowns](../claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md)

---

## 2. A question of taste: make an artifact

**When:** the answer is "I'll know it when I see it": a camera distance, a layout, a color, an animation. Don't argue about it in text. Ask for a live page with controls and a button that turns your choice back into a prompt.

```text
Make an artifact with three cameras for Aurora Woods. Add sliders
for anything you had to guess, and a button that copies my choices
as a prompt.
```

```text
I want to prototype a new checkout button, when clicked it does a play animation and then turns purple quickly. Create a HTML file with several sliders and options for me to try different options on this animation, give me a copy button to copy the parameters that worked well.
```

**When:** you have no visual direction yet and want options side by side.

```text
I want a dashboard for this data but I have no visual taste and don't know what's possible. Make me an HTML page with 4 wildly different design directions so I can react to them.
```

```text
I'm not sure what direction to take the onboarding screen. Generate 6 distinctly different approaches—vary layout, tone, and density—and lay them out as a single HTML file in a grid so I can compare them side by side. Label each with the tradeoff it's making.
```

**When:** you want to see the layout before anything gets wired up.

```text
Before wiring anything up, make a single HTML file mocking the new editor toolbar with fake data. I want to react to the layout before you touch the real app.
```

**When:** you're asking for a design and want to avoid the model's default look. Name the clichés you don't want.

```text
Build a personal website with placeholder content.
Don't use a cream or off-white background, italic accent words in headings, numbered "01 / 02 / 03" section labels, monospace labels, or pill-shaped buttons.
```

Sources: [how I use Claude Code to build apps](../X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md) · [the unreasonable effectiveness of HTML](../claude/blog/2026-05-20-using-claude-code-the-unreasonable-effectiveness-of-html.md) · [field guide](../claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md) · [getting the most out of Opus 5.5](../claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md)

---

## 3. Planning, before code

**When:** you're ready to build and want to review the plan. Put the decisions you'll want to change first, and the mechanical work last.

```text
Write an implementation plan in HTML, but lead with the decisions I'm most likely to tweak with: data model changes, new type interfaces, and anything user-facing. Bury the mechanical refactoring at the bottom, I trust you on that part.
```

```text
Create a thorough implementation plan in a HTML file, be sure to make some mockups, show data flow and add important code snippets I might want to review. Make it easy to read and digest.
```

**When:** after the plan, to get pushback. Agents agree with you by default, so ask for disagreement on purpose.

```text
What would you do differently if this project were your own, and what am I missing?
```

**When:** the logic involves state that can go wrong in rare orderings (save/restart, sync, retries). Model it before you trust it. The two-step version lets you confirm the rules first.

```text
Read the save/restart logic. List the states and actions you'd model,
and propose invariants in plain English. Don't write TLA+ yet —
I'll confirm the rules first.
```

```text
Write the TLA+ spec with those invariants, run TLC, and show me any
counterexample as a numbered list of steps. Then reproduce each
counterexample in the real app before proposing a fix.
```

**When:** a roadmap was written for the old pace of building and you want it re-thought.

```text
Here's our roadmap for next quarter: [roadmap]. Here's our prioritized backlog: [backlog].

Assume it's now 10x cheaper to build things, but we have the same review capacity, the same amount of user attention and the same decision-making process. Taking that seriously, how would you rewrite the roadmap? What could we try that isn't on it? Divide each estimate by 30. What would have to be true to hit that, sorted into real constraints, inherited constraints and verification gaps? Which decisions are we debating that we should test instead, and what's the cheapest test, with success criteria and kill dates? What would we need to ship safely at this pace? What should we stop doing? Don't water the answer down to fit our current pace.

If you were a two-person startup starting today with the latest AI tools, going after our product's customers, where would you start, what would you deliberately not build, and what do our users put up with today that you'd get rid of? Which of those could we build ourselves in two weeks, and what would stop us?
```

Sources: [field guide](../claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md) · [HTML effectiveness](../claude/blog/2026-05-20-using-claude-code-the-unreasonable-effectiveness-of-html.md) · [how to get dangerously good with AI agents](../X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md) · [TLA+ field note](../field-notes/tla-plus.md) · [your ambition is your agent's bottleneck](../X/AddyOsmani/2026-12-02-your-ambition-is-your-agents-bottleneck.md)

---

## 4. Handing off a task: define "done"

The rule every note repeats: say **what done looks like**, **what must not change**, and **when to stop and ask**.

**When:** any non-trivial task. A brief template that works for code or writing. The last line does the most work.

```text
Goal: [what I want, and why it matters]
Context: [who this is for, what already exists, files to read first]
Done looks like: [the exact output, the format, the length]
Avoid: [mistakes I've seen before, things I don't want]
Check your work: [how to test it before you show me]
Before you start, ask me up to five questions about anything unclear.
```

**When:** a clear engineering task you want finished without check-ins.

```text
Migrate the payment endpoints from the old client to the new one.
Done means: every endpoint uses the new client, the old client is deleted, and the test suite passes.
Stop and ask me only if a test fails for a reason you can't explain.
```

```text
Move the web app off the v1 API, it shuts down next month. We're done when nothing in there calls v1 anymore and there's a test that shows people stay logged in. Leave the mobile routes alone for now, and remember that for later threads.
```

**When:** handing an issue to an agent that runs on its own (in the cloud or in a "factory" loop). Fence off what it must not touch, name the checks, and make it stop at a draft PR.

```text
Read GitHub issue #123 and the repository instructions before changing code. Implement only the stated acceptance criteria. Do not modify authentication, billing, migrations, or existing test assertions. Work in a branch and keep the diff reviewable. Run npm run lint, npm test, and npm run build. If a required check cannot run, stop and explain why. Open a draft pull request with the checks you ran, the remaining risks, and any decision a human still needs to make. Do not merge.
```

**When:** a performance or quality goal. Give a number, a fence and ask for proof.

```text
Checkout feels slow on cheap Android phones. Find out why and get it
under two seconds without changing the payments API. Send me a
recording of before and after.
```

**When:** something is slow, you don't know why, and you want only changes that measurably help.

```text
Converting long documents with this library is slow. Find out why. Measure it first, then fix the biggest cause. Keep a change only if it's clearly faster and every test still passes, and show me the times before and after.
```

**When:** there's a score or a test to beat and a time budget, and you want the method left open.

```text
Implement a strong chess engine. The rules are in RULES.md in your workspace, and you have one hour, after which the workspace is scored as it stands.
```

**When:** you're giving it several sources, and want to surface conflicts and see that it read them.

```text
Also tell me what in [the drawings] doesn't match up.
```

**When:** you have a sketch of what you want. Attach the image instead of describing it.

```text
Here's my whiteboard sketch ([path to sketch]). Turn it into the working product, and let me see the sketch beside it.
```

**When:** the agent has to work an app with the mouse. Spell out the controls so it doesn't spend screenshots discovering them.

```text
The screen shows a jigsaw puzzle of 144 pieces, lying loose on a table. Put it together, using the mouse. There is no picture of it to look at.

- Drag a piece to move it.
- Scroll over a piece to turn it: each scroll click turns it 15 degrees, down for clockwise, up for counterclockwise.
- Two pieces that belong side by side click together when one is let go or turned within about a quarter of a piece's width of its place beside the other, and within 12 degrees of the same angle. From then on they move and turn as one. Pieces that don't belong side by side never click together.

Do it the way a person would: the border first, then the parts you recognise, then fill in the rest. Any piece can be moved or turned again at any time, and the screen updates at once. Keep going until the whole picture is together. You can take up to 900 actions.
```

**When:** you're starting something big and want a high bar. Ask it to use the result itself.

```text
Build a [thing]. [What it should feel like.] It has to work on my phone. Play it yourself, then cut me a trailer.

Keep in mind that I need this to have an incredibly high bar for detail and quality.
```

**When:** you want the agent to write down the task as a contract and prove each line (a bug-fix loop).

```text
Before any change, write the contract:
goal, inputs, output, constraints, done_when.
Read only the docs the map points to for this task.
Write decisions and dead ends to PROGRESS.md as you go.
You are not done until every done_when line has evidence
from a command you ran, not from your own judgment.
```

```text
1. Write a test that fails on the current code. Run it. Show the red.
2. Fix. Run the full suite.
3. Report EXPECTED vs SAW for anything still red.
4. Same result twice: stop and send me the contract,
   what you tried and what you saw.
5. Hard cap: 3 attempts.
```

**When:** a goal that a second model should check each turn. Say what must not change, keep the test off limits, and have it print the evidence.

```text
/goal [the condition that must hold]. No edits to [the code that must stay] or the test. Print [the evidence] each round. Or stop after 25 turns.
```

**When:** before a big change, the tests come first. Review them yourself, then lock them with a deny rule so they can't be edited to pass.

```text
We're going to [the change, and why]. Before we change any code, write the tests that tell us when it's done, and put them in [folder].
Focus on what could look fine and still be wrong, like [what you're worried about]. Test real flows from the outside, so any good solution passes. Where the behavior has to stay the same, run generated inputs through today's code and save the results to compare against later.
I'm going to read every test, so keep the set small. Show me which ones fail today and why, and then stop so I can review them.
```

**When:** you're splitting a project into several threads.

```text
Here's what needs to happen:
1. [Task and why]. It's done when [check].
2. [Task and why]. It's done when [check]. It needs the first one, so wait until that's merged.
Propose the threads and wait for my go-ahead. Run three at a time at most, and not two that touch the same files. If one reports back without the output of the check, send it back.
```

Sources: [Greg Isenberg](../X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md) · [Opus 5.5](../claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md) · [rethinking Claude Code best practices](../claude/blog/2026-12-16-rethinking-claude-code-best-practices.md) · [how I use Claude Code](../X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md) · [harness, loop and graph](../X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md) · [do you need a software factory](../X/AddyOsmani/2026-08-27-do-you-need-a-software-factory.md) · [getting the most out of Opus 5.6](../claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md)

---

## 5. Steering a long run

**When:** you want it to keep working without asking permission for every step, but still stop for anything risky.

```text
When a step doesn't need my input, keep going. Put status notes in the same message as your next action.
Stop and ask only when you can't continue without me, or before anything destructive: deleting data, force-pushing, or changing anything outside this repository.
```

```text
If it's easy to undo, just make the call and let me know what it was.
If you want to change the save format, or merge, ask me first and say what you'd pick. Anything touching the same files, like board physics, stays in the same thread. Commit and push as you go, and leave me a build I can try.
```

**When:** the plan will meet surprises, and you want a record of where it changed.

```text
Keep an implementation-notes.md file. If you hit an edge case that forces you to deviate from the plan, pick the conservative option, log it under 'Deviations', and keep going.
```

**When:** the session is long enough to compact. Also name anything that must never change.

```text
On long tasks, keep a NOTES.md with the goal, what we decided and why, what didn't work, and what's next. Go read it after you compact.
Don't rename the [key/name]. [What] depends on it.
```

**When:** it keeps going back over earlier answers.

```text
Once you have answered something, treat that answer as done. Focus on what I'm asking now, and don't go back over an earlier answer unless I ask about it or point out a problem with it.
```

**When:** you want its reasoning, but short.

```text
Explain why you chose this approach in three sentences.
```

**When:** you have several sessions running (in the desktop app, one session can read the others).

```text
Which of my sessions need me, and are [change A] and [change B] about to conflict?
```

**When:** you add something in the middle of a run and don't want it to start over.

```text
When I add something mid-run, steer, don't restart. Keep the goal and finished work, re-check only what my change affects.
```

**When:** one part might get stuck, and you want the rest finished anyway.

```text
If one part is blocked, try another approach inside the task and keep going. Finish everything else, then tell me exactly what you couldn't do and why.
```

**When:** requirements change partway, and you have a marked-up picture of what should change.

```text
here's a picture of what I have, don't change anything that's not marked.
```

**When:** a long task will leave the terminal quiet and you want to know what's happening.

```text
Before you start, tell me in a sentence or two what you plan to do. While you work, give me a short update whenever you start a major new part of the work, change your plan, or launch something slow.
```

Sources: [getting the most out of Opus 5.6](../claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md) · [Opus 5.5](../claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md) · [how I use Claude Code](../X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md) · [field guide](../claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md) · "Claude Opus 5.6" prompt screenshot (author unknown, saved 2026-12-22)

---

## 6. Big or parallel work: subagents and workflows

**When:** the same check has to run over many independent parts. Give each part to its own subagent, and check its evidence.

```text
Audit every service in services/ for the retry bug in the linked issue.
Give each service to its own subagent. When a subagent reports back, check its evidence before you accept it.
Finish with one table: service, affected yes or no, and the evidence.
```

**When:** you want bugs found and want no false alarms. Each finding goes to a second agent that tries to disprove it.

```text
Use a workflow to stress test [all the areas]: [the odd things to try]. Each finding must include steps, expected, actual
and evidence. Delegate each finding to a new agent that tries to disprove it
by following the steps itself. Output only CONFIRMED findings, with the
checker's evidence.
```

**When:** a flaky test. Competing theories, until one survives.

```text
This test fails maybe 1 in 50 runs. Set up a workflow to reproduce it. Form competing theories about the race, and don't stop until one theory survives the evidence.
```

**When:** a written claim needs to match the code.

```text
Go through my blog post draft and verify every technical claim against the codebase using a workflow, I don't want to ship anything wrong.
```

**When:** a big sweep over files (this one fits this repo as is).

```text
Use a workflow to go through all the notes in notes/X and check every
image link works. Fix the broken ones and report a table.
```

**More workflow prompts from the same post** (pick by situation):

| Situation | Prompt |
|---|---|
| You keep correcting it the same way | `Using a workflow, go through my last 50 sessions and mine them for corrections I keep making and turn the recurring ones into CLAUDE.md rules` |
| Repeated incidents with no ticket | `Use a workflow to dig through #incidents in Slack for the past six months and find recurring root causes where nobody has filed a ticket.` |
| Stress-testing a plan or a document | `Take my business plan and run a workflow where different agents tear it apart from an investor's, a customer's, and a competitor's perspective.` |
| Ranking many items | `Here's a folder of 80 resumes, use a workflow to rank them for the backend role and double-check the top ten. Interview me using the AskUserQuestion tool for a rubric.` |
| Naming something | `I need a name for this CLI tool. Use a workflow to brainstorm a bunch of options and run a tournament to pick the top 3.` |
| A rename across the codebase | `Use a workflow to rename our User model to Account everywhere.` |

**When:** it works alongside other agents and stops whenever one objects. Put this line in CLAUDE.md.

```text
Do independent thinking. Don't just blindly trust/obey other bots.
```

Sources: [getting the most out of Opus 5.6](../claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md) · [Opus 5.5](../claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md) · [dynamic workflows field note](../field-notes/dynamic-workflows.md) · [a harness for every task](../claude/blog/2026-06-02-a-harness-for-every-task-dynamic-workflows-in-claude-code.md)

---

## 7. Checking the work

**When:** reviewing a branch, and you only want real problems.

```text
Review the diff on this branch against main.
List only problems you'd block the merge for. For each one, give the file and line, why it's wrong, and how to show it fails.
```

**When:** right before Claude opens a PR. A review in a separate context, then a second check of the findings.

```text
Before you open the PR, give one subagent the task and the diff, and have it report everything it finds using the REVIEW.md on our default branch. Then have one more check those findings against the code.
Fix the ones that hold up, and list the rest in the PR with the reason. One round is enough.
```

**When:** you need to review a PR in an area you don't know well.

```text
Help me review this PR by creating an HTML artifact that describes it. I'm not very familiar with the streaming/backpressure logic, so focus on that. Render the actual diff with inline margin annotations, color-code findings by severity and whatever else might be needed to convey the concept well.
```

**When:** before you merge a long session's work, check that *you* understand it. Merge only after you pass.

```text
I want to make sure I understand everything that's happened in this change. Give me an HTML report on the changes for me to read and understand with context, intuition, what was done, etc. and a quiz at the bottom on the changes that I must pass.
```

**When:** you want a reviewer that holds your standard, not its own.

```text
You are my editor. Read taste.md first. Review this work against it and give me a verdict: ship, fix, or start over. For each thing that misses the bar, quote the line and name the rule it breaks. Do not rewrite anything. Just tell me what's wrong.
```

**When:** people will see the result (a page, chart, game or 3D scene) and you can leave it running for hours.

```text
Get a rough version working end to end. Then spend most of your time looking at what you made and improving it. Render it, zoom in, and fix whatever looks worst. If it's interactive, play with it like I would.

When you think you're done, treat that as your first draft. Have a fresh subagent critique it like a picky expert would, and then take another full pass. At the end, tell me what's still weak or what you couldn't check.
```

**When:** the first version is good and you want a second round. Say exactly how to improve it, not just "improve it".

```text
This is lovely. Let's take it further.
1. Make every crop look good enough to eat. Bigger, closer, glossy and ripe at harvest, so each one is obvious at a glance, even on a phone.
2. Give each part of the season its own light and mood: frost and long shadows in late winter, blossom and a passing shower in spring, high bright sun in summer, gold and low light at the end. You should know the time of year before you read the number.
3. Add a dozen little stories that move on as the weeks go by, the kind a child would go looking for.
4. Cleared beds should look cared for, not dead.
5. The panel on the left should look as finished as the picture.
Then go through weeks 8 to 30 in order at full size. Fix anything crowded, clipped, floating or overlapping, and any two neighbouring weeks that look the same. Keep the facts, the formulas and the friendly messages working as they do now.
```

**When:** it spends too long testing small changes. Put this in CLAUDE.md.

```text
Run the tests for what you changed, once. Run the full suite once at the end.
Don't benchmark, compare old and new, or re-run passing tests unless I ask.
Do what I asked. If you notice other work worth doing, list it at the end and leave it alone.
For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.
```

Sources: [getting the most out of Opus 5.6](../claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md) · [Opus 5.5](../claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md) · [rethinking best practices](../claude/blog/2026-12-16-rethinking-claude-code-best-practices.md) · [HTML effectiveness](../claude/blog/2026-05-20-using-claude-code-the-unreasonable-effectiveness-of-html.md) · [field guide](../claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md) · [Greg Isenberg](../X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md)

---

## 8. Understanding and sharing the result

**When:** you don't understand some code, and want an explainer you'll read once.

```text
I don't understand how our rate limiter actually works. Read the relevant code and produce a single HTML explainer page: a diagram of the token-bucket flow, the 3–4 key code snippets annotated, and a "gotchas" section at the bottom. Optimize it for someone reading it once.
```

**When:** you need buy-in from people who start with the same unknowns you had.

```text
Package the prototype, the spec, and the implementation notes into a single doc I can drop in Slack to get buy-in. Lead with the demo GIF.
```

Sources: [HTML effectiveness](../claude/blog/2026-05-20-using-claude-code-the-unreasonable-effectiveness-of-html.md) · [field guide](../claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md)

---

## 9. Editing data that is awkward in text

**When:** sorting, tuning or picking values is easier by hand than by typing. Ask for a throwaway one-file editor, and **always end with an export button** ("copy as Markdown / JSON / prompt / diff").

```text
I need to reprioritize these 30 Linear tickets. Make me an HTML file with each ticket as a draggable card across Now / Next / Later / Cut columns. Pre-sort them by your best guess. Add a "copy as Markdown" button that exports the final ordering with a one-line rationale per bucket.
```

```text
Here's our feature flag config. Build a form-based editor for it, group flags by area, show dependencies between them, warn me if I enable a flag whose prerequisite is off. Add a "copy diff" button that gives me just the changed keys.
```

```text
I'm tuning this system prompt. Make a side-by-side editor: editable prompt on the left with the variable slots highlighted, three sample inputs on the right that re-render the filled template live. Add a character/token counter and a copy button.
```

Also good for: curating datasets, annotating a transcript, and picking colors, easing curves, crop regions, cron schedules or regexes.

Source: [HTML effectiveness](../claude/blog/2026-05-20-using-claude-code-the-unreasonable-effectiveness-of-html.md)

---

## 10. Hardening the repo (once per project)

These come from one post, in order. Most end with "just give me the list for now", so you decide before anything changes.

**When:** your CLAUDE.md is full of "never" and "always". Move what you can into rules the agent can't argue with.

```text
I want to enforce my hard rules. Go through my CLAUDE.md files, rules, skills and subagents, and list every hard rule, like the lines that say never, always, must or don't.
For each one, tell me if it could be a deny rule, a hook or a CI check, or if it needs judgment and should stay. If it only counts for one skill or subagent, say so, because a deny rule counts all the time. Keep one plain sentence in CLAUDE.md too, because auto mode and Project threads read it. Just give me the list for now.
```

**When:** before giving the agent more autonomy. Find what can't be undone.

```text
Go through our scripts, CI config and README, and list the commands that can't be undone here, so anything that publishes, deploys or deletes data. For each one, propose a deny rule for .claude/settings.json and tell me which other ways to run it wouldn't match. Don't run any of them, and leave my .env files closed. Just give me the list for now.
```

**When:** you want cloud sessions to work on this repo.

```text
Set up a cloud environment for this repo. Install the dependencies and run the tests as they are, without changing, mocking or skipping anything, because a failure tells us what's missing.
Then add what's needed: only the hosts we really use, commands for the setup script, environment variables with test values, and a network secret for every API that needs a real key. Include anything you had to install or start yourself. If you can't change the environment from here, give me the list instead.
```

**When:** the agent should verify changes by *running* the app, not just the tests.

```text
Write a skill at .claude/skills/verify/SKILL.md that explains how to check a change by really running this project, the way someone would use it. Include the exact commands to install it, start it and get test data in. It has to work in a cloud session, so from a fresh clone, without a screen and with test data only.
For every change, it should go through the part that changed, try something that should fail, and show the output or a screenshot.
Follow it yourself in a fresh clone and fix the steps that don't work. If something in the project is slow or flaky, tell me about it.
```

**When:** you want one command that says "ready for a PR".

```text
Write scripts/check.sh with the checks that have to pass before a PR, including the tests in [folder]. Look at our CI and README for the commands.
It runs on Ubuntu, in cloud sessions and in CI, from a fresh clone. So install dependencies and start services, but only when that's needed. Run every check, end with a short list of what failed, and exit with an error if anything did.
It runs often, so leave out what takes more than [two minutes] and tell me what you left for CI.
```

```text
Add a GitHub Actions workflow that runs scripts/check.sh on every PR, plus the checks we left out because they're slow. Don't put the job behind a condition, and don't give it any deploy secrets.
Then write .github/CODEOWNERS with every file that decides what passes, owned by [team]. Show me both, and tell me the name of the job I should require.
```

**When:** ⭐ **Important.** You want Claude unable to finish while tests, types or lint fail. Exit code 2 is what matters: with exit 1 Claude just finishes anyway, but with exit 2 it gets the errors and keeps working ([why](../claude/blog/2026-12-16-rethinking-claude-code-best-practices.md)). The last step proves the hook really works.

```text
Please add a Stop hook in .claude/settings.json that runs our quick tests, types and lint checks whenever you attempt to complete. Please output errors to stderr and return an exit code of 2 when they fail. The checks should run for under a minute, not be run if no code was changed and not be run more than three times in a row. Then, please intentionally break a test and show me that the hook sends you back to fix it.
```

**When:** the repo has no end-to-end test suite and you want one the agent can check its work against. Step 2 matters most: fix the list of user journeys before anything gets built on it.

```text
1. Identify the critical user journeys based on the codebase
2. Help me check the list
3. Set up the test framework (Playwright is a good default choice)
4. Make one of the user journeys pass using seeded data and a one-line command
5. Add the rest of the journeys – write each test one by one and make it pass
6. Make it run on a real browser – make sure it finds things the way a user would, like a button by its label
7. Put the test command in CLAUDE.md – then write a hook that stops the agent from changing tests without asking, and another that makes sure the test command gets run
```

**When:** the same bugs keep coming back.

```text
I want to stop the same bugs from getting through twice. Use gh to go through the review comments and reverts on our last 50 merged PRs, and find the problems that came up in at least two of them.
For each one that CI or REVIEW.md doesn't cover yet, propose a test or a lint rule, or one line for REVIEW.md if those can't catch it. Link the PRs, and just give me the list for now.
```

**When:** a new model comes out. Run it on every project.

```text
Read this entire project and find everything that's broken, inconsistent, inefficient, or no longer needed. Fix what you're sure about and list the rest for me to review.
```

**When:** a new model comes out, and your instructions were written for the old one. It proposes cuts and waits for your yes.

```text
Before anything, read my project instructions, CLAUDE.md, custom instructions and saved prompts. Keep everything that still works. Flag only rules that fight how you behave now: forced long answers, "always explain every step", rules written to make older models try harder. Quote each line, propose the smallest change, edit nothing until I say yes.
```

The end of [rethinking Claude Code best practices](../claude/blog/2026-12-16-rethinking-claude-code-best-practices.md) has a long "Set up this repo for long-running sessions" prompt that runs this whole section in one go. Paste it from there.

Sources: [rethinking best practices](../claude/blog/2026-12-16-rethinking-claude-code-best-practices.md) · [testing for coding agents](../X/AddyOsmani/2026-12-18-testing-for-coding-agents.md) · Alex Albert, quoted in [harness, loop and graph](../X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md) · "Claude Opus 5.6" prompt screenshot (author unknown, saved 2026-12-22)

---

## 11. Keeping memory, skills and taste files useful

**When:** setting up an agent's notes about you for the first time.

```text
Interview me so you can fill in me.md, voice.md and facts.md. Ask one question at a time and wait for my answer. Start with what the business does and who it's for, then how I make decisions, then what I never want said about us. Stop after 25 questions and write the files.
```

**When:** at the end of a session, so the next one starts smarter.

```text
Before you finish, update the brain. What did you learn about me, this project or this person that you'd want to know next time? Add it to the right file with today's date. If something in there is now wrong, fix it and say what changed.
```

**When:** the notes have grown and may contradict each other.

```text
Read every file in brain/. List anything that looks out of date, anything two files disagree about, and anything that's written down twice. Ask me about each one before you change it.
```

**When:** you'll continue in a new session.

```text
We're going to continue this in a new session. Write handoff.md with:
- what we decided, and why
- what's finished and what's left
- the files that matter
- what we tried that didn't work
Keep it under one page.
```

**When:** you just did something you'll do again.

```text
Turn what we just did into a skill. Include:
- when to use it
- the steps, in order
- the checks to run before calling it finished
- every mistake I corrected you on today
Keep it to one page and save it as skills/[name]/SKILL.md.
```

**When:** a skill exists and you want to know if it's any good.

```text
Run the [name] skill on every case in evals/[name]/cases. Grade each result with evals/[name]/grader.md, using a different model. Write a table of scores to evals/[name]/results/[today].md. List the three worst cases and explain why each one failed. Then suggest one change to the skill that would fix the most failures.
```

**When:** your taste file has a history of approvals and rejections.

```text
Read taste.md and the last 20 things I approved or rejected. Tell me what my rules seem to be, including any I haven't written down. Show me the evidence for each one.
```

Source: [Greg Isenberg](../X/GregIsenberg/2026-12-03-how-to-get-dangerously-good-with-ai-agents-claude-grok-bot-gemini-etc.md)

---

## 12. Recurring and cloud work

**When:** a check should run every night with no one watching. Say what to do when it fails and when nothing does.

```text
/schedule every night, [exercise the app in every mode]. If [something breaks], open a PR
with a repro and a fix. Otherwise stop.
```

**When:** handing a task to a cloud session. Each one names the proof.

```text
claude --cloud "npm test fails maybe one run in four. Find the flaky test, fix the root cause in the code (not the test), and prove it by running the suite at least 30 times in a row."
claude --cloud "docs/API.md is out of date with src/server.js. Rewrite it so every endpoint, parameter, default and response shape matches the code. Start the server and run each curl example to check"
claude --cloud "Make src/logger.js emit one JSON object per line, keep LOG_LEVEL, and log method, path, status and duration_ms as fields. Add a test for the logger."
```

**When:** a long cloud run you won't watch. Save it as `prompt.txt` and run `claude --cloud "$(cat prompt.txt)"`.

```text
[What needs to happen, why, and what's out of scope.]
You're done when scripts/check.sh passes, including the tests in [folder]. Those tests check the work, so solve the real problem and not just the cases they cover.
I won't be around, so make the small decisions yourself and commit as you go. If you can't reach something you need or a test looks wrong, push what you have and tell me what's blocking you.
Open a PR with how you tested it and the output, the decisions you made, the risk, and how to revert it. Leave the merge to me.
```

**When:** standing instructions for a Project (every thread reads them).

```text
This project is for [what it covers, and in which repo].

You're done when scripts/check.sh passes and you've followed .claude/skills/verify/SKILL.md. Include the output when you report back.

[These tests and files] are off limits, because they decide what passes. If one looks wrong, or you can't reach something you need, stop and say what's blocking you instead of working around it.

Ask me before [anything that leaves the repo, like a deploy or a message]. Open a PR when you're done.
```

Sources: [how I use Claude Code](../X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md) · [Claude Code in the cloud](../claude/blog/2026-10-06-claude-code-in-the-cloud.md) · [rethinking best practices](../claude/blog/2026-12-16-rethinking-claude-code-best-practices.md)

---

## Slash commands the notes recommend

| When | Command |
|---|---|
| Review the change you're on | `/code-review` (`high 1234`, `--fix`, `--comment 1234`, `ultra`) |
| Commit, push, open a PR and watch it until merged | `/ship` (`41`, `high`, `stop`) |
| Watch an existing PR: CI failures, conflicts, comments | `/steward 41` |
| Check a change by running the app | `/verify` |
| See what your CLAUDE.md files cost in context | `/context` |
| Write first-pass auto-mode rules | `/auto-mode-setup`, then `claude auto-mode critique` |
| Audit a prompt or an agent harness you built | `/claude-api prompt-audit`, `/claude-api harness-audit` |
| Build an eval, then improve against it | `/claude-api build-eval`, `/claude-api hillclimb` |
| Set up a recurring cloud task | `/schedule` |
| Find old writing rules in your CLAUDE.md | `/doctor prompt-audit` |
| Review a skill workflow on recent commits | `Use code-review-and-quality on the last 4 commits.` |

Sources: [the work after you open a PR](../claude/blog/2026-11-24-the-work-after-you-open-a-pr.md) · [rethinking best practices](../claude/blog/2026-12-16-rethinking-claude-code-best-practices.md) · [unhobbling agent harnesses](../claude/blog/2026-12-08-unhobbling-agent-harnesses.md) · [automating eval design](../claude/blog/2026-09-28-automating-eval-design-and-hillclimbing.md) · [when to use skills](../notes_for_crash_course/12-when-to-use-skills.md) · [getting the most out of Opus 5.6](../claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md)

---

## What was filtered out

All 115 `.md` notes were scanned: every plain or `prompt`/`text` code block (113 blocks), plus quoted prompts and "Example prompt" lists in the prose. About 90 candidates were found. Left out:

- **Config and file templates, not prompts:** REVIEW.md, SKILL.md and subagent frontmatter, `approvals.yml`, `CODEOWNERS`, the daily-brief `agent.md`, cloud environment settings, the path-scoped rule example.
- **Diagrams and tables in code blocks:** most of the 30 blocks in the Mori harness note (loop levels, exit types, failure modes). These are useful ideas, but not prompts. Its two prompt blocks are in section 4.
- **CLI output and file trees:** `claude plugin validate/test` output, the mod folder tree.
- **Duplicates:** Addy Osmani's shipping guide repeats the `/code-review`, `/ship` and `/steward` blocks from the Claude blog. The token-weather mod prompt appears twice. Only one copy of each is kept here.
- **Too specific to reuse:** the one-line examples `claude --cloud "Fix the flaky test in auth.spec.ts"` and the like, and the pre-workflow draft prompts in the dynamic-workflows note (kept only the final version).
- **Long one-off build prompts:** the token-weather mod spec and the "Set up this repo for long-running sessions" prompt. They're linked from their sections, not copied here.
- **YouTube, Stanford and crash-course notes:** these summarise talks and don't give copy-ready prompts, apart from the skill-review line in the slash-command table.
