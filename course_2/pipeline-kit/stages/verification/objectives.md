# Verification: objectives and checks

Where it sits: after the agent has written a change and before you call it done or open a PR.

## O1. Choose how to verify a change

After this stage you can pick the check that actually proves a change works: run it end to end, then add E2E, property or differential tests where they fit.

**Check:** Take your last merged feature. Write down the one user flow that proves it works and run it by hand, with the agent off. Pass when you can name the step that would fail if the feature broke.

**Look for in the notes:** end to end, E2E, property tests, differential tests, flaky, unit tests pass but feature breaks.

## O2. Write a verify skill that reports evidence

After this stage you can give the agent a repeatable way to boot, drive and inspect your app, one that reports what it saw rather than "done".

**Check:** Create `.claude/skills/verify/SKILL.md` and run it 3 times. Pass when all 3 runs report the steps run and what was seen, and none of them flakes.

**Look for in the notes:** verify skill, SKILL.md, smoke test, report the steps, flaky behaviours, trust.

## O3. Put deterministic gates where the change can't touch them

After this stage you can enforce checks with hooks, CI and branch rules that the agent can't skip or edit, run cheapest first, and introduce them in observe mode.

**Check:** Add a hook that runs your tests when the agent finishes and exits with code 2 on failure. Break a test on purpose. Pass when the agent is sent back to fix it instead of reporting done.

**Look for in the notes:** hook, exit code 2, base branch, modify its own check, cheap checks first, observe mode, enforce, git hooks, CI.

## O4. Decide when a failure needs a human

After this stage you can set a stop rule for agent retries and know which failures go straight to a person.

**Check:** Write your stop rule (rounds before escalation, plus the kinds of change that always go to you) into CLAUDE.md. Pass when the rule has a number and at least one named category.

**Look for in the notes:** three rounds, escalate, redesign, irreversible, take it back, human attention.

## O5. Turn misses into rules, and prune them

After this stage you can promote a repeated miss into a written rule and remove rules that no longer earn their place.

**Check:** Find one comment or failure that came up on 2+ PRs and write it as a rule in CLAUDE.md or REVIEW.md, in a PR you commit yourself. Delete or merge one stale rule. Pass when both are done.

**Look for in the notes:** at least two PRs, identifiable from a diff, REVIEW.md, flaky tests root cause, tidy, delete rules.

## Out of scope

- Code review agents and approval policies: stage **review-and-ship**.
- Sandboxes, deny rules and secrets: stage **safety**.
- Writing the spec that defines "done": stage **plan**.
