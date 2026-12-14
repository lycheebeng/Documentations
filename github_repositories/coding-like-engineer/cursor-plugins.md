# cursor/plugins

[https://github.com/cursor/plugins](https://github.com/cursor/plugins) · list: [Coding like an engineer](README.md) · captured 2026-12-13

This note covers only **pstack** and what is built on it (the `dyl-stack` plugin and the Benny automation pack). The rest of the repo is Cursor's plugin marketplace: `cursor-team-kit`, `thermos`, Grok voice, the Cursor SDK and about 200 third-party integrations.

## What it is for

pstack is poteto's set of engineering skills, written for Cursor and also installable in Claude Code. Its stated goal is to write less code of higher quality: one entry skill, `/poteto-mode`, matches your task to one of 22 playbooks (bug fix, perf, feature, refactor, overnight run, shipping and more). It then calls the other skills as the steps need them. Twenty-four `principle-*` skills hold one rule each, and two subagents do delegated work. `dyl-stack` (by Dylan Gattey) is a personal style layered on top of pstack.

**Use it when:** you want rigorous, verified agent work: root-cause bug fixes, measured perf work, adversarial review, parallel attempts, or long unattended runs you can audit afterwards.

**Install in Claude Code:**

```bash
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

Commands get a prefix there (`/pstack:poteto-mode`), and auto-update is off for third-party marketplaces (`claude plugin update pstack@cursor-plugins` updates once). Claude Code installs a generated copy from `harness/pstack/claude-code/`, and the [Claude Code adapter](https://github.com/cursor/plugins/blob/HEAD/pstack/docs/harness/claude-code.md) maps the Cursor names. Steps that need a Cursor-only feature (Bugbot, automations) are skipped. Start with `/setup-pstack` (choose models and reasoning budget), then use `/poteto-mode` for any task that needs rigor. The [pstack guide](https://github.com/cursor/plugins/tree/HEAD/pstack/docs/guide) has 10 chapters, from setup through overnight runs to recipes.

## How it works

```mermaid
flowchart LR
  U["Your task"] --> PM["/poteto-mode"]
  PM --> PB["22 playbooks"]
  PB --> SK["Situational skills: how, why, architect, arena, swarm, interrogate, tdd, unslop..."]
  PM --> PR["24 principles index"]
  PM --> AG["poteto-agent delegates"]
  SK --> CS["comment-sicko via /no-comments"]
  PB --> OP["opening a PR (end of every playbook)"]
  SP["/setup-pstack"] -.models per role.-> PM
  DY["dyl-stack: /dyl-mode"] --> PM
  BN["Benny automations: Slack triage, repro, fix"] -.uses.-> SK
```

## poteto-mode playbooks (22)

| Playbook | For |
|---|---|
| [investigation](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/investigation.md) | A read-only question: how does X work, why was Y built this way. |
| [bug fix](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/bug-fix.md) | Reproduce a defect, root-cause it, fix with runtime evidence. |
| [perf](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/perf-issue.md) | Trace a measured slowness and improve it against a baseline. |
| [hillclimb](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/hillclimb.md) | Improve one metric toward a target: hypotheses, before/after measurement, one commit per accepted win. |
| [runtime forensics](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) | Diagnose a live symptom (leak, idle CPU spin, glitch) from instrumentation. |
| [trace forensics](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/trace-forensics.md) | Diagnose a captured profile (cpuprofile, trace, spindump, heap snapshot). |
| [feature](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/feature.md) | New or changed behavior, built from a named data shape. |
| [refactoring](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/refactoring.md) | A behavior-preserving change to structure. |
| [prototype](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/prototype.md) | A throwaway sketch to settle a design or empirical question cheaply. |
| [visual parity](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/visual-parity.md) | Pixel-exact UI match between two implementations. |
| [authoring a skill](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) | Writing or editing a SKILL.md. |
| [eval](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/eval.md) | Test, blinded, how a skill or prompt change affects agent behavior. |
| [babysit](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/babysit.md) | Drive a PR or stack to merge-ready: conflicts, review threads, CI. |
| [shipping](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/shipping.md) | Verify a green stack independently, then land it bottom-up. |
| [autonomous run](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/autonomous-run.md) | Drive a long task to completion without stopping. |
| [autopilot-full](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/autopilot-full.md) | Run independent PRs to merged, one owner per PR, each head verified by a swarm. |
| [autopilot-stack](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) | autopilot-full without the merge: build and verify PRs for you to land. |
| [session pickup](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/session-pickup.md) | Resume or take over a prior agent's in-flight work. |
| [pause safely](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/pause-safely.md) | Suspend work cleanly so it can be resumed. |
| [multi-phase plan](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) | Work that spans phases or stacked PRs. |
| [worktree cleanup](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) | Prune merged or abandoned worktrees and stale iOS simulators, safety-gated. |
| [opening a PR](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) | Open a PR from small ordered commits with a briefing-style body; ends every other playbook. |

## Skills (71)

63 in pstack, 3 in the Benny automation pack, 5 in dyl-stack. Descriptions come from each SKILL.md frontmatter and the pstack README. The Claude Code copy under `harness/pstack/claude-code/` is not counted.

### pstack: entry and setup

| Skill | What it does / when to use |
|---|---|
| [`poteto-mode`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-mode/SKILL.md) | The entry point for any non-trivial task: picks a playbook, opens a todo list from its steps, routes to the other skills, writes unslopped replies. |
| [`poteto-help`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/poteto-help/SKILL.md) | Guides you through setup and picking the skill, playbook or principle for a task; hands back a prompt to type. |
| [`setup-pstack`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/setup-pstack/SKILL.md) | Detects your models and writes an always-applied rule choosing the model and reasoning budget per role. |
| [`automate-me`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/automate-me/SKILL.md) | Drafts your own `<name>-mode` skill from how you actually work, optionally mining recent transcripts. |

### pstack: understand and frame

| Skill | What it does / when to use |
|---|---|
| [`how`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/how/SKILL.md) | Walkthrough of how a subsystem works; placement, ownership and layering questions. |
| [`why`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/why/SKILL.md) | Why something was built this way, answered from commits and PR discussions, with citations and marked inferences. |
| [`teach`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/teach/SKILL.md) | Runs `how` + `why` and weaves one plain explanation, diagram by diagram. |
| [`recall`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/recall/SKILL.md) | Rebuilds your recent working context from chat history and the shared record as a current-state brief. |
| [`in-your-own-words`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/in-your-own-words/SKILL.md) | Plays back your goal and the problem before work starts. |
| [`sharpen`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/sharpen/SKILL.md) | Makes a task deeper, not bigger, and rewrites the prompt; does not do the task. |
| [`reframe`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/reframe/SKILL.md) | Gives you the expert terms for what you are building, borrows terms from neighboring fields, rewrites your description. |
| [`ketchup`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/ketchup/SKILL.md) | Catches you up on what changed in the chat since your last message, listing every decision waiting on you. |
| [`ketchup-video`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/ketchup-video/SKILL.md) | The same catch-up as a short subtitled slide video. |
| [`bro`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/bro/SKILL.md) | Restates the last message in plain language, no jargon. |

### pstack: design and build

| Skill | What it does / when to use |
|---|---|
| [`architect`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/architect/SKILL.md) | Sketch types, signatures and module structure before code, then stay in the loop while it fills in. |
| [`arena`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/arena/SKILL.md) | N parallel candidates at the same task; pick a base and graft in the best parts of the others. |
| [`swarm`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/swarm/SKILL.md) | Fan out N parallel workers over different slices, return one report. |
| [`figure-it-out`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/figure-it-out/SKILL.md) | Designs an auditable playbook when no bundled one fits (large migration, work reviewed after you step away). |
| [`show-me-your-work`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/show-me-your-work/SKILL.md) | Keeps a TSV decision trail (what, why, evidence, result) for long or unattended runs. |
| [`tdd`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/tdd/SKILL.md) | Failing test first, then the fix; only when asked or when a cheap local test path exists. |
| [`typescript-best-practices`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/typescript-best-practices/SKILL.md) | Applies when reading or editing `.ts`/`.tsx`; grounds type-system discipline in syntax. |
| [`make-bot-ui`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/make-bot-ui/SKILL.md) | A page or dashboard whose buttons wake a Grok Bot over a webhook, with the sender-key handoff and Tailscale. |

### pstack: verify and review

| Skill | What it does / when to use |
|---|---|
| [`interrogate`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/interrogate/SKILL.md) | Adversarial multi-model review; only findings proven by a run survive. |
| [`blast-radius`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/blast-radius/SKILL.md) | What a change could break beyond the diff, with the key safety fact proven by running code. |
| [`benchmark-checklist`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/benchmark-checklist/SKILL.md) | Vets a perf number (limiter, tuning, errors, repeatability, relevance) before you report or act on it. |
| [`create-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/create-verification-skill/SKILL.md) | Generates a project-local skill that drives your app like a user does, with a feature map. |
| [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/maintain-verification-skill/SKILL.md) | Keeps that verify skill and feature map honest: source readers plus one live pass, at most one PR. |
| [`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/create-formal-verification-skill/SKILL.md) | Formally verifies the riskiest code (races, retries, state machines, parsers) and generates a skill to recheck it. |
| [`maintain-formal-verification-skill`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/maintain-formal-verification-skill/SKILL.md) | After code changes, updates the model or properties, reruns, and says whether each failure is drift or a real bug. |
| [`statechart`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/statechart/SKILL.md) | Checks a TLA+ model or Lean 4 proof and draws it as Mermaid, with shortest bug paths and proof gaps. |

### pstack: clean up writing and code

| Skill | What it does / when to use |
|---|---|
| [`unslop`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/unslop/SKILL.md) | Cuts AI tells from any writing. |
| [`technical-writing`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/technical-writing/SKILL.md) | Layered doc standard (Diátaxis, Google developer style, STE, Global English) for docs, RFCs, PR and commit messages. |
| [`no-comments`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/no-comments/SKILL.md) | Spawns Comment Sicko, fixes accepted findings, offers encodings for claimed constraints. |
| [`no-prose`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/no-prose/SKILL.md) | Replaces enforceable agent-facing prose with code, types, lints and tests; prunes the rest by blinded ablation. |

### pstack: learn from mistakes

| Skill | What it does / when to use |
|---|---|
| [`correct`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/correct/SKILL.md) | Finds mistakes agents keep repeating and makes each impossible: architecture, then types, lint, tests, docs last. |
| [`reflect`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/reflect/SKILL.md) | Mines the transcript for durable learnings and turns each into an edit on an existing skill. |

### pstack: principles (24)

`poteto-mode` indexes these inline; each file holds one rule so other skills can cite it by name.

| Principle | Group | Rule |
|---|---|---|
| [`laziness-protocol`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-laziness-protocol/SKILL.md) | core | Bias toward deletion and the smallest change that solves the problem. |
| [`foundational-thinking`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-foundational-thinking/SKILL.md) | core | Get core types and data structures right first so downstream code becomes obvious. |
| [`redesign-from-first-principles`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-redesign-from-first-principles/SKILL.md) | core | Redesign as if a new requirement had been assumed from day one, instead of bolting it on. |
| [`attack-the-premise`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-attack-the-premise/SKILL.md) | core | When two fixes sharing one premise fail the same gate, test the premise before writing another fix. |
| [`subtract-before-you-add`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-subtract-before-you-add/SKILL.md) | core | Remove dead code, redundant validators and stubs first, then build on the simpler base. |
| [`minimize-reader-load`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-minimize-reader-load/SKILL.md) | core | Count layers and hidden state a reader must track; collapse one-caller wrappers, shrink mutable scope. |
| [`outcome-oriented-execution`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-outcome-oriented-execution/SKILL.md) | core | In planned rewrites, converge on the target; no throwaway compatibility code between phases. |
| [`experience-first`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-experience-first/SKILL.md) | core | User delight over implementation convenience; fewer polished features over more rough ones. |
| [`exhaust-the-design-space`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-exhaust-the-design-space/SKILL.md) | core | For a novel UI or architecture decision, build 2-3 competing prototypes and compare. |
| [`build-the-lever`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-build-the-lever/SKILL.md) | core | Build the tool (codemod, script, generator, skill) that does or proves the work, instead of working by hand. |
| [`model-the-domain`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-model-the-domain/SKILL.md) | architecture | Encode the domain in a structure instead of scattered conditionals. |
| [`boundary-discipline`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-boundary-discipline/SKILL.md) | architecture | Guards at system boundaries (CLI, config, network, APIs); trust internal types, keep logic pure. |
| [`type-system-discipline`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-type-system-discipline/SKILL.md) | architecture | Make illegal states unrepresentable, brand primitives, parse at boundaries, exhaust variants. |
| [`make-operations-idempotent`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-make-operations-idempotent/SKILL.md) | architecture | Converge to the same end state regardless of partial prior runs. |
| [`migrate-callers-then-delete-legacy-apis`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | architecture | Migrate callers and delete the old API in the same wave; no compatibility layers. |
| [`separate-before-serializing-shared-state`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) | architecture | Remove sharing between concurrent writers first; serialize only when one writer is a real invariant. |
| [`prove-it-works`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-prove-it-works/SKILL.md) | verification | Before declaring done, check the real artifact, not a proxy or "it compiles". |
| [`fix-root-causes`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-fix-root-causes/SKILL.md) | verification | Trace each symptom to the first place the system went wrong and fix it there. |
| [`sequence-verifiable-units`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-sequence-verifiable-units/SKILL.md) | verification | Small units that each end in a verifiable state, checked before the next. |
| [`test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) | verification | Assert what users can observe, so tests survive internal changes. |
| [`explain-the-number`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-explain-the-number/SKILL.md) | verification | Before trusting a measured number, find what limits it and that it measured the right work. |
| [`guard-the-context-window`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-guard-the-context-window/SKILL.md) | delegation | Route bulk to subagents; keep summaries, not raw payloads, in the main thread. |
| [`never-block-on-the-human`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-never-block-on-the-human/SKILL.md) | delegation | Proceed on reversible work and let the human correct afterwards; confirm only irreversible actions. |
| [`encode-lessons-in-structure`](https://github.com/cursor/plugins/blob/HEAD/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) | meta | A rule repeated twice becomes a lint, flag, runtime check or script, not more text. |

### Benny automation pack (3, Cursor-only)

Dormant by default; setup copies it into a repo's `.cursor/automations/benny/` (see [`FOR_AGENTS.md`](https://github.com/cursor/plugins/blob/HEAD/pstack/automations/benny/FOR_AGENTS.md)). These are not slash commands.

| Skill | What it does / when to use |
|---|---|
| [`setup-benny`](https://github.com/cursor/plugins/blob/HEAD/pstack/automations/benny/skills/setup-benny/SKILL.md) | Configure Benny's Slack, tracker, repo, routing, model and budget settings. |
| [`triage-issue-reports`](https://github.com/cursor/plugins/blob/HEAD/pstack/automations/benny/skills/triage-issue-reports/SKILL.md) | Triage Slack bug reports: one verdict per thread, evidence review, tracker dedupe, fail-closed tickets. |
| [`reproduce-and-fix-issues`](https://github.com/cursor/plugins/blob/HEAD/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md) | Reproduce triaged bugs through an app-control adapter and open a draft PR only with before/after proof. |

### dyl-stack (5, built on pstack)

| Skill | What it does / when to use |
|---|---|
| [`dyl-mode`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/dyl-mode/SKILL.md) | Dylan's style on top of `poteto-mode`: concise verified delivery, root causes, The Algorithm before design, live UI proof, hard merge gates. |
| [`dyl-review`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/dyl-review/SKILL.md) | Paste-ready PR review: up to 7 asks and one green/yellow/red call; "deep" adds thermos and Bugbot. Never posts. |
| [`dyl-ready-pr`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/dyl-ready-pr/SKILL.md) | Get a PR merge-ready: deep `/dyl-review` until green, mark ready, resolve conflicts, babysit CI and comments. |
| [`principle-the-algorithm`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/principle-the-algorithm/SKILL.md) | Before designing: question the requirement, delete, optimize, accelerate, automate, in that order. |
| [`build-figma`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/skills/build-figma/SKILL.md) | Figma frame to production UI via Figma MCP, mapped to the repo's design system, checked by a visual judge. |

## Agents (3)

| Agent | What it does / when to use |
|---|---|
| [`poteto-agent`](https://github.com/cursor/plugins/blob/HEAD/pstack/agents/poteto-agent.md) | Delegate for code-writing and helper tasks spawned during a `/poteto-mode` run; reads `poteto-mode` in full first. Not the runner of the playbook itself. |
| [`comment-sicko`](https://github.com/cursor/plugins/blob/HEAD/pstack/agents/comment-sicko.md) | Read-only comment reviewer that favours deleting comments and flags workaround code; usually called through `/no-comments`. |
| [`dyl-agent`](https://github.com/cursor/plugins/blob/HEAD/dyl-stack/agents/dyl-agent.md) | dyl-stack's routing target for `/dyl-mode`; reads `dyl-mode`, then `poteto-mode`. |

## Not shipped in pstack

`poteto-mode` also refers to `deslop`, `control-cli` and `control-ui`, which ship in the `cursor-team-kit` plugin of the same repo; install it alongside pstack for the full set.
