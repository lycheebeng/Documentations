<!-- Generated from ../03-planning.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 3

# Planning: slice the work before you hand it over

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. An agent keeps getting something wrong. What do you check before blaming the model? — Answer: The environment: did it have the right context, could it check its own work, was the task small and clear? (Lesson 0)
2. What is the ratchet? — Answer: Each real mistake becomes a fix in the strongest layer you can afford: structure → machine check → test → rule. (Lesson 1)
3. What is a validation contract, and when do you write it? — Answer: A short list of checkable "done" statements, invariants and limits, agreed before the agent writes code. (Lesson 2)

- **Size the process to the work** A one-line fix goes straight to implementation. A feature gets a plan and tickets. Don't run every step on every task.
- **Slice vertically** Each ticket cuts a thin path through every layer, can be checked on its own, says what blocks it, and fits one fresh session.
- **Plan the decisions, not the keystrokes** Put data model, interfaces and anything user-facing at the top of the plan. Give the agent a goal and a clear definition of done.
- **Bound it, then delegate** Unbounded agents build "enterprise-grade complexity". Hand off isolated work, keep the judgement work, and match agent count to your review rate.

This lesson ends with a checklist you can tick off ↓

1

**Size the work** skip, light or full process

2

**Slice** vertical tickets · blocked-by

3

**Write the plan** decisions first, mechanics last

4

**Review the plan** fresh session, staff-engineer eyes

✓

**Ready to delegate** one ticket per fresh session

**Plan turns out wrong mid-build** → close the unfinished tickets → fix the spec → slice again. Don't patch tickets by hand.

A plan is the cheapest place to change your mind: a quick read of a two-hundred-line plan instead of two thousand lines of generated code.

## Why it works

### A plan is the cheapest review

Planning "turns a long, frustrating code review into a quick read of a two-hundred-line plan. You get to review a decision before it's built". A design review is "the cheapest place to catch a wrong turn". [f] [o]

### Good plans let agents run longer

With a good plan, "the model can often build it all in a single pass". Kun Chen, who runs 20–30 agents, says plan quality determines how long they can run unattended. [o] [c]

### Small tickets stay in the smart zone

Model quality drops well before the context limit. Matt Pocock gets nervous around 150k tokens and sizes tickets to fit. One ticket per session keeps each run sharp. [p] [t]

### Each phase leaves a file

Spec, plan and tickets are files, so the next phase can start from a clean context instead of a long, drifting chat. [t]

### Decomposition is the bottleneck

Once you run agents in parallel, "the biggest bottleneck at this level is decomposition": defining the right slices to delegate. [u]

### Agents optimise locally

An agent rewarded for finishing a goal bolts on features. Without bounds you get a "Simpson car" (Ronacher) or "enterprise-grade complexity" in two weeks (Zechner). [r] [z]

## Size the process to the work

Every source with a full pipeline also has a short path. Pick the path before you pick the skills.

| Work | Path | Source |
|---|---|---|
| **Small, obvious change** | Skip the plan and implement. "Not every task needs every skill. Smaller tasks can skip steps." | [k] [p] [lt] |
| **Bug fix** | debugging → TDD → code review | [k] |
| **New feature** | spec → planning → incremental → TDD → review → shipping | [k] |
| **Larger feature** | spec (Markdown or GitHub issue) → sub-issue tickets → parallel worktrees → one big PR | [p] |
| **Larger product** | A full method with roles and phases, such as BMAD or gsd-core | [b] [d] |

### Two heavy methods, each with a light path

### BMAD

Named roles: Mary (analyst), John (PM), Winston (architect), Sally (UX), Sofia (product owner, turns notes into build steps) and Amelia (dev), with a `bmad` chief of staff that routes work. It "keeps decisions explicit and sizes the process to the work, so it saves tokens on rework rather than per call". Its build skill says to "Skip obvious, low-risk mechanical maintenance". Suited to a larger product. [b]

### gsd-core

Five phases: Discuss, Plan, Execute, Verify, Ship. Fresh-context subagents keep the main session slim and avoid "context rot". The light paths: `gsd-fast` runs "a trivial task inline — no subagents, no planning overhead"; `gsd-quick` keeps atomic commits and state tracking "but skip[s] optional agents". `gsd-mvp-phase` plans a phase "as a vertical MVP slice". [d]

### Re-check the size itself

Estimates (yours and the model's) were sized for human-speed work. Addy's rule: divide by 30, "three months becomes three days, three weeks becomes tomorrow". Don't commit to that number. Sort what stands in the way: [v]

- **Real constraints** (legal review, a migration that takes 40 hours, two weeks' notice): start on them today.
- **Inherited constraints** ("QA needs a week", "The agent said it would take a week"): question each one.
- **Verification constraints**: invest here. They decide how fast you can safely go.

## Slicing: vertical tickets with blocked-by edges

A vertical slice (a "tracer bullet") cuts one narrow path through every layer, so it works and can be checked on its own. A horizontal slice ("all the database", then "all the API") can't be checked until the end. [m] [g]

### Horizontal (avoid)

```
1. Build the progress table
2. Build all progress endpoints
3. Build all progress UI
4. Wire everything together
```

### Vertical (do)

```
1. Learner marks a lesson complete
   (schema + API + button + test)
2. Learner sees % done on a course
   blocked by: 1
3. Learner sees a progress list
   blocked by: 1
```

Example written for this lesson.

### What each ticket carries

- **Acceptance criteria** that pass or fail. [t]
- **Blocked by**: the tickets that must finish first. "'Blocked by' tells the loop which ticket can be picked next." [t]
- **A size that fits one fresh session** (the smart zone). [t] [p]
- **Coverage**: the phase is done when every user story maps to a ticket. [t]

For work too big for one session to hold, Pocock's `wayfinder` skill plans "a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets". [m]

From the installed skill files:

- Addy's `planning-and-task-breakdown` sizes tasks XS (1 file) to XL (8+ files, "Too large — break it down further"). Split a task if its acceptance criteria need more than 3 bullets, or if its title contains "and".
- Pocock's `to-tickets` treats a wide refactor (rename a column everywhere) as the exception to vertical slicing: expand (add the new form beside the old), migrate call sites in batches, then contract (delete the old form).

## Plans an agent can execute

A plan breaks a spec into ordered tasks. Superpowers' `writing-plans` is for when "you have a spec or requirements for a multi-step task, before touching code". Addy's `planning-and-task-breakdown` is also for "when a task feels too large to start". Writing the spec itself is [lesson 2](../02-idea-to-spec.html). [s] [g]

### Lead with the decisions you'll change

> "Write an implementation plan in HTML, but lead with the decisions I'm most likely to tweak with: data model changes, new type interfaces, and anything user-facing. Bury the mechanical refactoring at the bottom, I trust you on that part." [n]

HTML plans can carry mockups, data flow and the code you'll want to review. The prompt from the notes: [l]

> "Create a thorough implementation plan in a HTML file, be sure to make some mockups, show data flow and add important code snippets I might want to review. Make it easy to read and digest."

### Give a goal and a check, not a script

Model estimates and step lists recite how humans used to work. "Give the agent the bigger goal, guardrails, and a clear definition of done. Don't script the steps." [v] Lauren Tan gives agents five things: the goal, a pass/fail done-check, the evidence to bring back, the facts already known, and the constraints. [lt]

Why not the steps: asked only to "implement a strong chess engine" in an hour, Opus 5.6 built a basic engine, played it against itself and trained a small neural network on those games, in every run, without being asked. It beat the older model's engines 98 times out of 100. A step list would have described the engine the prompt writer imagined. When there's a score, a failing test or a number to beat, give that and leave the method open. Also say what you'll judge, how long it has and whether anyone will answer questions. [op]

### Keep the plan alive in a checklist file

"Keep a checklist in TASKS.md. Tick each item when it's done, and add anything new you find." The file survives when the conversation is summarised. [e]

### When the requirements change midway

Send the change as a marked-up copy of what exists, and say "whatever is not marked stays as it was." Ask for the result in a new folder so old and new can be compared, and point at the checks you already gave ("the pass list is the same as in the last request") instead of retyping them. With a marked-up housing drawing that widened a circuit board's centre hole from 12 to 22 mm, Opus 5.6's reworked board passed all 70 checks in three of five runs; the older model's passed in none. The same pattern works for a schema, a layout or an API. [op]

### Review the plan in a fresh session

For larger tasks, open a second session and read the plan "as a staff engineer would". Look for underlying assumptions and ask the agent: "What are you unsure about?" [o] Then start the build in a new session that gets the plan files, not the planning chat. [n] [q]

> Superpowers' installed `writing-plans` skill warns: "A plan longer than the code it describes has written the code instead." Lines that decide nothing ("TBD", "handle edge cases") are the opposite failure.

## Plan mode

Plan mode is a read-only phase: the agent explores the codebase, doesn't edit files, and hands back a plan for you to accept. [h]

- **Use it for anything that spans files.** "First enter plan mode and iterate on your plan… then delegate the coding." Anthropic's cost guide says to start changes that span files in plan mode. [o] [q]
- **The agent can choose it.** Because plan mode is built as tools the model can call, it can enter plan mode on its own when it hits a hard problem. [h]
- **Watch the cost of plan-mode teams.** A team of agents running in plan mode uses about 7× the tokens of a normal session. [q]
- **Prototype when talk won't settle it.** Lauren Tan moved from plan mode (Jan 2026) to code: prototype the options side by side, write usage docs first for shared things, sketch types and interfaces for changes across modules. [lt]

## Bound every task

Mario Zechner: unbounded multi-agent coding produces "enterprise-grade complexity" in two weeks. Models trained on mediocre code optimise locally, adding duplication, over-abstraction, backward-compatibility shims and defensive bloat. "Even detailed specs leave blanks that models fill with learned complexity." [z]

Armin Ronacher calls the result a "Simpson car": agents rewarded for completing goals bolt on features while the internal complexity explodes. He started 141 repos and regularly maintains about 10–15. [r]

### How to bound a task

1. **Scope it so all the needed context is discoverable**, and keep the code modular so a task touches one area. [z]
2. **Pair it with an objective check** the agent can climb towards. [z]
3. **Say no to features** and cap generated code at what you can review. [z]
4. **Push back on shortcuts** the agent takes to reach the goal. [r]
5. **Keep critical code for yourself.** "Critical code, read every fucking line." [z]

Good fits for loose agent work, per Zechner: non-critical boilerplate, reproducing a bug from a partial report, rubber-ducking. [z]

## Dynamic workflows: a harness for each task

Before you design one, Mori's first mistake is "building the graph first": drawing a twelve-step diagram before you have watched the agent do the job once. Start with one harness and one loop, collect traces, and split work into steps only where the traces show it pays. [mo]

A default agent harness plans and executes in one context. That breaks in three ways on big jobs: [w]

- **Agentic laziness**: declaring the job done after partial progress, "for example addressing 35 of the 50 items in a security review".
- **Self-preferential bias**: the agent grades its own work too kindly.
- **Goal drift**: the goal shifts over a long run.

A dynamic workflow is a small harness the agent writes for one task. Six patterns from the post: [w]

### 1Classify and act

Sort items, then handle each type its own way.

### 2Fan out and synthesise

Many agents on parts, one merges.

### 3Adversarial verification

A separate agent tries to break the result.

### 4Generate and filter

Make many candidates, keep the good ones.

### 5Tournament

Candidates compete head to head.

### 6Loop until done

Repeat until a check passes.

**When not to:** "most traditional coding tasks do not need a panel of 5 reviewers". Parallelism and specialisation "have to earn their coordination cost". [w]

Factory's Missions show the planning side: an orchestrator writes features, milestones and a **validation contract** (up to hundreds of assertions) before any code. Workers take one feature at a time in a clean context. [y]

## What to delegate, what to keep

Sort work into two piles. Isolated work goes to background agents. The other pile is "complex tasks where the judgement *is* the work. Like a weird bug or architecture design. The big mistake is trying to paralellize the second pile." [x]

|  | Easy to verify | Hard to verify |
|---|---|---|
| **Low risk** | Batch it | Ship small, watch |
| **High risk** | Review the evidence | Your human time |

The aim is "to let good verification carry the 45 routine ones, so your judgment goes to the 5 that need it". [v]

- **Scale the fleet to your review rate.** For most people that is "a low single digit". Batch your reviews. [x]
- **Avoid false parallelism.** "Check the slices for overlap and make sure shared interfaces land first." "Five agents taking on overlapping tasks won't lead to five times the output, it leads to one merge conflict with five authors." [o]
- **Give each agent its own files.** [u] Factory went further: writes run serially, because naive 10-agent parallelism caused merge conflicts, duplicated work and inconsistent architecture. [y]
- **Strategy stays with you.** Pocock: AI is good at tactical programming (today's task) and weak at strategic design, so humans shape the system. He plans his own courses offline on index cards. [p]

## Planning in code you didn't write

**[web]** This section draws on outside web sources, the ones tagged [w…].

Addy Osmani's brownfield playbook, Sep 2026: [wosm]

- **Research pass first.** Before any plan, have the agent read the area and write a short memo that cites a file and line for each claim. Check the citations; the memo becomes the plan's context.
- **Mark zones.** Green: well tested, safe to change. Yellow: change with care. Red: untested, or money and auth. A human leads there.
- **Zero-risk first tasks.** Start with work that can't break anything (tests, docs, logging) to learn how the agent handles this codebase.
- **"Lock today's behavior before you let anything improve it."** Characterization tests pin what the code does now, right or wrong. Write them in a separate session from the one that makes changes, so it can't bend them.
- **A migration is done "when the old path is demonstrably gone"**, not when the new one works.

DORA's 2025 report found that tightly coupled systems see little or no benefit from AI. [wdor] In a tangled codebase, the first tickets may need to be decoupling work.

## Worked examples

### 1Re-planning after drift [t]

Halfway through, the tickets no longer match what you want. Don't edit the tickets.

1. Close the unimplemented tickets.
2. Grill again and update the PRD.
3. Run `to-tickets` again.
4. Implement from the new tickets.

Why: "the PRD is the single source of truth". Edited tickets drift away from it.

### 2A loop that picks tickets [t]

Pocock's Sandcastle loop gives the agent the PRD and tickets and says "work on ONE task only", then run tests and typecheck, then commit. It runs up to 3 iterations and stops when the agent prints `<promise>NO MORE TASKS</promise>`. Blocked-by edges decide what's next. Running the loop is [lesson 5](../05-implementation-loop.html).

### 3A rename across the codebase [w]

> "Use a workflow to rename our User model to Account everywhere."

The migration recipe: break the work into call sites, failing tests and modules; one subagent per fix in its own worktree; an adversarial review; then merge.

### 4SSO, divided by 30 [v]

Adding SSO was scoped for a quarter. An agent can have a working integration with a test IdP in a day. The real constraints are security review and the customers' IT admins: start those today. The missing check is automated tests against real IdP sandboxes. "It might take two weeks instead of three days, but it definitely isn't a quarter".

### 5A plan drawn as a graph [f]

A bug-fix plan as nodes: reproduce (or ask) → find the cause → try a fix → run tests (fail → back to fix, pass → review) → approval → done. That is "back pressure drawn as a diagram". When a run dies, you can "point at the node that killed it".

## Pitfalls

- **Running the full process on a one-liner.** Most daily changes don't need it. [lt] [k]
- **Horizontal tickets.** Nothing can be checked until the last one lands. [m]
- **Patching tickets instead of the spec.** The PRD and tickets drift apart. [t]
- **Scripting every step.** You get the old human-speed plan. State the goal and the check instead. [v]
- **Too much plan.** Left unchecked, an agent can generate around 1,500 unreadable Markdown design docs. Jarred Sumner avoided excessive planning. [j]
- **Reviewing a plan with nothing behind it.** Lauren Tan skips adversarial review of plans that have no artifact, because the reviewer invents risks. [lt]
- **Overlapping parallel slices.** One merge conflict with five authors. [o]
- **Parallelising the judgement pile.** Weird bugs and architecture don't split. [x]
- **Old plans going stale.** When you speed a task up, "ask if you'd still make the same plan today". [v]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**Plan mode vs. prototypes.** Addy and Anthropic: enter plan mode and iterate on the plan before coding. Lauren Tan (by Sep 2026): prototype the options in code instead, and write a plan only once the design is settled and needs splitting. [o] [q] [lt]

Default (Addy): plan in plan mode; prototype when the open question is how something feels or fits.

**Detailed plans vs. goal and check.** Superpowers and gsd-core write detailed task-by-task plans. Addy says "Don't script the steps", Lauren gives five inputs and no steps, and Sumner avoided excessive planning. [s] [d] [v] [lt] [j]

Default (Addy): goal, guardrails and definition of done; plan the decisions, not the keystrokes.

**Parallel vs. serial.** Pocock runs tickets in parallel worktrees; gsd-core runs parallel executors. Factory runs writes serially after parallel agents conflicted. Addy: parallel only where slices don't overlap, and only as many agents as you can review. [p] [d] [y] [o] [x]

Default (Addy): parallelise isolated slices, keep shared interfaces first and the fleet small.

**Fix the spec vs. grow the checklist.** Pocock: when the plan is wrong, update the PRD and regenerate tickets. Anthropic: add anything new you find to TASKS.md as you go. [t] [e]

Default (Anthropic): add small findings to the checklist; if the design changed, fix the spec and slice again.

**Ask for the whole build, or slice it?** Addy (Dec 2026): small pieces were a habit from weaker models; describe the whole thing in one ambitious paragraph and let the agent make the small decisions. This lesson, Pocock and Anthropic slice into vertical tickets that each fit a session. [ad] [t]

Default unchanged: slice into vertical tickets. Try one paragraph for the whole build when the agent can check its own work end to end (it can run and play the app) and a redo is cheap; Addy's own example is a game, not a change to a codebase others depend on.

## In Claude Code

- **Plan mode** is Shift+Tab. It's built as two tools, EnterPlanMode and ExitPlanMode, so switching keeps every tool in the request and the prompt cache stays intact. The system message tells Claude to "explore the codebase, don't edit files, and call ExitPlanMode when the plan is complete." [h]
- **`opusplan`** plans on Opus and puts the edits on Sonnet. "Measure it on your own tasks before you make it a default." [q]
- **Task lists.** The old TodoWrite tool needed reminders every 5 turns to keep Claude on its list. The Task tool replaced it: tasks have dependencies, are shared across subagents and can be changed. [a]
- **Dynamic workflows.** Ask for a workflow, or use the trigger word `ultracode`. Press `s` to save one to `~/.claude/workflows`. Cap spend in the prompt, e.g. "use 10k tokens". [w]
- **Many slices at once.** `/batch` splits 5 to 30 tasks into separate worktrees with one PR each. [o]
- **Try a bigger task.** "Pick a task much larger than you would normally assign… watch where you still get pulled back into the loop". [ly]
- **Skills you have installed:** `superpowers:writing-plans`, `agent-skills:planning-and-task-breakdown` (`/plan`), `mattpocock-skills:to-tickets`, `mattpocock-skills:grilling`, `superpowers:subagent-driven-development`, `superpowers:dispatching-parallel-agents`.

### Prompts to copy

Write an implementation plan in HTML, but lead with the decisions I'm most likely to tweak with: data model changes, new type interfaces, and anything user-facing. Bury the mechanical refactoring at the bottom, I trust you on that part.

Review this plan as a staff engineer would. List the underlying assumptions, and tell me: what are you unsure about?

Keep a checklist in TASKS.md. Tick each item when it's done, and add anything new you find.

## Quick exercise · Cadence, about 15 min

1. Start Cadence with `npm run db:migrate; npm run db:seed; npm run dev` and open `http://localhost:5173`. Pick one small feature on top of progress tracking, for example "show a learner how many lessons they finished this week".
2. In plan mode, ask for an HTML plan that leads with data model, interfaces and anything user-facing (first prompt above).
3. Run `/to-tickets` or ask for 3–5 vertical-slice tickets, each with acceptance criteria and blocked-by. Check: does each one work and get checked on its own?
4. Open a fresh session and ask it to review the plan as a staff engineer. Fix the plan, not the tickets.
5. **Stretch:** in another fresh session, implement only the first unblocked ticket.

**Agent-off check, 5 min:** Without the agent, draw the blocked-by order of your tickets. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

### Capstone, stage 2 of 7 · weekly study streak

Turn the streak spec into 3–5 tickets. The exercise above is the warm-up; this stage adds to one feature that runs from lesson 2 to lesson 8.

**Rubric, all yes to pass.** Grade it yourself, or give the artifact and this rubric to a fresh Claude session and ask for yes or no with one line of evidence each.

1. Each ticket is a vertical slice you can check on its own.
2. Each says what blocks it.
3. Each fits one fresh session.
4. The first ticket is the smallest and safest.

## Checklist

### Before you start

- [ ] **Size the work first.** Is it a small obvious change, a bug, a feature or a product? Small changes skip the plan and go straight to implementation. [k, p, lt]
- [ ] **Have a spec.** Plans break down a spec or clear requirements. If you don't have one, go back to lesson 2. [s, g]
- [ ] **Question the estimate.** Divide the human estimate by 30, then sort what's in the way into real, inherited and verification constraints. [v]
- [ ] **Sort the two piles.** Isolated work can go to agents. Work where the judgement is the work (a weird bug, architecture) stays with you. [x]
- [ ] **Old behaviour locked.** In code you didn't write, characterization tests pin today's behaviour first, written in a separate session from the change. [wosm]

### Before you call it done

- [ ] **Every ticket is a vertical slice.** Each one cuts through every layer and can be demoed or checked on its own. [t, m]
- [ ] **Every ticket has a pass/fail check.** Acceptance criteria the agent can run, not "looks good". [t, lt]
- [ ] **Blocked-by edges are written.** Shared interfaces land first, so it's clear which ticket can be picked next. [t, o]
- [ ] **Each ticket fits one fresh session.** Small enough for the smart zone, roughly under 150k tokens. [t, p]
- [ ] **Every user story maps to a ticket.** Nothing in the spec is left without a ticket. [t]
- [ ] **Decisions are at the top.** Data model, interfaces and user-facing changes first; mechanical work at the bottom. [n]
- [ ] **A fresh session reviewed it.** Read as a staff engineer would, with "What are you unsure about?" answered. [o]
- [ ] **Parallel slices don't overlap.** Each agent owns its own files, and the agent count matches your review rate. [o, u, x]

Before you start

Before you call the plan done

## Sources

- **[t]** [Grill → spec → tickets → implement → review](../../notes/notes_for_crash_course/10-grill-spec-tickets-implement-review.md), Your crash-course notes
- **[k]** [Addy's agent-skills and how they connect](../../notes/notes_for_crash_course/11-addy-agent-skills-relationships.md), Your crash-course notes
- **[s]** [superpowers](../github_repositories/coding-like-engineer/superpowers.md), Repo notes
- **[g]** [agent-skills](../github_repositories/coding-like-engineer/agent-skills.md), Repo notes
- **[m]** [mattpocock-skills](../github_repositories/coding-like-engineer/mattpocock-skills.md), Repo notes
- **[b]** [BMAD-METHOD](../github_repositories/save-tokens/BMAD-METHOD.md), Repo notes
- **[d]** [gsd-core](../github_repositories/save-tokens/gsd-core.md), Repo notes
- **[w]** [A harness for every task: dynamic workflows](../../notes/claude/blog/2026-06-02-a-harness-for-every-task-dynamic-workflows-in-claude-code.md), Anthropic, Jun 2026
- **[h]** [Lessons from building Claude Code: prompt caching is everything](../../notes/claude/blog/2026-04-30-lessons-from-building-claude-code-prompt-caching-is-everything.md), Anthropic, Apr 2026
- **[a]** [Seeing like an agent](../../notes/claude/blog/2026-04-10-seeing-like-an-agent.md), Anthropic, Apr 2026
- **[l]** [The unreasonable effectiveness of HTML](../../notes/claude/blog/2026-05-20-using-claude-code-the-unreasonable-effectiveness-of-html.md), Anthropic, May 2026
- **[e]** [Getting the most out of Opus 5.5](../../notes/claude/blog/2026-09-22-getting-the-most-out-of-opus-5-5.md), Anthropic, Sep 2026
- **[q]** [What a task costs on Opus 5.5](../../notes/claude/blog/2026-09-25-what-a-task-costs-on-opus-5-5.md), Anthropic, Sep 2026
- **[n]** [A field guide to Claude Fable: finding your unknowns](../../notes/claude/article/2026-07-06-a-field-guide-to-claude-fable-finding-your-unknowns.md), Anthropic, Jul 2026
- **[x]** [The orchestration tax](../../notes/X/AddyOsmani/2026-05-28-the-orchestration-tax.md), Addy Osmani, May 2026
- **[c]** [Agentic code review](../../notes/X/AddyOsmani/2026-06-15-agentic-code-review.md), Addy Osmani, Jun 2026
- **[u]** [Agentic autonomy levels](../../notes/X/AddyOsmani/2026-07-03-agentic-autonomy-levels.md), Addy Osmani, Jul 2026
- **[f]** [Software factories, light and dark](../../notes/X/AddyOsmani/2026-07-21-software-factories-light-and-dark.md), Addy Osmani, Jul 2026
- **[o]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[v]** [Your ambition is your agent's bottleneck](../../notes/X/AddyOsmani/2026-12-02-your-ambition-is-your-agents-bottleneck.md), Addy Osmani, Dec 2026
- **[lt]** [Making AI worth letting go (English translation)](../../notes/X/Lauren/2026-11-18-lauren-tan-let-ai-work.md), Lauren Tan, compiled by Cab
- **[z]** [Building pi in a world of slop](../../notes/youtube/Building pi in a World of Slop — Mario Zechner.md), Mario Zechner
- **[r]** [Build the workshop before the software factory](../../notes/youtube/Build the Workshop Before the Software Factory — Armin Ronacher, Earendil.md), Armin Ronacher
- **[p]** [How to actually code with AI](../../notes/youtube/How to Actually Code with AI (ft. Matt Pocock)_v2.md), Matt Pocock
- **[y]** [The multi-agent architecture that actually ships](../../notes/youtube/The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory.md), Luke Alvoeiro, Factory
- **[j]** [How to ship millions of lines of agent-written code](../../notes/youtube/How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic.md), Jarred Sumner
- **[ly]** [Rethinking Claude Code best practices](../../notes/youtube/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic.md), Lydia Hallie
- **[wosm]** [Brownfield agentic engineering](https://addyosmani.com/blog/brownfield-agentic-engineering/), Addy Osmani, Sep 2026. [web]
- **[wdor]** [State of AI-assisted software development (DORA 2025)](https://dora.dev/dora-report-2025/), Google Cloud DORA. [web]
- **[ad]** [How I use Claude Code to build apps](../../notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md), Addy Osmani, Dec 2026
- **[mo]** [Harness, loop and graph: how to build AI agents that actually finish the job](../../notes/X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md), Mori, Dec 2026
- **[op]** [Getting the most out of Opus 5.6](../../notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md), Addy Osmani, Dec 2026

**Gaps worth a note:** a worked example of estimating ticket size in tokens; how to slice data migrations (the brownfield section above comes from web sources); plan templates in the notes themselves (the ones quoted above come from installed skill files).

[← Lesson 2: From idea to spec](../02-idea-to-spec.html) · [Course index](../index.html) · [Lesson 4: TDD with an agent →](../04-tdd.html)

Source links open the course notes when this page is opened from the repo.
