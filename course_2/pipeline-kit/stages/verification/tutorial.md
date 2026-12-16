# Verification: tutorial

Verification is what lets you hand work to an agent without re-reading all of it: without it, you can only run one or two agents at once, because you check everything yourself. [f01]
By the end you will have a verify skill, a gate the agent can't skip, a stop rule, and a habit of turning misses into rules. [f11, f14, f12, f22]

## O1. Choose how to verify a change

Start by running the change, not by counting tests: the Claude Code team says running the app end to end matters more than tests. [f08]
Unit tests are faster, but they can pass while the feature is broken. [f05]
If you can only invest in one test type, pick end-to-end. [f04]

Two more kinds of test catch what E2E misses: [f06, f07]
- **Property tests:** state something that must always hold, and let a library generate many inputs to break it. [f06]
- **Differential tests:** run the old and new system on the same inputs and compare the results, which is useful in migrations. [f07]
- **Mutation testing**, from an opinion essay: change the code on purpose and check the tests notice. [f36]

Whatever you pick, keep it stable: flaky tests teach the agent to rerun instead of fixing the code. [f03]
A separate grader helps too: checking work against a rubric improved task success by up to 10 points in the team's internal testing. [f02]

**Check:** with the agent off, run the one user flow that proves your last feature works, and name the step that would fail if it broke. [f08, f04]

## O2. Write a verify skill that reports evidence

Write down how to start and drive your app once, as a skill named `verify`, instead of explaining it every session. [f09]
Put it at `.claude/skills/verify/SKILL.md`, in the repo root or next to the code it covers. You can have several. [f26, f10]

The key line in the skill: report the steps you ran and what you saw, and never report success without them. [f27]
Treat it as your smoke test harness, and make it fast and reliable. [f11]
Run it a few times and fix anything flaky, because people ignore verification they don't trust. [f28]

**Check:** run the skill 3 times. Pass if every run lists its steps and observations and none of them flakes. [f27, f28]

## O3. Put deterministic gates where the change can't touch them

The core rule: if a change can modify the check that judges it, the check is broken. [f14]
Keep the rules that gate changes on a branch the change can't modify, such as the base branch. [f15]
Agent commits made during an unattended watch skip git hooks, so required checks belong in CI and branch rules. [f30]

Run cheap checks first. Review your branch before you push it. [f29]
On the Claude Code team, the agent runs tests, build and linter before opening a PR. [f16]
One talk summary suggests this hook layout: lint on every edit, targeted tests when a task completes, and the full suite before finishing. [f41]
The same summary says a hook must exit with code 2 to send the agent back; exit code 1 still lets the task complete. Confirm this in the hooks docs before relying on it. [f40]
Spend checks only where they apply: a diff-triggered checklist runs just the 3 to 10 items whose trigger matches. [f18]
Review the latest commit only, because a passing review on an out-of-date commit means nothing. [f17]

Roll a new gate out in observe mode, so it logs what it would block and you can check for false positives before enforcing. [f20]
Observe mode only pays off if someone reads what it logged. [f31]
Leave an escape valve: after two blocked commits in a session, the team's gate lets the next one through so the agent doesn't get stuck. [f21]
Stamp each commit with how it was verified, including "none", so unverified commits can be found later. [f19]

**Check:** add a test hook that exits 2 on failure, break a test on purpose, and confirm the agent goes back to fix it. [f40, f41]

## O4. Decide when a failure needs a human

Set a stop rule with a number in it. On the Claude Code team, a check still failing after three rounds means the agent stops and brings in a human. [f12]
The PR watch works the same way: at most 3 pushes for one issue, then it reports what it tried. [f32]
Some calls go to a human straight away, such as a redesign request: a new API or a bigger scope. [f33]
An opinion essay argues humans should be pulled in only when the automated guardrails break. [f38]
A talk summary offers a test for which actions need hard rules: if the agent got this wrong once, could you take it back? [f42]
That summary cites a study in which humans caught about 14% of clearly dangerous commands and auto mode blocked 89%. The figure is reported secondhand, without a method. [f43]
When a check does pull in a person, it should say why. [f13]

**Check:** write your stop rule in CLAUDE.md, with the number of rounds and at least one category that always comes to you. [f12, f33]

## O5. Turn misses into rules, and prune them

Not every miss deserves a rule. A candidate must recur in at least two PRs and be detectable from a diff. [f22, f34]
A person approves the PR that adds the rule. [f35]
A bug missed on a small diff is a gap worth writing into REVIEW.md. [f23]
Flaky tests get the same treatment: no skipping, sleeps or retries. Without a root cause, delete the test and write down why. [f24]
Rules only grow if you let them, so prune them on a routine and delete the ones that no longer pay. [f25, f35, f39]

**Check:** promote one repeated miss (2+ PRs) into a rule in a PR you commit yourself, and delete or merge one stale rule. [f34, f35]

## Where sources differ

On retries, the sources agree: three rounds in the verification post, and at most 3 pushes in the shipping guide. [f12, f32]
On rule bars, they agree too: at least two PRs, approved by a person. [f22, f34, f35]
The one real difference is in emphasis. The opinion essay says humans should come in only when guardrails break. The team practice also sends redesigns and stuck checks to a human. The default is the team practice (grade B over C). [f38, f12, f33]

## Recall

1. How many failing rounds before the agent should stop and ask you? [f12]
2. What must every verify report contain? [f27]
3. Why must gating rules live on the base branch? [f14, f15]
4. What two conditions make a miss a candidate rule? [f22]
5. What should happen to a flaky test with no root cause? [f24]

<details><summary>Answers</summary>

1. Three rounds. [f12]
2. The steps run and what was seen. [f27]
3. A check the change can modify is broken. [f14]
4. It recurs in at least two PRs and is detectable from a diff. [f22]
5. Delete it and write down why. [f24]

</details>

→ Next: reference.md
