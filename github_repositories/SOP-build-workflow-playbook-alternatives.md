# SOP alternatives: full playbook

This is the companion to [SOP-build-workflow-playbook.md](SOP-build-workflow-playbook.md). It takes each of the 11 steps and covers the best alternatives to the skill the SOP uses: when to swap, what to type, what you get, and how it differs. Quick version: the step-flow table in [SOP-skill-alternatives.md](SOP-skill-alternatives.md). That file also has the full list of every candidate with its links.

**Status labels:**
- **installed**: you can use it now.
- **catalogue only**: install it from the repo named in brackets first.
- **needs X**: it works only inside that framework's set-up (GSD, BMAD, gstack, Paperclip).

The ratings come from each skill's SKILL.md headings and opening text. Before you rely on a catalogue-only skill, read its SKILL.md in full.

Running example, same as the SOP: *"I want my Pokédex app to find Pokémon even when I misspell the name."*

---

## Phase A: Clarify (what are we building?)

### 1. Check understanding (SOP: `/in-your-own-words`)

**`interview-me`** (agent-skills, installed)
- **Swap when:** the idea is a loose "build me X" with no "for whom" or "why now", or Claude's restatement from `/in-your-own-words` was wrong.
- **Prompt:** `interview me about this idea`
- **You get:** a series of questions, one at a time, until Claude is about 95% sure what you actually want. It ends with a summary of your intent.
- **Differs:** it asks questions and goes deeper; `/in-your-own-words` restates the goal once.
- **Cost:** many back-and-forth turns, so it is overkill when the goal is already clear.

**Partial fits:**
- `wait-what` (mattpocock, installed) catches it when you and Claude are talking past each other. Use it mid-chat, not at the start.
- `bro`, `recall`, `ketchup` and `teach` (pstack, installed) re-explain where things stand when you come back to a chat.

### 2. Name the problem (SOP: `/reframe`)

**`domain-modeling`** (mattpocock, installed)
- **Swap when:** the project needs a lasting shared vocabulary, not just a one-off rewrite.
- **Prompt:** `build a glossary for fuzzy search in this project`
- **You get:** a `GLOSSARY.md` (for example *edit distance*, *candidate*, *match threshold*), fuzzy words pinned down, and ADRs for any decisions made.
- **Differs:** it records the terms in the repo; `/reframe` brings in terms from outside and from nearby fields.

**`first-principles-skill`** (catalogue only)
- **Swap when:** you suspect the feature shouldn't exist, or that it rests on a wrong assumption.
- **You get:** Phase 0 asks "should this exist at all?". Then each assumption is challenged in turn, and the problem is rebuilt from the basics.
- **Differs:** it questions the problem itself; `/reframe` names it better.

**`context-and-decisions`** (ECC, catalogue only) records the context and decisions behind a problem before work starts.

**For changes to existing code**, understand the code before reframing:
- `how` / `why` (pstack, installed) explain what the code does and why it is shaped that way.
- `codebase-onboarding` and `code-tour` (ECC) give a guided tour.
- `pathfinder` finds the route through unfamiliar code.
- The `understand` family (Understand-Anything) and `graphify` build a knowledge graph of the code first; they take more set-up.

### 3. Stress-test (SOP: `/grill-me` or `idea-refine`)

**`interrogate`** (pstack, installed)
- **Swap when:** a wrong call would be expensive, and you want objections that have to prove themselves.
- **Prompt:** `/interrogate the plan for typo-tolerant search`
- **You get:** findings from adversarial reviewers, each backed by evidence. Findings without evidence are dropped.
- **Differs:** `grill-me` questions you; `interrogate` attacks the plan and filters out weak objections.

**`doubt-driven-development`** (agent-skills, installed)
- **Swap when:** you're in unfamiliar code, or touching security, a migration or anything irreversible.
- **Prompt:** `use doubt-driven development for this`
- **You get:** each non-trivial decision is checked by a reviewer with a fresh context before it stands.
- **Differs:** it keeps running through the build, not just once before it.

**`superpowers:brainstorming`** (installed)
- **What it does:** asks questions, proposes 2–3 approaches, then writes a design for you to approve.
- **Use it when:** you want a design doc out of the stress-test.

**`office-hours`** (gstack, catalogue only)
- **What it does:** challenges the premise with forcing questions in a YC office-hours style.
- **Pair with:** `plan-ceo-review` for a review of scope and ambition.

**`council`** (ECC, catalogue only)
- **What it does:** four voices argue a decision.
- **Use it when:** a choice has real trade-offs, such as a library vs a hand-written edit-distance function.
- **Variant:** `council-multi-model` uses several models.

**Partial fits:**
- `bmad-forge-idea` and `bmad-advanced-elicitation` (need BMAD).
- `gsd-discuss-phase` and `gsd-explore` (need GSD).
- `autoplan` (gstack).
- `codex` gets a second opinion from another model.
- `agent-cast` (khazix, installed) asks another AI CLI on your machine (Codex, Gemini) for its own plan or a critique.
- `to-questionnaire` (mattpocock, installed) turns the open questions into a form you fill in.

### 4. Deepen the prompt (SOP: `/sharpen`)

Keep `/sharpen` for expert depth. The closest installed swap is `leader`.

**`leader`** (khazix, installed)
- **Swap when:** you want to hand the task to an agent that runs on its own, for example with `/goal`.
- **Prompt:** `/leader make the Pokédex search find misspelled names`
- **You get:** Claude researches the repo first, asks at most 5 questions, then writes a goal brief under 4000 characters. The brief has the done-state, the commands that prove it, the no-go areas and the calls it made for you.
- **Differs:** `/sharpen` deepens your own prompt with expert methods and sources; `leader` turns the idea into a self-contained brief with acceptance checks. It overlaps with step 5.

**`prompt-optimizer`** (ECC, catalogue only)
- **Use it when:** you already have a written prompt and want it critiqued and rewritten.
- **You get:** a critique, then a rewritten prompt.
- **Differs:** it improves the prompt as text. `/sharpen` asks what an expert would do, which raw sources to use and how the result will be proven, so it adds depth rather than wording.

**Add-ons that cover one part of `/sharpen`:**
- `source-driven-development` (installed) grounds each decision in official docs; it covers the "raw sources" question.
- `context-engineering` (installed) sets up the right context for the session.
- `research` (mattpocock, installed) investigates a question in primary sources and saves the findings to a file.
- `search-first` and `documentation-lookup` (ECC) look things up before writing code.

---

## Phase B: Specify and plan (how will we build it?)

### 5. Spec (SOP: `spec-driven-development`)

**`to-spec`** (mattpocock, installed)
- **Swap when:** steps 1–4 already covered the idea in this chat, or you track work in an issue tracker.
- **Prompt:** `/to-spec`. Run `/setup-matt-pocock-skills` once per repo first.
- **You get:** a spec written from the conversation without another interview, published to your issue tracker.
- **Continue with:** `/to-tickets` (step 6) and `/implement-spec` (step 8).

**`intent-driven-development`** (ECC, catalogue only)
- **What it does:** writes down the intent and acceptance criteria before any code.
- **Use it when:** you mostly need checkable criteria, such as "finds 'Pikachu' from 'pikachoo'".

**`spec`** (gstack, catalogue only)
- **What it does:** writes the spec in strict phases.
- **Use it when:** you are already on the gstack track.

**Add-ons:**
- `constraint-driven-development` (installed) writes the quality bar into a `CONSTRAINTS.md`, for example the response-time limit.
- `api-and-interface-design` (installed) designs the search function's interface.
- `prototype` (mattpocock, installed) builds something throwaway to answer one design question before the spec, for example "is edit distance 2 enough?".
- `documentation-and-adrs` (installed) records the decisions.
- `doc-coauthoring` (installed) co-writes any doc in stages.

**For games** (awesome-gamedev-agent-skills, catalogue only): `prototype-fast` builds a throwaway prototype to answer one question, and `game-docs` writes a one-page design doc.

### 6. Plan (SOP: `writing-plans`)

**`planning-and-task-breakdown`** (agent-skills, installed)
- **Swap when:** you want vertical slices with checkpoints rather than superpowers' file map and checkbox steps.
- **Prompt:** `break the spec into tasks`
- **You get:** ordered tasks, each a thin end-to-end slice with a checkpoint, plus notes on which tasks can run in parallel.

**`to-tickets`** (mattpocock, installed)
- **What it does:** turns the spec into tracer-bullet tickets with the blockers marked.
- **Use it when:** you are on the issue-tracker track.

**`wayfinder`** (mattpocock, installed)
- **What it does:** plans through fog of war, with one decision ticket for each unknown.
- **Use it when:** too much is unknown for a full plan.

**`figure-it-out`** (pstack, installed)
- **What it does:** designs the workflow itself before planning it.
- **Use it when:** you are facing a big migration with no clear path.

**Catalogue only:**
- `blueprint` (ECC) writes a plan a fresh agent can run cold, split across several PRs.
- `plan-eng-review` (gstack) has an engineering manager review the plan's architecture, data flow and tests.
- `make-plan` (claude-mem) writes a phased plan.
- The ECC `planner` agent writes step-by-step plans.
- `gsd-plan-phase` plans a phase and has a checker agent verify the plan (needs GSD).

---

## Phase C: Build

### 7. Isolate (SOP: `using-git-worktrees`)

**No strong alternative. Keep the SOP skill.** What the catalogue has:
- **Guards, not isolation:**
  - `git-guardrails-claude-code` (mattpocock, installed) is a hook that blocks dangerous git commands. It is worth adding alongside worktrees.
  - `freeze`, `guard` and `careful` (gstack) and `safety-guard` (ECC) do similar jobs.
- **For parallel work:**
  - `gsd-workspace` and `gsd-workstreams` (need GSD) give each stream an isolated copy of the repo.
  - `devfleet` (ECC) runs each agent in its own worktree but needs an external server.
  - `standup` reconciles the state of several worktrees.
- `git-workflow-and-versioning` (installed) has a worktrees section, plus branching and commit practice.

### 8. Build (SOP: `subagent-driven-development` or `executing-plans`)

**`implement-spec` / `implement`** (mattpocock, installed)
- **Swap when:** the work comes from `/to-spec` and `/to-tickets`.
- **Prompt:** `/implement-spec <issue>`
- **You get:** the code for one issue or spec, built against its acceptance criteria.

**`/poteto-mode`** (pstack, installed)
- **Swap when:** you want the whole run in one strict style that delegates and verifies each step.
- **You get:** delegated tasks run by the `poteto-agent` subagent, with each result checked.

**`dispatching-parallel-agents`** (superpowers, installed)
- **What it does:** runs 2 or more independent tasks at the same time.
- **Use it when:** you want a faster run than `subagent-driven-development`, which works through tasks one by one.

**Inside any build:**
- **TDD:** pick one of `tdd` (mattpocock), `test-driven-development` (superpowers, agent-skills) or pstack's `tdd`.
- **Thin slices:** `incremental-implementation` keeps each change small enough to check.
- **Coding rules:** `karpathy-guidelines` and `ponytail` (installed) keep the code small and surgical.

**Catalogue only:**
- `orch-pipeline` (ECC) sizes the work and picks the phases itself. It has wrappers: `orch-add-feature`, `orch-change-feature`, `orch-refine-code` and `orch-build-mvp`.
- `do` (claude-mem) is an orchestrator that sends subagents to work through each phase.
- `gsd-execute-phase` and the `gsd-executor` agent need GSD.

**Partial fits:**
- `arena` and `swarm` (pstack, installed) have several agents compete on one task.
- `gan-style-harness` (ECC) loops a generator and an evaluator.
- `autonomous-loops` (ECC) runs long unattended.
- `game-loop` (awesome-gamedev-agent-skills, catalogue only) builds a playable game from a short idea and keeps playtesting it. Games only.

### 9. Prove it works (SOP: `verification-before-completion`)

**`principle-prove-it-works`** (pstack, installed)
- **What it does:** the same rule as the SOP skill (proof before claiming it works), written as a pstack principle.
- **Use it when:** you are on the pstack track.

**`webapp-testing`** (installed) and **`browser-testing-with-devtools`** (agent-skills, installed)
- **Swap or add when:** the change has a UI.
- **Prompt:** `test the search box in the browser with misspelled names`
- **You get:** real browser runs, through Playwright or Chrome DevTools, with screenshots and console output as evidence.

**For games** (catalogue only): `web-game-playtest` (awesome-gamedev-agent-skills) and `test-playable-web-games` (MengTo/Skills) play a browser game through real inputs and collect evidence. `godot-gdscript-headless-testing` runs Godot tests in CI.

**`iterate-until-verified`** (MengTo/Skills, catalogue only)
- **What it does:** loops with subagents or independent reviewers until the quality gates you state pass.
- **Use it when:** one proof check is not enough, for example search results must be judged against a reference list.

**`create-verification-skill`** (pstack, installed)
- **What it does:** writes a reusable verification skill for this project, so step 9 becomes one command.
- **Keep it current with:** `maintain-verification-skill`.

**Catalogue only:**
- `verification-loop` (ECC) checks build, types, lint, tests, security and the diff in one pass.
- `verify-and-stop` (caveman) verifies, then stops.
- `qa` (gstack) tests in a real browser and fixes what it finds. `qa-only` reports without fixing.
- The `gsd-verifier` agent checks from the goal backward that the phase did what it promised (needs GSD).
- `dogfood` (hermes-agent) does exploratory QA on a web app and reports bugs with evidence.
- `delivery-gate` is a Stop hook that blocks "done" without evidence.

### 10. Review (SOP: `/ponytail-review` or `requesting-code-review`)

**`code-review`** (mattpocock, installed)
- **Swap when:** you have a spec and want to check the code follows it.
- **Prompt:** `review the changes since main`
- **You get:** two sub-agents running in parallel, one checking the repo's coding standards and one checking fidelity to the spec, with their findings merged.
- **Differs:** it is the only one that checks against the spec.

**`code-review-and-quality`** (agent-skills, installed)
- **What it does:** reviews on five axes (correctness, readability, architecture, security, performance).
- **Approval bar:** approve a change if it improves the code's health, even if it isn't perfect.

**`blast-radius`** (pstack, installed)
- **Add when:** the diff is small but you don't trust it yet.
- **You get:** what the change breaks somewhere else, not just a list of callers.
- **Variant:** `review-delta` (code-review-graph) does the same from a knowledge graph.

**`interrogate`** (pstack, installed) is an adversarial review that needs proof for each finding.

**`agent-cast`** (khazix, installed) has another model, such as Codex or Gemini, review the diff. Use it for a second opinion from a different model family; it needs those CLIs installed.

**Catalogue only:**
- `review` (gstack) is a pre-landing review with optional specialist agents.
- The ECC `code-reviewer` agent requires proof for HIGH findings and accepts a review with zero findings.
- The `gsd-code-reviewer` agent writes REVIEW.md, and `gsd-code-fixer` applies the fixes (need GSD).
- `pr-report` (Paperclip) is a maintainer-grade review of a PR.

**Single-axis add-ons:**
- **Security:** `security-and-hardening` (installed), `security-auditor` (installed agent), `security-audit` (Cloudflare), or the built-in `/security-review`.
- **Other single axes (ECC):** `silent-failure-hunter`, `pr-test-analyzer` and `type-design-analyzer`.

**After review:** `receiving-code-review` (installed) checks the feedback before you act on it.

### 11. Finish (SOP: `finishing-a-development-branch`)

**`pr`** (mattpocock, installed)
- **Add when:** you choose "push and open a PR".
- **You get:** a PR body with a diagram or diff sketch, before/after evidence, whether the change can be undone, and its blast radius.

**`git-workflow-and-versioning`** (agent-skills, installed)
- **Use it for:** commit messages, splitting messy work into clean commits, version bumps and changelogs.

**`handoff`** (mattpocock, installed) writes a note so a fresh session can carry on.

**`retro`** (mattpocock, installed) runs a retrospective that improves the agent's set-up for next time.

**`neat-freak`** (khazix, installed) brings the docs, CLAUDE.md/AGENTS.md and agent memory in line with the code after the work, and clears temp files.

**Catalogue only:**
- `gstack-ship` runs tests, review, the version bump and the PR in one go. Follow it with `land-and-deploy` and `canary` to merge, deploy and watch production.
- `prcheckloop` (Paperclip) loops until every PR check is green. `check-pr` also deals with review comments.
- `babysit` (claude-mem) stays with the PR until it is clean.
- `workflow-ship-change` (MengTo/Skills) is its author's ship routine. It pushes to main and publishes live, so read it before using it.
- For games, `ship-web-games` (MengTo/Skills), `itch-publish` and `steam-publish` (awesome-gamedev-agent-skills) publish a release.

**Also installed:** `shipping-and-launch` (agent-skills) is a pre-launch checklist with a staged rollout.

---

## When things go wrong (SOP: `systematic-debugging`)

| Symptom | SOP pick | Alternative |
|---|---|---|
| Hard bug or failing test | `systematic-debugging` | `diagnosing-bugs` (installed): build a loop that goes red, minimise, form hypotheses, instrument |
| Build, test or runtime failure that needs triage | `systematic-debugging` | `debugging-and-error-recovery` (installed): stop the line, reproduce, localise, reduce, fix, guard |
| Two or more fixes on one assumption keep failing | `principle-attack-the-premise` | `principle-fix-root-causes` (installed); `investigate-first` (caveman) |
| A long bug hunt across sessions | — | `gsd-debugger` agent: scientific method with saved debug sessions (needs GSD) |
| Build errors only | — | ECC `build-error-resolver` agent: minimal-change fixes |
| Failing Playwright tests | — | `playwright-test-healer` agent (Playwright) |
| The agent itself loops or drifts | — | `agent-introspection-debugging` (ECC) |
| You need a real debugger on a Python or Node process, or an API repro | — | `python-debugpy`, `node-inspect-debugger`, `rest-graphql-debug` (hermes-agent) |

---

## Whole-flow alternatives

These replace several steps at once. Mixing families mid-run usually clashes, because each expects its own files (GSD's `.planning/`, BMAD's `_bmad/`, mattpocock's issue tracker).

1. **Installed swap-ins:** `interview-me` → `domain-modeling` → `interrogate` → `/sharpen` → `to-spec` → `planning-and-task-breakdown` → `using-git-worktrees` → `implement-spec` + `tdd` → `principle-prove-it-works` → `code-review` → `pr`.
2. **Issue tracker (mattpocock, installed):** `grilling` → `to-spec` → `to-tickets` → `implement-spec` → `code-review` → `pr`.
3. **pstack strict style (installed):** `/in-your-own-words` → `/reframe` → `/sharpen` → `/poteto-mode` → `blast-radius`.
4. **gstack (catalogue only):** `office-hours` → `plan-ceo-review` → `plan-eng-review` → build → `qa` → `review` → `gstack-ship` → `land-and-deploy` → `canary`.
5. **GSD (catalogue only, needs set-up):** `gsd-discuss-phase` → `gsd-spec-phase` → `gsd-plan-phase` → `gsd-execute-phase` → `gsd-verify-work` → `gsd-code-review` → `gsd-ship`.
6. **ECC orch (catalogue only):** `orch-pipeline`, which picks its own phases by size.

## House rules (same as the SOP)

1. No build without a written plan, whichever skill writes it.
2. No "done" without fresh evidence, whichever skill gathers it.
3. Swap one step at a time, so you can tell whether the alternative helped.
