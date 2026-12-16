# Verification: reference

## Before you start

- [ ] Name the user flow that proves this change works, and plan to run it end to end. [f08, f04]
- [ ] Check that a verify skill exists at `.claude/skills/verify/SKILL.md`. [f26]
- [ ] Check that gating rules live on the base branch, not in the branch being changed. [f14, f15]
- [ ] Fix or delete any test known to be flaky before relying on it. [f03, f24]

## Before you call it done

- [ ] The agent ran tests, build and linter locally before opening a PR. [f16]
- [ ] The verify report lists the steps run and what was seen, not just "success". [f27]
- [ ] You reviewed your own branch before pushing. [f29]
- [ ] Any review you rely on ran on the latest commit. [f17]
- [ ] The commit records how it was verified, even if the answer is "none". [f19]
- [ ] Required checks run in CI or branch rules, not only in local git hooks. [f30]

## Decision rules

If a check still fails after 3 rounds, stop and bring in a human. [f12, f32]
If the fix needs a redesign (a new API or a bigger scope), hand it to the human. [f33]
If a mistake can't be taken back once made, enforce it with a hard rule instead of trusting the model. (Talk summary.) [f42]
If a test is flaky and you can't find the root cause, delete it and write down why. Don't add sleeps or retries. [f24]
If a miss recurs on 2+ PRs and is visible in a diff, propose a rule, and have a person approve the PR. [f22, f34, f35]
If a bug is missed on a small diff, add a REVIEW.md rule for it. [f23]
If a new gate isn't proven yet, run it in observe mode and read its logs before enforcing. [f20, f31]
If commits are blocked twice in a session, let the next one through rather than trap the agent. [f21]
If you can only add one test type, add end-to-end. [f04]
If you're migrating, add a differential test that compares old and new on the same inputs. [f07]

## In Claude Code

A verify skill that reports evidence. Customise the commands. [f26, f27, f28]

```markdown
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

A stop rule for CLAUDE.md. [f12, f32, f33]

```markdown
## When to stop
- If a check still fails after three rounds, stop and report what you tried.
- Redesigns (new API, bigger scope) come to me; don't attempt them.
```

Hooks layout (from a talk summary): lint on edit, targeted tests on task completion, the full suite before finishing, and exit code 2 on failure so the agent goes back. [f41, f40]

```text
on file edit     -> linter            (exit 2 on failure)
on task complete -> targeted tests    (exit 2 on failure)
before finishing -> full test suite   (exit 2 on failure)
```

⚠️ Not from your notes: the hook event names and settings.json shape are left out on purpose. Copy them from the Claude Code hooks docs.

A flaky-test rule for CLAUDE.md. [f24]

```markdown
- Never skip a flaky test, add sleeps, or retry until it passes.
- If you can't find the root cause, delete the test and write down why.
```

→ Study it: tutorial.md
