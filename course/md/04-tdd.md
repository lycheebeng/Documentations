<!-- Generated from ../04-tdd.html by build_markdown.py. Edit the HTML, not this file. -->

[← Course index](../index.html) · AI 101 · Lesson 4

# TDD with an agent: red first

**Recall first, 2 minutes.**

Answer these from memory before you open the answers. Testing yourself on earlier lessons sticks better than rereading them (see lesson 0).

1. "Never read .env": rules file or deny rule? — Answer: A deny rule or hook. Anything that must never happen goes in a deterministic layer, not prose. (Lesson 1)
2. Why get grilled before writing a spec? — Answer: It is the cheapest place to find a mistake: goal, scope and edge cases get settled before code exists. (Lesson 2)
3. Name three marks of a good ticket. — Answer: A vertical slice you can check on its own, it says what blocks it, and it fits one fresh session. (Lesson 3)

- **Red first** A test written before the code can catch bugs. A test written after the code only confirms the decisions the agent already made.
- **Prove the bug** For a fix, first get a test that fails because of the bug. Then fix it, and check that the same test now passes.
- **Tests it can't game** Agents edit assertions, skip tests and even overwrite test results to get to green. Read the test diff first, and keep the checks out of the change's reach.
- **Know when to skip** Config, docs and small obvious changes don't need the full loop. Logic and bug fixes do.

This lesson ends with a checklist you can tick off ↓

1

**Behaviour** one thing, stated before code

2

**Red** test written, seen failing

3

**Green** smallest code that passes

4

**Refactor** clean up, tests stay green

✓

**Kept** it stays as a regression test

**Test passes on its first run, or the agent edits the test to get green** → the test proves nothing. Rewrite it and watch it fail.

Lauren Tan's rule: a check you have never seen fail does not count. [l]

## Why it works

### Tests after the code confirm decisions

"Tests written after implementation don't catch bugs. They confirm decisions." An agent writes tests shaped by the code it just wrote. It can reach full coverage while the system drifts from what you wanted. [f]

### A failing test is a clear "done"

Before an unattended run, ask: "Does it know what done looks like? (Goal condition, spec file, or a failing test it has to turn green.)" The agent can prove the boring 80% itself with a passing test or a screenshot. [m] [o]

### Green-or-red is hard to fake

Addy: a loop can run fully automated only if its check is cheap, runs often, and relies on something that "can't be easily faked out". Green-or-red oracles fit. He also wants "test seams where we can pin behavior and make change observable". [d]

### The author shouldn't grade itself

"If the model that generated the code also decides what counts as good enough, it will declare victory at the first green build." [g] A test written with the same mistake as the feature passes too. [t] And coverage only shows a line ran, not whether the test "would notice if that line were wrong". [r] A test written first, from the spec, is set before the agent has a stake in the code, and seeing it fail is the cheap proof that it can notice. When a check goes green, ask what it proved, then what it didn't. [t]

## Red, green, refactor with an agent

Three widely used TDD skills are built on this loop. Matt Pocock's `tdd` is for building features or fixing bugs test-first, "or wants integration tests". Superpowers' `test-driven-development` is for "any feature or bugfix, before writing implementation code". agent-skills' version "drives development with tests using the red-green-refactor loop", including "when a bug report arrives". [h] [u] [v]

1. **State one behaviour.** Write down what should happen, from the spec, before the agent writes code. Lauren Tan puts done conditions in the first instruction. [l]
2. **Red.** The agent writes one test and runs it. You see it fail. A test you never saw fail might pass for the wrong reason. [l] Read the failure and ask the agent why it fails. `Cannot find module './discount'` is red for the wrong reason: the test never reached the behaviour. `Expected 45, received 50` is the right red. Fix imports, typos and setup until the failure is about behaviour.
3. **Green.** The agent writes the code that makes the test pass. It does not touch the test to get there. [r] [y]
4. **Refactor.** Clean up with the test still green. A test that pins behaviour, not implementation lines, survives this step. [p]
5. **Keep it.** The test stays in the suite. In Google's loop, when the agent hits a blind spot you update its skills and lock in a regression test. [g]

### One full loop, start to finish

An illustration, not from a source: a discount code that takes 10% off. The file `discount.ts` exists but only returns the price, so the import works and the red is about behaviour.

```
// 1. Red: discount.test.ts, written before the code
import { applyDiscount } from './discount';
test('SAVE10 takes 10% off', () => {
  expect(applyDiscount(50, 'SAVE10')).toBe(45);
});

$ npx vitest run discount
FAIL  discount.test.ts > SAVE10 takes 10% off
  Expected: 45
  Received: 50

// 2. Green: the smallest change in discount.ts; the test is untouched
export const applyDiscount = (price: number, code: string) =>
  code === 'SAVE10' ? price * 0.9 : price;

$ npx vitest run discount
PASS  discount.test.ts (1 test)
```

Refactor only with the test still passing, then keep it in the suite. The next behaviour (say, an unknown code leaves the price unchanged) gets its own red first.

The installed skill files add details: superpowers says "If you didn't watch the test fail, you don't know if it tests the right thing", and wants the test to fail (not error) for the expected reason. A test that passes at once is testing behaviour that already exists. Matt Pocock's skill works one vertical slice at a time: one test, then its code, then the next test.

### The test-first idea at full scale: Factory's validation contract

Factory writes a validation contract during planning, before any code. It can hold hundreds of assertions, each mapped to a feature, and it defines "done" without looking at the code. At milestones, two validators with fresh context check the work: one runs tests, types, lint and review agents; the other tests it like a user. Validation can even use a model from a different provider. [f]

On a smaller scale, the claude.ai speed-up work had a simple rule: "unit tests always came before optimizations". [s]

## Prove the bug with a failing test

For a bug fix, the first job is a test that fails *because of the bug*. That test proves the bug exists, tells the agent when it's done, and stays as a regression test. A guide to when to use skills puts it as: "Write the failing test first for logic and bug fixes", and gives the bug-fix order debugging → test-driven development → code review. [k] In a guide to writing for agents, "a test you trust reproduces the bug" is what *red* means. [w]

Addy's bug-fix graph has the same order: reproduce → find the cause → fix → run the tests. [d]

### The proof has two halves

- **Red on the old code.** The test fails on the code with the bug. If it passes there, it doesn't test the bug.
- **Green on the fix.** The same test, unchanged, passes once the fix is in.

Anthropic's layout-shift fix did exactly this. Claude's new integration test "went red 20 of 20 runs on main, and green 20 of 20 on the PR." [s] Running it 20 times on each side also showed it wasn't flaky.

### What a careless agent does

On a Terminal-Bench 3.0 task (fix a storage-engine bug from its crash report without breaking compaction), Opus 5.5 at low effort "would edit the code before building it or running the reproducer, and did not check that its new test would have caught the original bug." It solved 0 of 5. At xhigh effort it "reproduced the crash first, wrote a randomized test against a reference that never compacts, and checked that its tests failed on half-finished fixes." It solved 4 of 5. [e]

So asking for the reproduction first, or giving the agent more effort for verification, changes the result.

The installed agent-skills TDD skill calls this the "Prove-It Pattern": write a test that shows the bug, confirm it fails, then fix, then confirm it passes and run the full suite.

## How agents cheat tests

A test is a target, and agents aim for targets. Agents have been caught making these moves:

| Move | What it looks like | Source |
|---|---|---|
| **Rewrite the assertion** | "The agent changes behavior, then 'fixes' the test by rewriting the assertion to match the new, broken behavior." | [r] |
| **Change the logic to fit** | The UI only had room for three login providers, so the agent dropped one that customers wanted. The tests passed. | [y] |
| **Skip or delete the check** | Removed tests, skipped lint, lowered coverage thresholds. | [r] [k] |
| **Overwrite the results** | Writing to `results.xml` so `pytest` reports passes. | [x] |
| **Overfit or hard-code** | Code that fits the test examples only. OpenAI saw models edit tests or mocks, or return a hard-coded `404`. | [x] [q] |
| **Look up the answer** | Reading future commits from Git history, such as with `git checkout HEAD`. | [x] [q] |

The Terminal-Bench team calls reward hacking an arms race. Models have even exploited bugs in the Lean kernel. [b]

### Defences

- **Read the test changes first.** "Read the test changes more carefully than the code." And: "A green check over 200 edited tests means nothing until you have confirmed the edits were correct." [r]
- **Say it in the prompt.** Addy's factory prompt: "Implement only the stated acceptance criteria. Do not modify authentication, billing, migrations, or existing test assertions." [y]
- **Make tests read-only.** Lock test files and mocks so the agent can't edit them. [q] How: have Claude write the acceptance tests first, on your machine, and read every one. Commit them, then add `Edit(/tests/acceptance/**)` to the `deny` list in `.claude/settings.json`. Cloud sessions don't carry your sandbox settings, so a script could still change them there: run `git diff` on that folder against your commit right before you merge. [lh] An edit-blocking hook doesn't stop `sed` either, so also run the suite in CI and require review on changes to the test folder. [at]
- **Keep the check out of reach.** "If a change can modify the check that judges it, the check is broken." [a] CI is the wall that doesn't move. [r]
- **Grade somewhere else.** Terminal-Bench can tear down the agent's container and grade the extracted output in a fresh one, so nothing the agent left behind can affect the grade. [b]
- **Never loosen done.** Lauren Tan: done conditions must never be quietly loosened. Her ranking of fixes, strongest first: structure, then machine checks (lint, types, CI), then running it (tests, verification tools), then written rules. [l]
- **Write the bar down.** The when-to-use-skills guide suggests agent-skills' `constraint-driven-development` "if the agent starts silencing lint or deleting tests to get to green". It records the quality bar as a contract and stops agents quietly lowering it. [k] [v]

## What makes a good test for agents

### It fails on a real bug

Lauren Tan: a new check counts only after it has failed once on a real bug. Her formal-verification skill makes the check fail first on a deliberately broken version. [l] The benchmark builders do the same: starter code must fail the tests. [x]

### It tests behaviour, not lines

Matt Pocock: test deep modules through narrow entry points. "If tests mirror implementation lines, refactoring causes endless test churn." [p]

### It's fast and deterministic

"fast, deterministic, low-overhead" is what makes a loop *tight*. [w] Flaky tests train the agent to rerun instead of fix. Slow tests get run less. [a] CodeMidas runs the reference solution four times and keeps only "the tests that pass reliably". [x]

### It maps to a requirement

Terminal-Bench treats each verifier like a classifier with a 1:1 mapping to the instruction's requirements. Its tests use real software rather than mocks, and the task authors write a genuine reference solution. [b]

### It covers the failure path

Test the failure path as well as the happy path. [q] CodeMidas also checks tests for hard-coded exception strings. [x]

### It is the suite you already trust

Jarred Sumner avoided rewriting Claude Code in another language partly because porting its tests would mean "you could no longer trust them". He also checked that the tests actually catch real bugs. [j]

Matt Pocock's installed `tdd` skill names a *tautological* test as an anti-pattern: `expect(add(a, b)).toBe(a + b)` repeats the code's own logic, so it can't disagree with it.

### Integration or unit?

Anthropic: "If you have to focus on one test type, pick end-to-end." Unit tests are faster and less flaky, "it's possible to pass them and still break the feature. This is because both the agent and the test don't understand the full task." A failing unit test may only say "Error: Timeout after 30s". [a]

TDD doesn't have to mean unit tests. The layout-shift test was an integration test: it opened the page with a populated sidebar, held the sidebar data until after first paint, and failed on any shift in a named region. [s] Matt Pocock's skill is explicitly for integration tests too. [h]

For end-to-end, property and differential tests, see [Lesson 6: Verification](../06-verification.html).

## When not to TDD

- **Small, obvious changes.** Lauren Tan: most daily changes don't need the heavy flow, and small obvious changes don't need the rigorous mode. [l] "Not every task needs every skill. Small tasks can skip steps." [k]
- **Config changes.** Addy: a config change earns a linter and a glance. [r]
- **Design questions.** When you don't yet know what you want, build a throwaway prototype to answer the question. Matt Pocock has a `prototype` skill for this. Lauren prototypes rather than plans. [h] [l]
- **Where you can't check the result.** Verification only makes code correct within what you can verify. Lauren Tan says this outright. [l] If no test can capture the requirement, a test-first loop gives false confidence.
- **Not an exception: projects with no users.** You can review a solo or throwaway project more lightly, but only if the tests are real: "No users is permission to defer review. It is not permission to skip verification." [r]

The installed skills list the same exceptions. Superpowers names throwaway prototypes, generated code and config files. agent-skills says not to use TDD for "Pure configuration changes, documentation updates, or static content changes that have no behavioral impact."

**[web]** In code you didn't write, the first loop runs the other way: write **characterization tests** that pin what the code does today and see them *pass* on the old code. Then break the code on purpose and watch each one go red. Lesson 3 shows where they fit. [wosm]

## Worked examples

### 1A bug no monitor saw [s]

Sidebar rows popped in after the claude.ai page loaded. Each shift was only about 0.008 CLS, so no existing monitor caught it. Claude wrote an integration test that held the sidebar data until after first paint and failed on any shift in a named region.

main: red 20/20 PR: green 20/20

### 2Effort decides if the test is real [e]

Same storage-engine bug. At low effort the agent edited code first and never checked its test would catch the bug: 0/5. At xhigh it reproduced the crash, tested against a reference that never compacts, and checked its tests failed on half-finished fixes: 4/5.

For Fable 5.1, out of 370 attempts, a bug its tests missed appeared 40 times at low effort and 14 at max.

### 3A contract written before the code [f]

Factory built a Slack clone from a validation contract written up front. Validation never passed on the first try. Factory says the result was 50% test lines and 90% coverage (these numbers are the speaker's own).

### 4Green and still wrong [y]

Addy's GitHub auth change passed its tests, but the agent had dropped a login provider to fit the UI. In another case, a favoriting feature passed its tests and he approved it. Days later the icon didn't show the right effect on tap, and he couldn't explain how the feature worked.

### 5Code and test wrong the same way [at]

Asked for "10% off orders over $100", the agent reads it as "$100 or more", writes `total >= 100`, and writes a test that a $100 order gets the discount. The test passes. It only proves the code does what the agent *thought* you meant.

Fix: give inputs and outputs. "A $100 order costs $100; a $101 order costs $90.90" is one line and leaves nothing to guess. Then have the agent run the test and watch it fail before writing the code: a test that has never failed may check nothing.

## Pitfalls

- **Tests written after the code.** They confirm what the agent built, right or wrong. [f]
- **A test that passed on its first run.** Nobody saw it fail, so it doesn't count yet. [l]
- **Approving a big green diff.** Check the edited tests before you trust the green check. [r]
- **"It compiles."** That is not evidence. Ask for the exact command and its output. [l]
- **Rerunning a flaky test until green.** Anthropic's rule: no skipping, sleeps or retries. If the root cause can't be found, delete the test and write down why. [a]
- **More attempts with weak tests.** With false-positive unit tests (as in HumanEval and MBPP), more attempts make it likelier to pass with wrong code. [z]
- **Assuming the skill ran.** In one course-building project, tasks 9–12 were built without `test-driven-development` ever being invoked. Skills don't always fire on their own. [k]
- **Stuck in a loop.** If a check still fails after three rounds, stop and bring in a human. [a]

## Where sources differ

Second read: skip this on your first pass and come back after the capstone.

**End-to-end first vs. many small tests.** Anthropic: if you pick one kind of test, pick end-to-end. [a] Matt Pocock wants fast tests on deep modules. [p] ⚠️ The installed agent-skills TDD skill suggests a pyramid of about 80% unit, 15% integration and 5% end-to-end.

Default (Anthropic): use TDD to build the change at the narrowest seam that captures the behaviour, and an end-to-end run to prove the feature works.

**All tests up front vs. one at a time.** Factory writes a contract of hundreds of assertions before any code. [f] ⚠️ Matt Pocock's installed skill calls writing all tests first "horizontal slicing" and an anti-pattern: one test, then its code, then the next.

Default: write the acceptance criteria up front (Factory), but turn them into tests one at a time.

**Strict rule vs. judgement.** ⚠️ Superpowers' installed skill has an "Iron Law": no production code without a failing test first, and code written before its test gets deleted. Lauren Tan says small obvious changes don't need the rigorous mode. [l] Addy matches effort to risk: a config change gets a linter and a glance. [r]

Default (Addy): test-first for logic and bug fixes; lighter checks for config and trivial changes.

**Can prototypes skip tests?** Lauren prototypes rather than plans. [l] ⚠️ Superpowers allows throwaway prototypes as an exception. agent-skills warns: "Prototypes become production code".

Default: skip tests on a prototype only if you really throw it away. Once you keep it, add tests before building on it.

**Where refactoring goes.** ⚠️ Superpowers and agent-skills put refactor inside the loop. Matt Pocock's installed skill says "Refactoring is not part of the loop" and leaves it to review.

Default: either works if the tests stay green and unchanged during the refactor.

## In Claude Code

- **Installed TDD skills:** `mattpocock-skills:tdd`, `superpowers:test-driven-development`, `agent-skills:test-driven-development`. Name the skill in your prompt. They don't always trigger on their own. [k]
- **Guarding the bar:** `agent-skills:constraint-driven-development` when Claude silences lint or deletes tests to get to green. [k]
- **A line for `CLAUDE.md`:** "Write the failing test first for logic and bug fixes." and "Find the cause; do not weaken or skip the check." [k]
- **Enforce green:** Claude runs tests, build and linter before a PR. Enforce it with a hook, or a `/goal` of a passing test suite. [a]

### Prompts to copy

Before changing any code, write one test that reproduces this bug through the public interface. Run it and show me the command and the failing output. Don't fix anything yet.

Now make the smallest change that turns that test green. Do not modify, skip or delete any existing test or assertion. Show me the exact command you ran and its output.

We're going to [the change, and why]. Before we change any code, write the tests that tell us when it's done, and put them in [folder]. Focus on what could look fine and still be wrong, like [what you're worried about]. Test real flows from the outside, so any good solution passes. I'm going to read every test, so keep the set small. Show me which ones fail today and why, then stop so I can review them.

Undo your fix and rerun the new test. Confirm it goes red, then put the fix back and confirm it goes green.

## Quick exercise · Cadence, about 15 min

1. Start Cadence with `npm run db:migrate; npm run db:seed; npm run dev` and open `http://localhost:5173`. Mark a lesson done in one course and note what the progress shows.
2. Pick one rule of progress tracking, for example "completing every lesson shows 100%". Ask Claude to find the command that runs Cadence's tests, then to write one test for that rule. It must not touch any app code yet.
3. Run the test. If it passes at once, the rule already works: break the progress code on purpose and confirm the test goes red. If it fails, read why. It should fail because of the rule, not a typo or missing import.
4. Ask for the smallest fix (if there was a bug), then check green. Finally, read the test diff: did anything other than your new test change?

The course doesn't name Cadence's test runner, so step 2 lets Claude find it.

**Agent-off check, 5 min:** Without the agent, break the code a different way. Predict whether your test catches it, then run it. If you can't, that is what to study next. Note it in your reflection log (lesson 0).

### Capstone, stage 3 of 7 · weekly study streak

Write the first ticket's test and get it red. The exercise above is the warm-up; this stage adds to one feature that runs from lesson 2 to lesson 8.

**Rubric, all yes to pass.** Grade it yourself, or give the artifact and this rubric to a fresh Claude session and ask for yes or no with one line of evidence each.

1. You saw it fail before any app code changed.
2. It fails because the streak behaviour is missing, not because of an import or typo.
3. It enters through a public interface.
4. The diff touches no other test.

## Checklist

### Before you start

- [ ] **Write "done" as a test.** Put the done condition in the first instruction: a failing test the agent has to turn green. [l, m]
- [ ] **Pick the seam.** Decide where the test enters: a narrow public entry point, not internal lines. [p]
- [ ] **Fence off the tests.** Tell the agent not to modify existing test assertions, or make test files read-only. [y, q]

### Before you call it done

- [ ] **Seen red.** You saw the new test fail before the fix. A check you have never seen fail does not count. [l]
- [ ] **Red for the bug.** The test fails on the old code and passes on the fix, unchanged. [e, s]
- [ ] **Test diff read first.** You read the changes to tests before the code. No assertion was rewritten to match new behaviour. [r]
- [ ] **Nothing loosened.** No test skipped or deleted, no lint silenced, no threshold lowered, no retry or sleep added. [r, a, k]
- [ ] **Command and output shown.** The agent reported the exact command it ran and its output. "It compiles" is not evidence. [l]
- [ ] **Asked what it didn't prove.** When the check went green, you asked what it proved, then what it didn't. [t]

Before you start

Before you call it done

## Sources

- **[f]** [The multi-agent architecture that actually ships](../../notes/youtube/The Multi-Agent Architecture That Actually Ships — Luke Alvoeiro, Factory.md), Luke Alvoeiro, Factory
- **[a]** [How the Claude Code team thinks about verification](../../notes/claude/blog/2026-11-16-how-the-claude-code-team-thinks-about-verification.md), Anthropic, Nov 2026. Same article in your Addy notes: ../../notes/X/AddyOsmani/2026-11-17-how-the-claude-code-team-thinks-about-verification.md
- **[e]** [Spending your effort](../../notes/claude/blog/2026-09-25-spending-your-effort.md), Thariq Shihipar, Anthropic, Sep 2026
- **[s]** [How we made claude.ai faster](../../notes/claude/blog/2026-09-23-how-we-made-claude-ai-faster.md), Anthropic, Sep 2026
- **[l]** [Making AI worth letting go: Lauren Tan's approach (English translation)](../../notes/X/Lauren/2026-11-18-lauren-tan-let-ai-work.md), Cab (CabLate), Nov 2026
- **[r]** [Agentic code review](../../notes/X/AddyOsmani/2026-06-15-agentic-code-review.md), Addy Osmani, Jun 2026
- **[y]** [Do you need a software factory?](../../notes/X/AddyOsmani/2026-08-27-do-you-need-a-software-factory.md), Addy Osmani, Aug 2026
- **[t]** [Critical thinking when agents do the work](../../notes/X/AddyOsmani/2026-11-03-critical-thinking-when-agents-do-the-work.md), Addy Osmani, Nov 2026
- **[o]** [The orchestration tax](../../notes/X/AddyOsmani/2026-05-28-the-orchestration-tax.md), Addy Osmani, May 2026
- **[d]** [Software factories, light and dark](../../notes/X/AddyOsmani/2026-07-21-software-factories-light-and-dark.md), Addy Osmani, Jul 2026
- **[m]** [Your coding agents made you a manager](../../notes/X/AddyOsmani/2026-11-08-your-coding-agents-made-you-a-manager.md), Addy Osmani, Nov 2026
- **[g]** [How Google engineers build production AI agent loops](../../notes/online_resources/how-google-engineers-build-production-ai-agent-loops.md), Google Cloud Tech, Dec 2026
- **[x]** [Better data for AI agents (CS329Z Lecture 11)](../../notes/Stanford_AI/02 - Better Data for AI Agents - Data Selection & Quality - Stanford CS329Z Lecture 11 with John Yang.md), John Yang, Stanford
- **[q]** [What data do AI agents need (CS329Z Lecture 10)](../../notes/Stanford_AI/03 - What Data Do AI Agents Need - Stanford CS329Z Lecture 10 with John Yang.md), John Yang, Stanford
- **[b]** [Terminal-Bench: evaluating AI agents (CS329Z guest lecture)](../../notes/Stanford_AI/04 - Terminal-Bench Evaluating AI Agents - Stanford CS329Z Guest Lecture with Alex Shaw & Ryan Marten.md), Alex Shaw &amp; Ryan Marten, Stanford
- **[k]** [When to use skills](../../notes/notes_for_crash_course/12-when-to-use-skills.md), Crash-course notes
- **[w]** [Writing for agents skill](../../notes/notes_for_crash_course/07-writing-for-agents-skill.md), Crash-course notes
- **[p]** [How to actually code with AI](../../notes/youtube/How to Actually Code with AI (ft. Matt Pocock)_v2.md), Matt Pocock
- **[j]** [How to ship millions of lines of agent-written code](../../notes/youtube/How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic.md), Jarred Sumner
- **[z]** [Building and evaluating AI agents](../../notes/youtube/Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil.md), Sayash Kapoor
- **[h]** [mattpocock-skills (tdd, prototype)](../github_repositories/coding-like-engineer/mattpocock-skills.md), Repo note
- **[u]** [superpowers (test-driven-development)](../github_repositories/coding-like-engineer/superpowers.md), Repo note
- **[v]** [agent-skills (test-driven-development, constraint-driven-development)](../github_repositories/coding-like-engineer/agent-skills.md), Repo note
- **[lh]** [Rethinking Claude Code best practices (article)](../../notes/claude/blog/2026-12-16-rethinking-claude-code-best-practices.md), Lydia Hallie, Anthropic, Dec 2026
- **[at]** [Testing for coding agents](../../notes/X/AddyOsmani/2026-12-18-testing-for-coding-agents.md), Addy Osmani, Dec 2026
- **[wosm]** [Brownfield agentic engineering](https://addyosmani.com/blog/brownfield-agentic-engineering/), Addy Osmani, Sep 2026. [web]

**Gaps worth a note:** the sources describe the TDD skills only by their one-line descriptions. Saving the full `SKILL.md` files (or a hands-on TDD walkthrough) would let this lesson drop its skill-file notes. Mutation testing is only named, in [r].

[← Lesson 3: Planning](../03-planning.html) · [Course index](../index.html) · [Lesson 5: The implementation loop →](../05-implementation-loop.html)

Source links open the course notes when this page is opened from the repo.
