<!-- Generated from ../08-shipping-and-validation.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 8

# Shipping and validation: did we build the right thing?

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. How many review rounds before you rethink the approach? — Answer: Three. (Lesson 7)
2. Who decides how many approvals a change needs? — Answer: The change's risk, not its author. A bot's approval never counts as a person's. (Lesson 7)
3. What counts as evidence that a change works? — Answer: Something ran it and you saw the result: a test run, a screenshot, the app driving the real flow. (Lesson 6)

- **Done is not the PR** After you open a PR there's still red CI, review comments and merge conflicts. Hand those small tasks to an agent, and keep the design calls for yourself.
- **Ship so you can undo** Put anything users will see behind a flag. Roll it out to staff, then a small slice, then everyone, and keep a one-step revert ready. Most mistakes then take minutes to undo.
- **Measure in production** Real-user metrics decide what ships. If a change helps, ratchet the gain into CI so it can't slip back. If it doesn't, turn the flag off and try again.
- **Validate, then kill** The goal is "10x *validated* production". Write the metric and a kill date before you build, and kill anything that misses them.

**Verification**: did we build it right? Tests pass, the flow works. *[Lesson 6](../06-verification.html).*

**Validation**: did we build the right thing? Is it worth shipping, and do we kill it if it isn't? *This lesson.* [v]

This lesson ends with a checklist you can tick off ↓

1

**PR open** CI · review · conflicts

2

**Merge** green on main with the change

3

**Staged rollout** flag · staff → 1% → all

4

**Field data** real users vs. your threshold

✓

**Keep or kill** ratchet the win, or remove it

**Metric regresses or misses its threshold** → flag off or revert → fix and try again. If reverts keep climbing, you're moving faster than your checks can handle.

Verification (lesson 6) gets a change to step 1. This lesson covers everything after that, up to the point where real users tell you whether it was worth building.

## Why it works

### Building got cheap, deciding didn't

"10x production is easy these days, but I'd say 10x validated production is the goal now." Addy counts three skills in validation: checking the work is right, deciding whether it's worth shipping, and killing it when it isn't. If you have fifty reasonable-looking features, ask how many could ship this Friday. "That's your real velocity." [v]

### Reversible means fast

"Everything is reversible. Flags, reverts and staged releases undo most mistakes in minutes." Between June and September, Anthropic more than doubled its merged PRs, and the share that got reverted fell by more than 40%. [s] By October, across Claude Code and the Claude apps, reverts per 1,000 changes had fallen from 4.9 (June) to 1.6 while merged changes rose more than sevenfold. Median time from first push to production on claude.ai went from 21 hours to 8 (waiting for approval 5 → 2, landing 11 → 4). [hg]

### A loop on top of the loop

Every day Anthropic looks at reliability, incidents, bugs and reverts, and uses them to retune the classifiers that decide which changes can land without another person. When a change can't be judged safe, they treat it as a design problem: the Claude Code CLI loaded most components on its startup path, so any exception could crash startup before auto-update could fix it. Shrinking that path to the few pieces startup needs made most other code low-risk again. [hg]

### What you measure, the agent can move

"With Claude, measuring something makes it tractable." The claude.ai team set real-user targets, gave agents lab benchmarks they could improve against, and made CI enforce the gains. They hit 12 of 13 targets by day three. [f]

### Lab numbers can lie

The same team had a layout-shift test that passed: each shift scored about 0.008, under the 0.1 limit. But field data showed 31% of web loads moved something after the page was already usable. Only production tells you what users actually see. [f]

### The post-PR work adds up

CI fails, a review comes back with six comments, a merge from main creates a conflict. "They're all tiny little tasks, but each one takes you off your focus work." These are the easiest part of shipping to hand to an agent. [p]

### What you don't build is the product

Cheap to build is not cheap to maintain. "Code is cheap. Promises aren't." Each feature you ship costs your customers' attention and your team's upkeep. "The stuff you choose not to build is the product." [v]

## Working is not the same as right

Say an agent builds a CSV export of invoices. The tests pass and the file downloads. But the dates are in a format finance's spreadsheet can't read, and refunds are missing because the spec never mentioned them. Verification (lesson 6) said it works. Only validation asks whether it is what was needed. "Deciding whether to build it" stays a human job. [s]

1. **Check it against the spec.** Go through each acceptance criterion and ask the agent for evidence that it is met, not a "yes". Note anything it built that the spec didn't ask for.
2. **Check it with the person who asked.** Use real data and watch them use it, rather than asking "does this look right?". GSD calls this conversational user acceptance testing. [g]

## The work after you open a PR

Opening the PR isn't the finish line. What's left is a loop: fix red CI, answer review comments, resolve merge conflicts, then wait for the next round. The skill is splitting the small mechanical fixes, which an agent can do, from the real decisions, which you should make. [p]

1. **Review before you push.** Have a separate reviewer go over the diff first, so the obvious problems never reach CI or a colleague. Lesson 7 covers how. [p]
2. **Let an agent babysit the mechanical part.** Anthropic's `babysit-pr` skill watches a PR, retries flaky CI, resolves merge conflicts and turns on auto-merge. Red checks and PRs stuck in a conflict loop are good jobs for it. A PR in the middle of a design debate isn't: "that's your debate to settle." [k] [p]
3. **Cap the retries, then escalate.** Anthropic's watcher pushes at most 3 times for a given issue, then reports what it tried. It also hands redesign requests and security issues it couldn't fix back to the author. This is the same three-strikes rule as lesson 6. [p]
4. **Merge through a queue.** A merge queue runs every check on main with your change applied. Two PRs that are each green can still break main together, and the queue catches that. [r]
5. **Keep a human answerable.** "The person who called the agent is responsible for a change." Agents can fix and push, but a person approves. [p]

### Trust: an unattended watcher runs code on your machine

A watcher merges the base branch into yours and then runs your tests. That means anyone who can land changes on the base branch can run commands on your machine. Only run one where you trust everyone who can merge. [p]

- **Required checks belong in CI and branch rules.** The watcher's commits skip your git hooks, so a hook-only check won't run on them. [p]
- **Watch out for auto-merge.** If auto-merge is on, the watcher's fix may be the very commit that lets GitHub merge the PR. [p]
- **Protect the rule files.** Anyone who can merge can edit the watcher's house rules. Review changes to them as carefully as changes to CI. [p]

### Make CI failures cheap to triage

Cloudflare's CI-triage agent runs a cheap deterministic step before the model sees anything. That step cuts 40 tools down to about 10 and pulls the PR number and error lines out of the logs. Then the model makes a single call. In the speaker's own figures, an offline run took 9.2s instead of 17.2s and cost 72% less. A live run used 1 call and 1,800 tokens instead of 6 calls and 40,000. [h]

### Branch rules that actually block a merge

Every agent session ends in a PR, so CI is the one check that runs the same way on all of them. It only blocks a merge if the branch rules say so. [lh]

- **Require the CI job by name and pin it to GitHub Actions.** Anyone with write access can set a status. A skipped job counts as passed, so don't put the required job behind a condition. [lh]
- **Make the rules apply to admins.** Claude pushes as you. Also require an up-to-date branch, dismiss approvals when new commits arrive, and take yourself off the bypass list, on every branch that deploys. [lh]
- **Put the files that decide what passes in CODEOWNERS** (`.github/`, `.claude/`, `scripts/check.sh`, acceptance tests, build config), so a PR that weakens a test can't merge unseen. [lh]
- **Keep deploy keys out of PR CI.** CI runs as soon as Claude pushes and can read repo secrets, so move deploy keys to a GitHub environment only the default branch can use. [lh]
- **On your own,** you can't approve your own PR, so skip the code-owner review, as long as a merge doesn't deploy by itself. Test the rules: open a PR with a failing test and confirm you can't merge it. [lh]

### Disclosing agent work

**[web]** This section draws on outside web sources, the ones tagged [w…].

- **Label it.** Say in the PR which parts the agent wrote and how you checked them. Follow the project's AI-contribution policy if it has one.
- **The launcher isn't the approver.** GitHub's Copilot coding agent opens a draft PR, the person who asked for it can't approve it, and its CI runs need approval. [wms] The same rule works for Claude.
- **Ownership is unsettled.** In the US, code that is mostly AI-generated is likely not copyrightable, which matters for licences. Check your employer's or project's policy. [wor]

## Rollout and rollback

| Practice | What it buys you | Example from your notes |
|---|---|---|
| **Feature flag** | Turn a change off without a deploy | claude.ai shipped nearly 200 short-lived flags, each labelled a *kill switch* or a *ramp*. More than half were cleaned up by the end. [f] |
| **Staged rollout** | Problems hit a few people first | claude.ai: employees → 1% → everyone. Claude Code: flags with employees first, then the *latest* channel, then *stable*. [f] [r] |
| **One-step revert** | Undo in minutes | The PR template asks how the change was tested and how to undo it. Add "Testing", "Risk" and "How to revert" to yours. [s] |
| **Gradual traffic + auto-rollback** | The deploy watches itself | A `deploy-<service>` skill builds, smoke-tests, shifts traffic over gradually while comparing error rates, and rolls back by itself if things get worse. [k] |
| **Shadow traffic** | Test a rewrite on real requests at no risk | During the Python → Rust API rewrite, Python kept serving users and copied each request to Rust. If Rust errored, Python's answer was used. [l] |

### Size PRs for risk

The claude.ai speed project merged more than 3,000 changes with no customer-facing incident and no rollback. Each PR was sized to match its risk. Anything users would see went behind a flag. Every PR had an automated review plus at least one human approval, and unit tests went in before the optimisations. [f]

### When something does break

Claude Code runs a weekly on-call. Its incident reviews ask which layer of checks should have caught the problem, and the team watches dashboards of reverts and incidents. Flagged changes can be switched off without a deploy. The team says it doesn't have circuit breakers yet. [r]

## Measure in production

You can't validate what you can't see. Instrument a feature before it ships, so production can tell you whether it works and why it fails. The `observability-and-instrumentation` skill exists for exactly this: "Use when shipping any feature that runs in production and you need evidence it works." [x]

### The claude.ai speed loop

The team analysed usage data and found four user journeys that made up 95% of activity. That gave them 13 measurements to improve. For each slow spot they ran this loop: [f]

1. A thread opens with a screenshot or a recording of the slow spot.
2. The agent traces the flow and builds a benchmark for it.
3. It opens PRs sized for risk, with anything users see behind a flag.
4. It watches the deploy and reads the field data.
5. If the numbers improved, ratchet them. If not, turn the flag off and try again.
6. Move on to the next slow spot.

### CI ratchets: gains that can't slip back

Each target got two things: "a metric Claude could move in the lab; second, a guardrail in CI with a number that could only ratchet down." Any PR that raised an instruction count failed CI, and a daily job lowered each ceiling to the new level. Instruction counts dropped 48% and 31%, and wall-clock time dropped 78% and 44%. [f]

A benchmark only counts if improving it improves the real metric. The team made agents prove that before trusting it:

> "please prove that hill climbing against each of these can result in measurable wall clock perf wins. we'll unship the benches for any candidates that cannot prove that"

They threw out benchmarks that were flaky or didn't track the real numbers. [f]

### Final results (p75, real users)

| Journey | Before | After |
|---|---|---|
| Time until you can type | 3.1s | 0.55s |
| New Claude Code session | 0.8s | 0.3s |
| Cowork cloud session | 2.6s | 0.73s |

Production data also turned up things no benchmark would have found. For example, a leftover `location.reload()` was causing half a million hidden reloads a day. [f]

### Production feedback beyond metrics

- **On-call shadowing.** At Anthropic, Claude has shadowed API on-call for months. It filters out noise and diagnoses pages ahead of time, with suggested fixes. Letting it fix things on its own is still a goal. [l]
- **Real users first.** ArtCraft noticed micro-drama studios building their own interfaces on its APIs, and that is what led to its decision to clone Adobe. Artists who had been against AI ended up filing bug reports and feature requests. [t]
- **Issues as evals.** Matt Pocock judges his skills by real user feedback and GitHub issues, triaged by a scheduled agent, rather than by building expensive synthetic evals. [q]

## The chaos loop: harden before launch

Before launching Claude Docs, Anthropic built a staging environment that mirrored production and fed it more than a million synthetic docs a day for two weeks. Usually about 11 sub-agents ran at once, with 30 at peak. They broke the system on purpose, read the telemetry and fixed what failed. [c]

### 1Write the invariants down

There were two, and every other decision came back to them. Docs open almost instantly. An edit the server has acknowledged is never lost.

### 2Load beyond reality

Scenarios included 10M docs in a day, 22,000 clients reconnecting at once, and one popular doc with hundreds of viewers while a server is killed mid-load and the database stalls.

### 3Gate the irreversible

Claude deployed easy-to-undo changes to staging on its own. Hard-to-undo ones needed a human to approve: schema, key layout, storage and materialisation. Each change was reviewed in a separate session first.

### 4Pick a stack you can read

They chose Rust and kept dependencies minimal and vendored, so both people and agents could follow what the system was doing.

**Result:** launched Sep 16. By Sep 22 it held more than 4.6M docs and had served 2 billion requests with only 60 server errors. There were 629 production rollouts in September and zero rollbacks. It ran on about 50 memory-optimised pods, against an estimate of more than 500. Of 10 rehearsed scenarios, 7 later happened in production, and the team "usually just flipped a flag". It cost about $125,000, which the author thinks could have been about half. [c]

### The small-team version

The post estimates $3,000–$10,000 for a small-team version. That's an estimate; nobody actually ran it. The five steps: [c]

1. Give the agent your telemetry through an MCP server.
2. Write a load script that hits 10x your real traffic and breaks things on purpose: kill an instance, stall the database, deploy in the middle of a spike.
3. Use a stack you can measure.
4. Write your invariants down.
5. Make the agent stop at any hard-to-undo change and bring you options plus a recommendation.

Ask for the outcome, not the task: "make your app crash-free" rather than "fix this crash". [c]

## The ambition ladder

Addy's ladder shows what your job turns into at each level, and which question you should be asking. "You can skip rungs, but you can't skip the checks." "Most people... at 2x but they think they're at 10x." [v]

| Level | Lever | You move from… | Question to ask |
|---|---|---|---|
| **2x** | Tools | typing → reviewing | What can I delegate? |
| **5x** | Process | → coordinating | What am I waiting on? |
| **10x** | Verification | → checking | What would we build if building cost a tenth? |
| **100x** | Decisions | → judgment and taste | What would we try if trying were nearly free? |

You know you've reached 10x when most changes merge without anyone reading them line by line *and* your revert rate doesn't climb. Getting there takes evals, visual regression tests, performance budgets, contract tests, flags with staged rollouts, and written success criteria. [v]

### Divide by 30

Take an estimate and divide it by 30. Three months becomes three days, and three weeks becomes tomorrow. Then ask what it would take to actually hit that, and sort everything in the way into three piles: [v]

### Real constraints

Start on these today, in parallel with everything else.

### Inherited constraints

Habits and process nobody chose for this project. Question them.

### Verification constraints

Checks you're missing. Spend your effort here.

### The point

"Speed isn't the point. It gets you evidence sooner, so you can decide sooner what to keep and what to kill."

### Sort the backlog by risk and how easy it is to check

Batch the low-risk items that are easy to check. Ship the riskier ones small to a subset of users, then keep them or roll them back. Spend your own time on the items that are high-risk and hard to check. The aim is to let automated checks carry 45 routine items so your judgment goes to the other 5. [v]

### The experiment funnel

Build 10 prototypes, then dogfood them for a day and kill about 5. Test each survivor with five real users. Put 2–3 behind a fake door (a button for a feature that doesn't exist yet, so you can count who clicks it) or in front of a small group. A/B test the last one. "When build time < meeting time, don't have the meeting." Kohavi found that more than half of the changes Amazon tested didn't move the metric. "The prototype is your spec. The learning log becomes your PRD." [v]

## Killing features

Validation includes the decision to stop. Make that decision easy before you build, while nobody is attached to the feature yet. [v]

1. **Set the metric up front.** "If 15% of requesters are actively using this weekly after 30 days, we'll keep it."
2. **Set a kill date, and make killing the default.** If the feature hasn't earned its place by the date, it goes. You don't need a meeting to decide.
3. **Keep the blast radius small**, so removing it is cheap: a flag, a small group of users, few dependencies.
4. **Celebrate the kill.** Astro Teller's X does this on purpose, so teams aren't afraid to stop projects.

Before you build, ask who needs it, how you'll know it worked, and what would make you stop. Limit how much is in progress at once, so the product doesn't turn into a "junk drawer". "If it's cheap to build the hard question is not 'can we?' but 'should we?'" [m]

Addy tracks three signals, one for each part of validation: **revert rate** (checking the work), ** time from evidence to decision** (deciding), and ** the share of experiments that missed their threshold and were killed on time** (killing). "Revert rate is your slop meter." If it climbs, drop back a level. [v]

## Worked examples

### 1Sidebar jank the test missed [f]

The layout-shift score passed at about 0.008 per shift. But field data showed 31% of web loads still moved after the page was usable. The team wrote a test that caught it: red 20 out of 20 runs on main and green 20 out of 20 on the fix. field data > lab score

### 2The 10px shift found by staged rollout [f]

Four hours after the internal release, a staff member's screen recording showed a layout shift. It came from prerendering combined with Chrome's 56px footer for managed browsers: 56 × 0.18 ≈ 10px. It was caught at the employee stage, before reaching 1% of users.

### 33 GB down to 180 MB before launch [c]

In the chaos loop, one large doc used 3 GB of memory. Switching to copy-on-write brought it down to 180 MB. The fix came out of a rehearsed load scenario, not from a production incident.

### 4A rewrite validated on shadow traffic [l]

Rust results were compared with Python on the request payloads and output token counts. Privacy rules meant nobody read the prompts themselves. When another team shipped a GA feature nobody expected, the differences spiked, so new lint rules now require both code paths to be updated together.

### 5SSO, divided by 30 [v]

SSO was scoped at a quarter. A working integration against a test identity provider took a day. The real constraints were security review and enterprise IT admins. The inherited one was a two-round design doc. What was missing was automated tests against real identity-provider sandboxes. Verdict: "two weeks instead of three days, but it definitely isn't a quarter".

### 6Telling an agent to aim higher [f]

Humans still pushed the direction. For ambition: "please be braver" and "the targets are not the stopping point". For direction, they cut a gain that wasn't worth its upkeep: "going to gavel that 2ms per send is not worth the complexity of maintaining this build plugin". Each thread had a named human owner.

## Pitfalls

- **Treating "merged" as "done".** A merge only tells you the code is correct, not that it helped anyone. Until field data says otherwise, the feature is just a guess. [v]
- **Flags that never die.** Each flag is another code path you have to maintain. Give every flag a type (kill switch or ramp) and remove it once it's served its purpose. [f]
- **Trusting the lab number.** A benchmark the agent can improve without moving the real metric is worse than having none. Make the agent prove it correlates with the real metric, and drop the ones that don't. [f]
- **Checks that only live in git hooks.** Unattended agent commits skip hooks, so required checks belong in CI and branch protection. [p]
- **Letting an agent settle a design debate.** Agents can handle red checks and conflicts. Arguments about scope or the API are yours to decide. [p]
- **Shipping without a kill date.** If nobody decides, the feature stays by default and its upkeep piles up. Make killing the default instead. [v]
- **Thinking you're at 10x when you're at 2x.** If reverts climb as output grows, your checks can't keep up. Go back a level. [v]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**Decide the metric first, or learn from the field?** Addy writes the success metric and kill date before building. The claude.ai team set targets up front too, but found some of their biggest wins (31% of loads shifting, the hidden reloads) only once they read field data after deploying. [v] [f]

Default (Addy): write the metric and kill date first, then read field data after each deploy to find what you didn't predict.

**A human approves every PR, or a classifier decides?** The claude.ai project required at least one human approval on every PR. Katelyn Lesse describes a classifier that decides whether a PR needs a human at all or can merge by itself. Anthropic's apps now run that at scale: classifiers set zero, one or two reviewers by risk, and daily outcome data retunes them; by early November 96% of changes landed with one human or fewer and about a third with none. [f] [l] [hg] Both are right, for different teams. Review by risk tier needs the machinery behind it: an incident-based eval set, tuned classifiers and monitoring that catches a rise in reverts. That fits a large company. A solo developer has none of it, and is the one human. [hg] [lh]

Default: on a large team with that machinery (Anthropic, Hegazy), review by risk tier. On your own (Anthropic, claude.ai post), read every diff yourself; for risky paths add a fresh-context `/code-review` and reread it the next day. Merge without your own read only where tests, CI and an easy revert cover the change.

**LLM in the loop vs. a deterministic step first.** Anthropic's watchers give the whole CI job to the model. Cloudflare filters the tools and logs with plain code first and then makes one model call, for lower cost and latency (speaker's own figures). [p] [h]

Default (Anthropic): start with the agent doing the whole job, and add deterministic pre-steps once a step gets run often enough to matter.

**Follow your users vs. run a funnel.** Brandon Thomas let what users were already building with ArtCraft decide what came next. Addy sets kill thresholds up front and runs a staged funnel. [t] [v]

Default (Addy): use the funnel, and treat what real users do as one of the strongest signals in it.

## In Claude Code

- **`/ship`** commits (it checks `git status` first), pushes, opens the PR, reviews it, then watches it for up to 7 days. It fixes CI failures, conflicts and review comments. It is told never to merge, and won't commit files that look like secrets or rule files. [p]

```
/ship high            # run at high effort
/ship 41              # work on pull request #41
/ship +my-lint-bot    # also read comments from my-lint-bot
/ship stop            # end the watch
/steward 41           # look after a PR you already opened
/ship terms           # read the watch's terms before first use
```

**On Windows,** `/ship` opens the PR and reviews it, but the watch doesn't start. The watch needs its own checkout (use a separate worktree), `gh auth login`, and an awake machine. It counts against your plan usage. [p]

- **House rules for the watcher** go in `.claude/skills/steward/SKILL.md`. The local watch reads it from your working directory. PR Steward, the team service, reads it from the default branch. Example from the notes [p]:

```
---
name: steward
description: House rules for looking after PRs in this repository
user-invocable: false
disable-model-invocation: true
---

- Regenerate the lockfile with npm install; don't edit it by hand.
- `e2e-nightly` is flaky. Re-run it once before looking for a cause.
- Run npm test and npm run lint before pushing a fix.
- Leave comments about API design to the author.
```

- **Team rollout**, in this order: set a budget, protect the default branch (and keep the Claude app off its bypass list), turn on Code Review, run PR Steward in Manual mode, and add an approvals policy in observe mode. PR Steward never approves or merges. [p] [lh] Teams can write their own approval policy on top of the org-wide one. [hg]
- **Skill patterns from Anthropic:** `babysit-pr`, `deploy-<service>` (gradual rollout with auto-rollback), `oncall-runner`, `log-correlator`. [k]
- **Telemetry through MCP.** The claude.ai team found its four key journeys through the Datadog MCP. The chaos loop starts by giving the agent your telemetry. [f] [c]
- **Skills you have installed:** `agent-skills:shipping-and-launch` (pre-launch checklist, monitoring, staged rollout, rollback), `agent-skills:observability-and-instrumentation`, `agent-skills:ci-cd-and-automation`, `agent-skills:deprecation-and-migration` (for removing a feature you killed). [x] [w]

### Prompts to copy

Before we build this, write down the success metric, the threshold that would make us keep it, and a kill date. Put the change behind a flag and tell me if the flag is a kill switch or a ramp.

For each lab benchmark you proposed, prove that improving it produces a measurable wall-clock performance win for real users. We'll drop the benchmark for any candidate that can't show that.

This is estimated at three months. Divide by 30: what would it take to ship it in three days? Sort what's in the way into real constraints, inherited constraints and missing verification.

Deploy easy-to-undo changes yourself. For anything hard to undo (schema, storage, data layout), stop and give me options with a recommendation.

## Quick exercise · Cadence, about 15 min

Cadence is your own learning app, with courses and progress tracking. Every exercise in this course builds on it.

1. Start Cadence with `npm run db:migrate; npm run db:seed; npm run dev` and open `http://localhost:5173`.
2. Choose a small feature for the progress tracking, such as a "lessons completed this week" badge on the course page. Before any code, write in the PR description: the metric, the keep threshold, a kill date, and "How to revert".
3. Ask the agent to build it behind a flag (a single config value or environment variable is enough) and add one log line or metric event whenever the badge is shown.
4. Turn the flag on, check that the badge appears and that the event fires. Turn it off and check that the badge is gone. That's your kill switch, tested.
5. **Stretch:** pick an item from Cadence's backlog, divide its estimate by 30, and sort what's in the way into the three piles.

**Agent-off check, 5 min:** Without the agent, run the revert yourself. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

### Capstone, stage 7 of 7 · weekly study streak

Open the streak PR ready to ship. The exercise above is the warm-up; this stage adds to one feature that runs from lesson 2 to lesson 8. When this stage passes, build a second, smaller feature (for example a one-day streak freeze) using only the [combined checklists](../checklists.html).

**Rubric, all yes to pass.** Grade it yourself, or give the artifact and this rubric to a fresh Claude session and ask for yes or no with one line of evidence each.

1. The streak sits behind a flag.
2. The PR names the metric and the kill date.
3. The revert plan is one step, and you have tried it.
4. The PR says what the agent wrote.

## Checklist

### Before you start

- [ ] **Write the metric and a kill date.** Decide what number makes the feature worth keeping, and when you'll check it. If it misses, killing it is the default. [v]
- [ ] **Plan the undo.** Decide whether the change is a flag (kill switch or ramp) or a one-step revert. The PR says Testing, Risk and How to revert. [f, s]
- [ ] **Divide the estimate by 30.** Sort the blockers into real constraints (start now), inherited ones (question them) and missing verification (invest). [v]
- [ ] **Name the invariants and irreversible steps.** For risky launches, write down what must never break. Anything hard to undo needs a human approval. [c]

### Before you call it done

- [ ] **Green on main, not just on the branch.** CI ran with your change applied to the latest main, e.g. via a merge queue. [r]
- [ ] **Review loop closed.** CI fixes, comments and conflicts handled. Design debates settled by a person, not the agent. [p]
- [ ] **Required checks live in CI.** Branch rules enforce them, because unattended agent commits skip git hooks. [p]
- [ ] **Behind a flag, rolled out in stages.** Internal users first, then a small slice, then everyone. [f, r]
- [ ] **You can see it in production.** Logs or metrics show whether the feature is used and whether it works. [x, f]
- [ ] **Field data read after deploy.** If it improved, ratchet the gain in CI. If not, turn the flag off and iterate. [f]
- [ ] **Flags cleaned up.** Once a ramp is at 100% or a kill switch is no longer needed, remove the flag. [f]
- [ ] **Kill date honoured.** On the date, a feature that missed its threshold gets removed. [v]
- [ ] **Agent work disclosed.** The PR says what the agent wrote, and someone other than the person who launched the agent approves it. [wms]

Before you start

Before you call it shipped

## Sources

- **[p]** [The work after you open a PR](../../notes/claude/blog/2026-11-24-the-work-after-you-open-a-pr.md), Addy Osmani on the Anthropic blog, Nov 2026. Nearly the same article in your Addy notes: ../../notes/X/AddyOsmani/2026-11-25-a-practical-guide-to-shipping-with-claude-code.md
- **[f]** [How we made claude.ai 3x faster in two weeks](../../notes/claude/blog/2026-09-23-how-we-made-claude-ai-faster.md), Anthropic, Sep 2026
- **[c]** [The chaos loop behind the Claude Docs launch](../../notes/claude/blog/2026-11-17-chaos-loop-claude-docs-launch.md), Anthropic (Vivek Nair), Nov 2026
- **[v]** [Your ambition is your agent's bottleneck](../../notes/X/AddyOsmani/2026-12-02-your-ambition-is-your-agents-bottleneck.md), Addy Osmani, Dec 2026
- **[r]** [How the Claude Code team does code review](../../notes/X/AddyOsmani/2026-10-26-how-the-claude-code-team-does-code-review.md), Addy Osmani, Oct 2026
- **[s]** [Solving code review at Anthropic](../../notes/claude/blog/2026-10-15-solving-code-review-at-anthropic.md), Anthropic, Oct 2026
- **[m]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[k]** [Lessons from building Claude Code: how we use skills](../../notes/claude/blog/2026-06-03-lessons-from-building-claude-code-how-we-use-skills.md), Anthropic, Jun 2026
- **[l]** [How Anthropic builds software in 2026](../../notes/youtube/How Anthropic builds software in 2026 with Katelyn Lesse.md), Katelyn Lesse
- **[h]** [Why Cloudflare became a neolab](../../notes/youtube/Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare.md), Michelle Chen, Cloudflare
- **[t]** [How I cloned Adobe with AI](../../notes/youtube/How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md), Brandon Thomas, ArtCraft
- **[q]** [How to actually code with AI](../../notes/youtube/How to Actually Code with AI (ft. Matt Pocock)_v2.md), Matt Pocock
- **[x]** [agent-skills (shipping-and-launch, observability-and-instrumentation)](../github_repositories/coding-like-engineer/agent-skills.md), GitHub repository note
- **[w]** [When to use skills](../../notes/notes_for_crash_course/12-when-to-use-skills.md), Crash-course notes
- **[g]** [gsd-core (gsd-verify-work)](../github_repositories/save-tokens/gsd-core.md), GitHub repository note
- **[lh]** [Rethinking Claude Code best practices (article)](../../notes/claude/blog/2026-12-16-rethinking-claude-code-best-practices.md), Lydia Hallie, Anthropic, Dec 2026
- **[hg]** [Our PRs doubled every 45 days. Here's how code review kept up.](../../notes/claude/blog/2026-12-08-our-prs-doubled-every-45-days.md), Mohamed Hegazy, Anthropic, Dec 2026
- **[wms]** [GitHub Copilot coding agent (training module)](https://learn.microsoft.com/en-us/training/modules/github-copilot-code-agent), Microsoft Learn. [web]
- **[wor]** [Who owns the code Claude wrote?](https://oreilly.com/radar/who-owns-the-code-claude-wrote), O'Reilly Radar. [web]

**Gaps worth a note:** how to design a good A/B test; alerting and SLOs in practice; database migrations without downtime (only covered by a skill name); flag tooling (your notes describe flags but name no tools).

[← Lesson 7: Code review](../07-code-review.html) · [Course index](../index.html) · [Lesson 9: Evals →](../09-evals.html)

Source links open the course notes when this page is opened from the repo.
