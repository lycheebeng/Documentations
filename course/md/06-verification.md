<!-- Generated from ../06-verification.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 6

# Verification: evidence before claims

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. What are the four parts of a run contract? — Answer: Goal, stop condition, evidence, budget. (Lesson 5)
2. Why are you "the serial resource"? — Answer: Every agent's output queues for your judgement, so scale agents to your review rate. (Lesson 5)
3. What does "prove the bug" mean? — Answer: Get a test that fails because of the bug, fix it, and see the same test pass unchanged. (Lesson 4)

- **Seen, not assumed** A change isn't done until something has run it and you've seen the evidence: screenshots, a test run, the app driving the real flow. "Looks right" is not evidence.
- **Cheap and automatic** A `verify` skill that boots and exercises your app, plus tests, build and lint before anything leaves your machine.
- **Honest checks** A change must never be able to edit the check that judges it, and every bug that slips through becomes a new check.
- **Fail into a loop** When verification fails: reproduce → hypothesise → test the hypothesis → fix → keep the reproduction as a test.

**Verification**: did we build it right? Tests pass, the flow works. *This lesson.*

**Validation**: did we build the right thing? Is it worth shipping, or should it be killed? Addy's goal is "10x *validated* production". *[Lesson 8](../08-shipping-and-validation.html).* [v]

This lesson ends with a checklist you can tick off ↓

1

**Change** agent edits code

2

**Cheap checks** tests · build · types · lint

3

**Real run** app started, flow exercised

4

**Evidence** steps + screenshots

✓

**Done** you review evidence, not diffs

**Any gate fails** → debugging loop → back to Change. Three failed fixes: stop and look yourself.

Your job moves from reading every line to defining what "done" looks like and checking the evidence. That is what lets you delegate.

## Why it works

### Verification is what lets you delegate

Without it you must check every line yourself, so you can only run one or two agents. With it you can run dozens. Anthropic reports a separate grader checking against a rubric raised task success by up to 10 points. [a]

### Generation got cheap; checking didn't

"We moved the speed of generation faster than we moved the speed of control." At 2x speed you can still read everything; at 10x your verification is the ceiling. "You can skip rungs, but you can't skip the checks." [o] [v]

### Autonomy follows verification

A payment-engine refactor with strong tests, reviewer agents and a clean rollback can run with *more* autonomy than a docs task with no source of truth to check against. [u]

### Run the change; tests alone aren't enough

The agent and its tests can share one misunderstanding. Factory found tests written after the code "confirm decisions rather than catch bugs". End-to-end failures come with a screenshot, not "Error: Timeout after 30s". [a] [f] [l]

### Flaky or slow checks train bad habits

A flaky test teaches the agent to re-run instead of fix. A slow one gets run less. A verify step nobody trusts gets ignored: make it fast and reliable first. [a] [b]

### Checks are your quality bar

At agent volume nobody reads everything, so quality comes from the gates: types, tests, lint, mutation testing, complexity limits, security scans. They should push back throughout the loop, not once at the end. [q]

### Thinking time buys verification

At low effort Claude edited code before reproducing the bug. At high effort it reproduced the crash first and checked its test failed on half-finished fixes. Plan and build at low effort, verify at high. [e] [p]

### A tool beats a ritual

"Double-check your work" is legacy prompting: current models decide when to verify on their own, and the ritual just costs tokens. Give the agent a *real* check to run instead. [n]

### Proof comes in strengths

From strongest to weakest: a deterministic result (tests exit 0, the build compiles), an observed one (the trace shows the test really ran), an independent reviewer in a separate context, and the agent's own word ("looks good"). A loop is only as strong as the weakest proof it accepts; if it takes the agent's word, it's a self-report loop however many steps it has. [y]

## The toolbox: kinds of checks

| Kind | Use when | Example from your notes |
|---|---|---|
| **End-to-end run** | Always, if you pick only one | "user adds item → checks out → sees confirmation", driven in a real browser [a] |
| **Integration test, real services** | Code that talks to a database or another service | a real Postgres in a container catches invalid queries and missing constraints a mocked database lets through [at] |
| **Property test** | Logic with edge cases | round-trip `decode(encode(x)) = x`; "balance never negative"; a migration run twice = once [a] [at] |
| **Differential test** | Rewrites and migrations | Python → Rust API rewrite checked against live shadow traffic [k] |
| **Existing independent suite** | Anything with a spec or prior suite | Bun's AOT compiler run against Bun, WebKit and Test262 suites [j] |
| **Repeated runs** | Flaky or racy behaviour | full suite run 40 times in a row, 0 failures [c] |
| **Formal verification** | Critical flows and algorithms | TLA+ for cross-device notifications; Lean for a virtualised list that must never flicker [l]; TLA+ catching a finish → restart race that lost a score [x] |

### What an agent needs from a check

A check only helps if the agent can run it alone and act on the result. Addy's five tests for one: [at]

- **One step.** No manual login, no service to start by hand.
- **A clear pass or fail.** The agent shouldn't have to interpret the output.
- **A useful failure message.** "Expected total $40, got $45", not "Test failed".
- **Deterministic.** If re-running can turn it green, the agent will learn to re-run.
- **Fast enough to run many times.** A test that takes an hour only runs at the end.

Type checkers, linters and builds already meet all five, so turn those on first. Then add tests for what they can't see: whether the app is correct. [at]

### Integration tests: use the real thing

Integration tests find the bugs that belong to no single part: a column renamed in the code but not in the migration, a date stored in one timezone and read in another, an API returning `null` where the consumer expects an empty list. Run them against real services where you can (a Postgres container, not a mocked database). Mock only what you don't control, like a payment provider, and use its test mode if it has one. [at]

### End-to-end: give the agent hands and eyes

The agent boots the app, drives it like a user, and reports what it saw: the Chrome extension or Chrome DevTools Protocol for web, an iOS/Android MCP for mobile, computer use for desktop, curl against a local server for backends. [a]

- **A feature map as rubric.** A user-facing list of features, with paths, selectors, shortcuts and expected results, tells the agent what to exercise and what "correct" looks like. [a] [l]
- **Named verification skills at Anthropic:** `signup-flow-driver` (signup → email verify → onboarding in a headless browser, asserting state at each step), `checkout-verifier` (Stripe test cards, checks the invoice lands in the right state), `tmux-cli-driver` (CLIs that need a real terminal). Verification skills had "the most measurable impact" on output quality, worth an engineer spending a week on. [s]
- **It takes time, and that's fine.** In Factory's Missions, most wall-clock time goes to a validator clicking through the app, not to writing code. Building a Slack clone, validation *never* passed on the first try. [f]
- **An end-to-end test is a contract:** "don't change the test, just make this pass". The agent can rewrite the cart and swap the state library and the test still asks one thing: can a user buy a product? That makes it a good way to hand off a big change. It can still be gamed (hard-code the response, special-case the test user), so check at two points: the total on the confirmation page *and* the order in the order history. [at]
- **Pick journeys by what you'd want to be woken up for** at night: signing up, logging in, paying, yes; changing an avatar, no. Then add how they fail: a declined payment, an item out of stock. [at]
- **Flaky end-to-end tests are usually underinvestment.** Give every test its own seeded user and data, find buttons by their label as a user would, run the app, database and mocks locally, and wait for the confirmation message instead of sleeping two seconds. [at]

### Build the app so the agent can drive it

Addy calls this his one tip to keep. His snowboarding game has seeded randomness, a clock that can be stepped frame by frame and an autopilot, so Claude can put any rider anywhere on the mountain, skip straight to the hard section, and play headless: 36 runs, about an hour of play, in 10 seconds. [x] A normal app needs the same thing in plainer form. Ask Claude to build it once, before the next feature, so every later session can use it: [fv]

- **Seed script** with realistic data covering empty, full, error and permission states.
- **One-step reset** that wipes and re-seeds, e.g. `npm run db:reset`.
- **A test user per role** (admin, normal, suspended), with logins in the seed or `.env.example`, never in real config.
- **State shortcuts:** a dev-only page such as `/dev/states` that opens hard-to-reach screens (payment failed, session expired), switched off in production.
- **The run command in `CLAUDE.md`**, e.g. "`npm run db:reset && npm run dev`, log in as `admin@test.local`". This is how a new session finds out the rest exists.

Once the agent can measure something, give it a goal. With `/goal` a second model checks after each turn and sends Claude back if the goal isn't met. That model sees only the conversation, so have Claude print the evidence, and say what must not change: the easiest way to meet "no rider wins by holding one key" is a race nobody can win. [x]

```
/goal no rider can win the race by only holding the up arrow, and the
autopilot still wins with all four. No edits to board handling or the test.
Print the standings each round. Or stop after 25 turns.
```

### Property tests: let a library find the edge cases

You state something that must always hold, and a library (fast-check for JS/TS, Hypothesis for Python, proptest for Rust) throws thousands of generated inputs at it, unbiased by the agent's assumptions. Four properties almost every project has: **round-trip**, **invariants** (balance ≥ 0), **idempotency** (twice = once), **equivalence** (fast version = simple correct version). [a]

```
// Example code written for this lesson (fast-check + Vitest)
import fc from "fast-check";
import { test } from "vitest";
import { slugify } from "./slugify";

test("slugify is idempotent", () => {
  fc.assert(fc.property(fc.string(), (s) => slugify(slugify(s)) === slugify(s)));
});
```

**One property is rarely enough.** A cart total that always returns zero also never goes negative. Pair "total ≥ 0" with "with no coupon, total = Σ price × quantity". The agent can propose properties, but you decide which are true for your app; look first at pricing, permissions, parsing and dates. When one fails, the library shrinks it to the smallest case ("no items, 1 cent coupon") that you can hand straight to the agent. [at]

### Differential tests: the old system is the oracle

Run old and new on the same inputs and diff the results. Use random inputs or a sample of real traffic, normalise noise like whitespace, and keep a list of differences you approved. [a]

- **Anthropic's API rewrite.** A small team rewrote the core Python API in Rust in about 5–6 months. A thin Python front door served live traffic and *shadowed* it to Rust, comparing request payloads and output token counts. Because that check was automatic, engineers didn't deeply read about 80% of the agent's PRs; they dug into the ~20% where outputs differed. [k]
- **Bun's compiler.** The same programs under JIT, AOT and untyped AOT must behave identically, plus a fuzzer that generates TypeScript programs. [j]

### Independent suites beat self-written tests

Tests the agent didn't write can't share its blind spots. Jarred Sumner shipped a multi-million-line agent-written compiler mainly by running suites that already existed. He also checked that the tests *actually catch* real bugs, and posted hourly scorecards so regressions surface when many changes land at once. [j]

The flip side: a weak verifier gets *worse* with more attempts. With false-positive unit tests, the more tries an agent gets, the likelier it passes with wrong code. [z]

### TLA+: check every order of events

Some bugs need events in an order nobody tried. In TLA+ you describe a small model of one risky piece (states, the actions that change them, and invariants that must always hold) and a model checker tries every ordering, within size limits you set. When it breaks a rule it returns the counterexample: the exact steps. Claude can write the model for you. [x] [ft]

Claude modelled Addy's game in 18 lines with one rule, "a finished run always counts". The checker broke it in four steps: pausing during the three-second celebration and hitting Restart deleted the score. Claude reproduced it in the browser, winning with 496,682 points and ending with a personal best of zero. None of the 36 autopilot runs had found it, because an autopilot never gets impatient. [x]

- **You decide the invariants.** The agent can find states and actions in the code and draft the rules, but code shows what the app does, not what it should do: a restart that forfeits the score might be a feature. Push for rules about data and money (never lost, never doubled, never negative), not "doesn't crash". [ft]
- **Reproduce before you fix.** The checker tests the model, and the model can be wrong. Every counterexample has to happen in the real app or a test first. [x] [ft]
- **Pick the tool by the bug.** Property tests first; TLA+ when bugs come from timing, retries, crashes or two things at once (sync, payments, booking, job queues); Lean to prove a property for all inputs. [x] [ft]

```
Read the save/restart logic. List the states and actions you'd model and
propose invariants in plain English. Don't write TLA+ until I confirm them.

Then write the TLA+ spec, run TLC, and show each counterexample as numbered
steps. Reproduce each one in the real app before proposing a fix.
```

### Bug hunts: finders and checkers

When agents sweep an app for bugs, most reports are plausible and some are wrong. Have each finding handed to a new agent whose job is to disprove it, and keep only the ones that reproduce. [x] The two get different prompts. The finder reports in a form someone else can check; each checker gets *one* claim, not the finder's chat, and must reproduce it with its own evidence or the finding is dropped. [fd]

```
Finder: For each bug, report Where (zone and spot), Steps (exact actions,
in order), Expected, Actual, and Evidence (log line, score or screenshot).

Checker: Someone claims this is a bug. Try to prove them wrong.
<claim>
1. Follow the steps exactly.
2. Try to explain it away: intended behaviour? missing step? happens once?
3. Verdict: CONFIRMED (with your own evidence), NOT A BUG (say why)
   or CAN'T REPRODUCE.
```

A checker only removes false findings; it can't find missed ones. For those, run several finders from different angles. [fd]

### Checks your notes don't cover

**[web]** This section draws on outside web sources, the ones tagged [w…].

- **Secret scan as a gate.** Run a secret scanner on every diff before it leaves your machine, in a hook that fails closed (lesson 1, Security). [wsec]
- **Screenshot against the mockup.** For UI work, give the agent the design, have it compare its own screenshot side by side, and list every difference. [wbp]
- **Accessibility.** Add an automated accessibility check (axe-core or similar) to the verify skill, and tab through the new UI yourself once.

### Decide how much checking a task gets

Newer models check more by default and wait for the checks: write a fix, test it, see it fail, write a second fix. You want that for a migration, not for a line of copy. Decide before a big task: if people will see the result, ask for a second round (lesson 7); if it's a minor fix, say when to stop. Lesson 1 has a `CLAUDE.md` block for this. Some things no test can judge, such as whether an animation looks right: a person has to look, though Claude can take the first pass. [op]

## Worked examples

### 1A flaky test, proven fixed [c]

> "npm test fails maybe one run in four. Find the flaky test, fix the root cause in the code (not the test), and prove it by running the suite at least 30 times in a row."

Claude found a race in `TtlCache.get`: the value was stored only after the loader finished, so a second `get` during a load called the loader again. It cached the in-flight promise, dropped the entry when a load failed, and ran the suite 40 times: runs=40 fails=0

### 2Docs checked by running them [c]

> "docs/API.md is out of date with src/server.js. Rewrite it so every endpoint, parameter, default and response shape matches the code. Start the server and run each curl example to check it."

The check is that every example actually returns what the docs say.

### 3Effort changes how hard it checks [e]

Asked for an HTML sanitiser, a **low-effort** run (~2 min) wrote a filter in one pass and tested it on one hand-written page.

A **high-effort** run (~33 min) reviewed its own draft adversarially, read the parser's source for bugs, checked clean documents came back unchanged, ran a standard XSS suite and wrote a random-document fuzzer.

### 4An auth migration that logs everyone out [h]

In a multi-hour session you can't review every line. Pass/fail checkpoints (tests, builds, screenshots) catch the regression mid-flight instead of at the end.

### 5Have Claude build the end-to-end suite [at]

1. Find the critical user journeys in the codebase.
2. You check the list. This step matters most: code shows what the app can do, not what the business cares about.
3. Set up the framework (Playwright is a good default).
4. Make one journey pass with seeded data and a one-line command. Pick a complex one, like checkout, so login, seeding and third-party services get solved at once, and read that test closely: it's the pattern for the rest.
5. Add the other journeys one at a time. When a new test fails, ask whether the test or the app is wrong before anything changes. Break each feature on purpose to see its test fail.
6. Run in a real browser, finding things by label.
7. Put the command in `CLAUDE.md`, then add a hook that stops edits to tests and one that runs them when Claude finishes.

The edit-blocking hook only covers Claude's edit tools; `sed` still changes a test file. So also run the suite in CI and require review on PRs that touch the e2e folder.

### 6Measure first, then fix [op]

Both models got Python-Markdown and one prompt: "Converting long documents with this library is slow. Find out why. Measure it first, then fix the biggest cause. Keep a change only if it's clearly faster and every test still passes, and show me the times before and after."

The real cause: after each link, the library re-read the whole paragraph. Opus 5.6 found it in 5 of 5 runs (a 1,000-link paragraph went from about 4 s to 0.03 s); Opus 5.5 found it in 2, and in the others sped up a smaller footnote path. The prompt names what's slow, how to measure and what must stay the same, so the agent can prove each change.

## Keeping your verifiers honest

Second read: skip this on your first pass and come back after the capstone.

How the Claude Code team stops checks from rotting or being gamed. [a]

### Changes can't modify their own checks

Code Review reads `REVIEW.md` from the base branch, never from the PR. A review of an out-of-date commit means nothing, so reviews run per commit.

### Code owners write the checks

…and tune them until they flag what the owner would flag. A check that pulls in a human says *why*.

### Diff-triggered checklists

A 39-item reliability checklist, each item with a trigger readable from a diff. Example: when session storage changes, "does `--resume` still load old transcripts that lack the new field?" Only the 3–10 matching items run.

### New gates start in observe mode

A commit gate for sessions that ran no `/verify` or `/code-review` goes off → observe (log what *would* be blocked) → enforce. Every commit is stamped with how it was verified, including "none".

### Review the reviewers

Track reverts, changes rejected before merge, and a size-matched set of changes that stayed clean. Stop tuning when the next gain would be overfitting the eval.

### Misses become rules, with proof

A candidate rule must appear in ≥2 PRs and be visible from a diff; three agents try to disprove it, then a human approves. Or replay three bug finders on an incident PR: if two find it, the bug is detectable.

### Flaky tests

No skipping, sleeps or retry-until-green. If the root cause can't be found, delete the test and write down why. Agents can't tell a flake from a real bug, so treat every flake as a bug. [at]

## Pitfalls

- **Green-check surrender.** "Is there evidence for my conclusion?" quietly becomes "did the check turn green?" A test written with the same mistake as the feature passes, and a green check proves only one property. [t]
- **Being the agent's test suite.** Taking "looks done" as confirmation means you do all the validation. Give the agent a mechanism with a definite pass/fail and ask for the result as proof. [m]
- **Code ratification.** Approving a large diff because tests are green and names look reasonable is not review. [m]
- **Autonomy as status.** Running agents "hotter" than your checks support. [u]

### When verification fails: the debugging loop

Before you ask, write two or three sentences on what you think the problem is, then use the agent's answer to test your theory. [d] Keep that guess out of the prompt: "change line 40, it's probably a missing BOM" narrows the agent's search to your idea. Give it the symptoms and compare its answer with your note. [r]

1. **Reproduce first.** Build a feedback loop that shows the bug and goes red on demand: a failing test, a script, a curl command. Shrink it until the smallest case still fails.
2. **Read the actual errors and logs**, the full output, not the agent's summary of them.
3. **Find the root cause before any fix**, with several competing explanations. One context window favours its first idea, so for hard bugs have separate agents form theories from different evidence (logs, code, data) and other agents try to knock them down. [w] Instrument (logs, prints) to test them; don't guess-and-edit.
4. **Fix once, at the cause**, in the code and not the test. Rerun the reproduction, keep it as a regression test and remove the temporary logging. For a flaky bug, prove it by running the suite at least 30 times in a row. [c]

The steps match Matt Pocock's `diagnosing-bugs` and Superpowers' `systematic-debugging` skills.

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**E2E first vs. unit tests first.** Anthropic: if you pick one kind, pick end-to-end. TDD skills (lesson 4) grow fast unit and integration tests one at a time.

Default (Anthropic): use TDD to build the change and an end-to-end run to prove it. They aren't rivals.

**Rules in markdown vs. enforced checks.** Anthropic turns misses into lines in `CLAUDE.md`/`REVIEW.md`. Lauren Tan calls prose rules unenforceable because they go stale, and prefers lint rules and executable checks. [l]

Default (Anthropic): write the rule where it's cheapest now; move a rule that keeps getting broken into a hook or lint rule.

**One reviewer vs. many.** Anthropic tunes one reviewer over several rounds. The dynamic-workflows post and Factory use separate verifiers, Factory even from a different model provider to avoid shared blind spots. [w] [f]

Default: one tuned reviewer; add independent verifiers for rules it keeps missing. Lesson 7 goes deeper.

**Read the code vs. trust the checks.** Anthropic's Rust rewrite left ~80% of PRs unread because shadow traffic verified them. Addy: once the stakes go up, *something* has to read the code; if it isn't you on every diff, it has to be the constraints. [k] [q]

Default (Addy): skip reading only where an automatic check covers the behaviour; read the rest.

## In Claude Code

- **The single most useful line in `CLAUDE.md`** is the exact command that verifies a change. [m]
- **`verify` skill.** The built-in `/verify` works without setup and writes this skill for you if the repo has none. [lh] Put it in `.claude/skills/verify/SKILL.md`, as close to the code as you can. Template from the notes [g], then have Claude run it several times and fix anything flaky:

```
---
name: verify
description: Run the web app and exercise a change end to end. Use before committing.
---
1. Start the stack with npm run dev:stack.
2. Wait for /healthz on port 3000 to return 200.
3. Sign in with the seeded test account.
4. Exercise the changed flow in the browser and take a screenshot.
5. Report the steps you ran and what you saw. Don't report success without them.
```

- **Browser verification:** the Claude in Chrome extension; for mobile, an iOS/Android MCP.
- **Enforce cheap checks:** a hook that runs tests when Claude finishes, or `/goal` with a passing test suite. [a] A prompt or a `CLAUDE.md` line can be lost after compaction; a hook can't. Script below. [lh]
- **Evidence in the PR.** Matt Pocock's `PR` skill attaches screenshots and scores "merge danger" by blast radius and one-way vs. two-way doors. [p]
- **Heavy proof in the cloud.** `claude --cloud` sessions don't tie up your machine, so ask for more: run the suite 200 times, bisect across 50 commits. [c]
- **Fresh-context review.** A separate Claude session (not the author) plus verification agents review every PR; human review is tiered by risk: 0 people for docs, 1 for normal changes, 2 for risky ones. [h]
- **Skills you have installed:** `superpowers:verification-before-completion`, `agent-skills:browser-testing-with-devtools`, `mattpocock-skills:diagnosing-bugs`, `superpowers:systematic-debugging`.

### A Stop hook that won't let Claude finish red

Register a `Stop` hook in the repo's `.claude/settings.json` that runs `.claude/hooks/on-stop.sh`. The script's exit code decides what happens: [lh]

| Exit code | What happens |
|---|---|
| **0** | The check passed; Claude stops. |
| **2** | The check failed; Claude reads stderr and keeps working. |
| **1 or anything else** | Claude Code assumes the *hook* broke, shows an error and lets Claude finish. A failing test usually exits 1, so a naive hook lets red code through. |

```
#!/bin/bash
# .claude/hooks/on-stop.sh  (put your test, build and lint commands in scripts/check.sh)
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0   # cloud sessions only
cd "$CLAUDE_PROJECT_DIR" || exit 2
bash scripts/check.sh >&2 && exit 0         # checks pass: Claude may stop
echo "Checks failed"
exit 2                                         # send Claude back with the output
```

It runs only in the cloud because hooks run outside the sandbox: locally your tests could reach everything. Have the script give up after three tries so a check that can never pass doesn't hold a session for hours. That lets failing code through, so run the checks once more before you merge. Check it loaded with `/hooks`; debug with `claude --debug`. [lh]

### Prompts to copy

Before you say it's done: run the app, exercise the flow you changed, and show me the steps you ran and a screenshot. If a check fails three times, stop and tell me.

Fix the root cause in the code, not the test, and prove it by running the suite 30 times in a row.

Converting long documents with this library is slow. Find out why. Measure it first, then fix the biggest cause. Keep a change only if it's clearly faster and every test still passes, and show me the times before and after.

Run the auth tests after, and continue until they pass.

## Quick exercise · Cadence, about 15 min

1. Ask Claude to write `.claude/skills/verify/SKILL.md` for Cadence. It should run `npm run db:migrate; npm run db:seed; npm run dev`, open `http://localhost:5173`, visit one course page, screenshot it and report the steps it ran.
2. Run it twice. If it ever fails, fix the skill until it is reliable.
3. **Stretch:** find one function in Cadence with a property (a formatter, a sort, a progress calculation) and ask Claude for a fast-check property test for it. Break the function on purpose and confirm the test goes red.

**Agent-off check, 5 min:** Without the agent, plant a bug in the feature and find it using only your verify command. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

### Capstone, stage 5 of 7 · weekly study streak

Build a verify skill for the streak and get it passing twice in a row from a clean start. The exercise above is the warm-up; this stage adds to one feature that runs from lesson 2 to lesson 8.

**Rubric, all yes to pass.** Grade it yourself, or give the artifact and this rubric to a fresh Claude session and ask for yes or no with one line of evidence each.

1. It drives the real app and shows evidence (screenshot or output).
2. It passed twice in a row from a clean start.
3. The change could not edit the check.
4. A secret scan of the diff is clean.

## Checklist

### Before you start

- [ ] **Define "done" up front.** Name the command, test or screenshot that proves the task is finished before the agent starts. Decided afterwards, you'll rationalise any outcome. [t, c]
- [ ] **Decide how much checking this task gets.** A risky change gets as many checks as it needs; a minor fix gets a stopping point (run the changed tests once, the full suite once at the end). [op]

### Before you call it done

- [ ] **Run the real thing.** The agent started the app and exercised the changed flow end to end, for example in the browser via the Chrome extension. [a]
- [ ] **Read the evidence before the summary.** Look at the command the agent ran and its output first, then its "done" message. "Done ✅" with no steps does not count. [t, b]
- [ ] **Cheap checks first.** Tests, build, type check and lint pass locally before a PR. [a]
- [ ] **The test would have caught the bug.** For a fix, the new test fails without the fix and passes with it. [e]
- [ ] **No gaming.** The change didn't edit, skip or loosen the test or rule that judges it. No sleeps or retries added to make a flaky test pass. [a]
- [ ] **Three strikes.** If a check still fails after 3 fix attempts, stop and look yourself. The approach is probably wrong. [a, g]
- [ ] **Turn a miss into a rule.** If a bug got through, add a check, hook or line in CLAUDE.md/REVIEW.md so it can't happen twice. Prune old rules too. [a]
- [ ] **Secrets scan clean.** A secret scanner ran on the diff and blocks on any hit. [wsec]

Before you start

Before you call a change done

## Sources

- **[a]** [How the Claude Code team thinks about verification](../../notes/claude/blog/2026-11-16-how-the-claude-code-team-thinks-about-verification.md), Anthropic, Nov 2026. Same article in your Addy notes: ../../notes/X/AddyOsmani/2026-11-17-how-the-claude-code-team-thinks-about-verification.md
- **[b]** [The work after you open a PR](../../notes/claude/blog/2026-11-24-the-work-after-you-open-a-pr.md), Anthropic, Nov 2026
- **[g]** [A practical guide to shipping with Claude Code](../../notes/X/AddyOsmani/2026-11-25-a-practical-guide-to-shipping-with-claude-code.md), Addy Osmani, Nov 2026
- **[c]** [Claude Code in the cloud](../../notes/claude/blog/2026-10-06-claude-code-in-the-cloud.md), Anthropic, Oct 2026
- **[s]** [Lessons from building Claude Code: how we use skills](../../notes/claude/blog/2026-06-03-lessons-from-building-claude-code-how-we-use-skills.md), Anthropic, Jun 2026
- **[e]** [Spending your effort](../../notes/claude/blog/2026-09-25-spending-your-effort.md), Anthropic, Sep 2026
- **[w]** [A harness for every task: dynamic workflows](../../notes/claude/blog/2026-06-02-a-harness-for-every-task-dynamic-workflows-in-claude-code.md), Anthropic, Jun 2026
- **[q]** [Agentic code quality](../../notes/X/AddyOsmani/2026-08-12-agentic-code-quality.md), Addy Osmani, Aug 2026
- **[t]** [Critical thinking when agents do the work](../../notes/X/AddyOsmani/2026-11-03-critical-thinking-when-agents-do-the-work.md), Addy Osmani, Nov 2026
- **[m]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[v]** [Your ambition is your agent's bottleneck](../../notes/X/AddyOsmani/2026-12-02-your-ambition-is-your-agents-bottleneck.md), Addy Osmani, Dec 2026
- **[u]** [Agentic autonomy levels](../../notes/X/AddyOsmani/2026-07-03-agentic-autonomy-levels.md), Addy Osmani, Jul 2026
- **[o]** [Own the outer loop](../../notes/X/AddyOsmani/2026-07-08-own-the-outer-loop.md), Addy Osmani, Jul 2026
- **[l]** [All code is slop (except mine)](../../notes/youtube/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md), Lauren Tan
- **[j]** [How to ship millions of lines of agent-written code](../../notes/youtube/How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic.md), Jarred Sumner
- **[k]** [How Anthropic builds software in 2026](../../notes/youtube/How Anthropic builds software in 2026 with Katelyn Lesse.md), Katelyn Lesse
- **[f]** [The multi-agent architecture that actually ships](../../notes/youtube/The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory.md), Luke Alvoeiro, Factory
- **[h]** [Rethinking Claude Code best practices](../../notes/youtube/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic.md), Lydia Hallie
- **[p]** [How to actually code with AI](../../notes/youtube/How to Actually Code with AI (ft. Matt Pocock)_v2.md), Matt Pocock
- **[n]** [Your old prompts are making Claude worse](../../notes/youtube/Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic.md), Lance Martin
- **[z]** [Building and evaluating AI agents](../../notes/youtube/Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil.md), Sayash Kapoor
- **[d]** [Don't outsource the learning](../../notes/X/AddyOsmani/2026-05-17-dont-outsource-the-learning.md), Addy Osmani, May 2026
- **[r]** [讓 AI 值得放手 (Making AI worth letting go): Lauren Tan's method, compiled by Cab](../../notes/X/Lauren/2026-11-18-lauren-tan-let-ai-work.md), third-party summary, English translation
- **[x]** [How I use Claude Code to build apps](../../notes/X/AddyOsmani/2026-12-15-how-i-use-claude-code-to-build-apps.md), Addy Osmani, Dec 2026
- **[y]** [Harness, loop and graph: how to build AI agents that actually finish the job](../../notes/X/Mori/2026-12-12-harness-loop-and-graph-how-to-build-ai-agents-that-actually-finish-the-job.md), Mori, Dec 2026
- **[lh]** [Rethinking Claude Code best practices (article)](../../notes/claude/blog/2026-12-16-rethinking-claude-code-best-practices.md), Lydia Hallie, Anthropic, Dec 2026
- **[at]** [Testing for coding agents](../../notes/X/AddyOsmani/2026-12-18-testing-for-coding-agents.md), Addy Osmani, Dec 2026
- **[fv]** [App verification setup checklist](../../notes/field-notes/app-verification-setup-checklist.md), your field notes, Dec 2026
- **[ft]** [TLA+: checking every order of events](../../notes/field-notes/tla-plus.md), your field notes, Dec 2026. Its TLA+ sample has not been run in TLC
- **[fd]** [Dynamic workflows in Claude Code](../../notes/field-notes/dynamic-workflows.md), your field notes, Dec 2026
- **[wsec]** [Claude Code security](https://code.claude.com/docs/en/security), Anthropic docs. [web]
- **[wbp]** [Claude Code best practices](https://code.claude.com/docs/en/best-practices), Anthropic docs. [web]
- **[op]** [Getting the most out of Opus 5.6](../../notes/claude/blog/2026-12-21-getting-the-most-out-of-opus-5-6.md), Addy Osmani, Dec 2026

**Gaps worth a note:** security verification beyond the secret-scan gate above (which comes from web sources); mutation testing in practice (only named in [q]); a worked property-testing tutorial.

[← Lesson 5: The implementation loop](../05-implementation-loop.html) · [Course index](../index.html) · [Lesson 7: Code review →](../07-code-review.html)

Source links open the course notes when this page is opened from the repo.
