# Batch 9: GitHub star-list notes digest (AI 101)

Scope: every .md under `notes/github_repositories/` (README, sync-report, 6 folders). Notes are auto-generated catalogues (What it is for / How it works / Skills / Agents / Slash commands), so claims are "this repo ships skill X that does Y", not evidence it works. Detail level: coding-like-engineer/ and save-tokens/ read closely; ECC's ~330 skills skimmed with niche domains filtered; the other four folders read at gist level. In citations, `§` names the note's own heading; bare file names are relative to `notes/github_repositories/<folder>/` of the repo named in the bullet.

## Sources

### Top level
- `notes/github_repositories/README.md`: "When to use what" routing table across all lists, plus the folder lists. L1 L2 L3 L4 L5 L7 UI
- `notes/github_repositories/sync-report.md`: one-line log, 2026-12-09 sync added 8 ai-learning repos. no lesson

### coding-like-engineer/
- `coding-like-engineer/README.md`: list index of the repos below. L1
- `coding-like-engineer/agent-skills.md`: addyosmani/agent-skills, 26 skills / 10 commands / 5 agents covering idea -> spec -> plan -> build -> test -> review -> ship. L1 L2 L3 L4 L5 L6 L7 L8 L10
- `coding-like-engineer/superpowers.md`: obra/superpowers, 15 skills for brainstorm -> worktree -> plan -> subagent build -> TDD -> review -> verify -> finish. L1 L2 L3 L4 L5 L6 L7
- `coding-like-engineer/mattpocock-skills.md`: mattpocock/skills, 40 skills incl. grill-me, to-spec, to-tickets, tdd, code-review, git-guardrails, handoff. L1 L2 L3 L4 L7 L10
- `coding-like-engineer/ECC.md`: affaan-m/ECC, ~330 skills / 77 agents / 115 commands (harness; pick pieces). L1 L3 L4 L5 L6 L7 L9
- `coding-like-engineer/andrej-karpathy-skills.md`: one skill, karpathy-guidelines (assumptions, simplicity, surgical edits, verifiable goals). L1 L5 L10
- `coding-like-engineer/ponytail.md`: DietrichGebert/ponytail, 6 skills enforcing the smallest change, with a shortcut debt ledger. L1 L5 L7 L10
- `coding-like-engineer/first-principles-skill.md`: /first-principles with Phase 0 "Delete First". L2 L10
- `coding-like-engineer/napkin.md`: per-repo `.claude/napkin.md` mistake runbook read every session. L1 L10
- `coding-like-engineer/code-review-graph.md`: tree-sitter -> SQLite graph over MCP for blast-radius review and fewer tokens. L5 L7
- `coding-like-engineer/security-audit-skill.md`: Cloudflare six-phase audit with hunter agents and a disprover. L6 L7
- `coding-like-engineer/paperclip.md`: org-chart orchestration of agent teams, with verification and eval skills. L5 L6 L9
- `coding-like-engineer/astryx.md`: meta/astryx, React 19 + StyleX component library plus CLI the agent drives. UI
- `coding-like-engineer/anthropics-skills.md`: Anthropic's 20 example skills (skill-creator, mcp-builder, webapp-testing). L1 L9 UI

### save-tokens/
- `save-tokens/README.md`: list index. L5
- `save-tokens/BMAD-METHOD.md`: 32 skills / 7 persona agents; process sized to the work; eval of skills vs bare model. L2 L3 L5 L7 L9
- `save-tokens/gsd-core.md`: 72 skills / 36 agents; Discuss -> Plan -> Execute -> Verify -> Ship in fresh-context subagents. L2 L3 L5 L6 L7 L8 L9 UI
- `save-tokens/gstack.md`: 66 slash-command skills; office-hours -> plan reviews -> /review -> /qa -> /ship -> /canary. L2 L3 L5 L6 L7 L8 L9 UI
- `save-tokens/claude-mem.md`: 36 skills; hook-captured memory, handoff, make-plan + do. L1 L5 L10
- `save-tokens/caveman.md`: 22 skills / 3 agents; terse output, memory-file compression, cavecrew subagents. L1 L5
- `save-tokens/headroom.md`: compress() for tool output / logs, 21-57% input cut. L5
- `save-tokens/nanochat.md`: small LLM training repo (single `--depth` dial); learning project. LA

### ai-learning/
- `ai-learning/README.md`: list index of 8 learning repos. LA
- `ai-learning/ai-agent-book.md`: Chinese agent-design book with 22 checklist skills (loop-engineering, kv-cache-design, agent-evaluation...). L0 L5 L9 LA
- `ai-learning/ai-coding-crash-course.md`: Matt Pocock's course exercise repo (sessions, context, subagents, grill-me, handoff, spec-to-tickets). L0 L1 L2 L3
- `ai-learning/ai-engineering-from-scratch.md`: 542-lesson course; skills make the agent a tutor (find-your-level, learn, check-understanding). L10 LA
- `ai-learning/agent_skills.md`: Jane Street's socratic-tutor skill. L10
- `ai-learning/awesome-agentic-ai-zh.md`: trilingual agentic-AI learning map; Track A (CLI agents) / Track B (build agents). LA
- `ai-learning/GenAI_Agents.md`: 64 agent-technique notebooks, no skills. LA
- `ai-learning/AI-For-Beginners.md`: Microsoft 12-week beginner AI curriculum. LA
- `ai-learning/system-design-primer.md`: system-design study resource and Anki decks. LA

### research-and-understanding/
- `research-and-understanding/README.md`: list index. L0
- `research-and-understanding/Understand-Anything.md`: 9 skills / 12 agents building a codebase knowledge graph, tours, diff explainer, onboarding. L0 L7 L10
- `research-and-understanding/graphify.md`: codebase knowledge graph in `graphify-out/`, queried first. L0 L5
- `research-and-understanding/rea.md`: reverse-engineering MCP server with Evidence semantics. out of scope
- `research-and-understanding/reanimate.md`: clone an animation frame by frame, then film the copy and diff. L6 UI
- `research-and-understanding/Game-Anything.md`: 35 ga-* skills for domain-true browser games; fresh-session art review, blind playtest. L6 L9
- `research-and-understanding/last30days-skill.md`: /last30days recency research ranked by engagement. L2
- `research-and-understanding/ui-skills.md`: registry for UI skills (`npx ui-skills`). UI
- `research-and-understanding/Agent-Reach.md`, `Scrapling.md`, `video-to-subtitle-summary-skill.md`, `yt-dlp.md`, `career-ops.md`, `Handy.md`: platform reading, scraping, video text, downloads, job search, dictation. out of scope

### uiux-diagram-design/
- `uiux-diagram-design/README.md`: list index. UI
- `uiux-diagram-design/playwright.md`: Playwright with planner / generator / healer agents, playwright-cli, trace. L4 L6 L8
- `uiux-diagram-design/impeccable.md`: design verbs (polish, critique, audit) plus finish and motion reviewer agents. UI L7
- `uiux-diagram-design/hallmark.md`: anti-slop design skill, themes from a catalog, redesign/audit modes. UI
- `uiux-diagram-design/taste-skill.md`: design-taste-frontend anti-slop skill. UI
- `uiux-diagram-design/unslop.md`: finds AI-slop first, then fixes in place. UI
- `uiux-diagram-design/ui-ux-pro-max-skill.md`: searchable design-intelligence DB, /design-plan, /design-review. UI L7
- `uiux-diagram-design/magic-mcp.md`: 21st MCP, 10,000+ shadcn components. UI
- `uiux-diagram-design/awesome-design-md.md`: 134 DESIGN.md files of known sites. UI
- `uiux-diagram-design/archify.md`: explorable HTML diagrams, PR walkthroughs, test-value, simplify-codebase. L4 L7 UI
- `uiux-diagram-design/diagram-design.md`: 54 diagram types as HTML + SVG. UI
- `uiux-diagram-design/hairline.md`: 33 interactive isometric line figures. UI
- `uiux-diagram-design/ppt-master.md`: editable PPTX from documents. out of scope

### writing-videoediting/
- `writing-videoediting/README.md`: list index. out of scope
- `writing-videoediting/anthropics-skills.md`: second copy of the Anthropic skills note (installed). L1 L9
- `writing-videoediting/i-have-adhd.md`: output-style skill, next action first. L10
- `writing-videoediting/humanizer.md`, `hyperframes.md`, `OpenMontage.md`, `marketingskills.md`, `ai-job-search.md`, `VideoCode.md`: prose rewriting, video production, marketing, job search, video-channel sample code. out of scope

## Findings by lesson

### L0 How agents work
- Context is a budgeted resource with a stable prefix: `kv-cache-design` states a prefix-stability principle, three rules and five context-management patterns that break the cache. (notes/github_repositories/ai-learning/ai-agent-book.md § Skills (22))
- Long runs rot: gsd-core runs each phase in fresh-context subagents (about 200k each) explicitly to avoid "context rot". (notes/github_repositories/save-tokens/gsd-core.md § What it is for)
- Agents drift or loop: `agent-state-bar` injects a state bar as the last user message (goal, TODOs, tool-call count). (notes/github_repositories/ai-learning/ai-agent-book.md § Skills (22))
- Tool-heavy contexts: `tool-discovery` uses a `discover_tools` meta-tool and progressive disclosure instead of loading every tool schema; `context-engineering` covers a "static prefix + trajectory" layout and on-demand skill loading. (notes/github_repositories/ai-learning/ai-agent-book.md § Skills (22))
- The Crash Course syllabus is a ready L0/L1 outline: sessions, context, permissions, subagents, skills such as `grill-me` and `handoff`, AGENTS.md/CLAUDE.md steering, spec-to-tickets. (notes/github_repositories/ai-learning/ai-coding-crash-course.md § What it is for)
- Codebase graphs as a map for the agent: `understand` plus `tour-builder` agent (5-15 pedagogical steps); graphify writes `graphify-out/` and says questions should be treated as a graphify query first. (notes/github_repositories/research-and-understanding/Understand-Anything.md § Agents (12); notes/github_repositories/research-and-understanding/graphify.md § Skills (1))

### L1 Workshop setup (CLAUDE.md/rules, skills, hooks, subagents, memory)
- Meta-skills route the rest: `using-agent-skills` (agent-skills) and `using-superpowers`, which forces a skill check before ANY response. (notes/github_repositories/coding-like-engineer/agent-skills.md § Skills (26); notes/github_repositories/coding-like-engineer/superpowers.md § Skills (15))
- Rules as CLAUDE.md: karpathy-guidelines (surface assumptions, simplest solution, surgical changes, verifiable success criteria) also ships as a CLAUDE.md. (notes/github_repositories/coding-like-engineer/andrej-karpathy-skills.md § What it is for)
- Hooks as guardrails: mattpocock `git-guardrails-claude-code` blocks push and `reset --hard`; `setup-pre-commit` adds Husky + lint-staged. (notes/github_repositories/coding-like-engineer/mattpocock-skills.md § Skills (40))
- ECC gates: `gateguard` (PreToolUse fact-forcing gate), `delivery-gate` (Stop hook blocks until checks pass, detects rationalization), `safety-guard` (Careful mode), `hookify` (hooks from markdown rules). (notes/github_repositories/coding-like-engineer/ECC.md § Skills (330))
- gstack `/careful`, `/freeze` (restrict edits to one directory), `/guard`. (notes/github_repositories/save-tokens/gstack.md § Slash commands)
- Install selectively: ECC `agent-sort` splits DAILY vs LIBRARY buckets; the README routes by task instead of installing everything. (ECC.md § Skills (330); notes/github_repositories/README.md § When to use what)
- File-based memory: napkin keeps `.claude/napkin.md` per repo, read at every session start, logs mistakes and corrections, curated into priority-sorted categories, top 10 items each. (notes/github_repositories/coding-like-engineer/napkin.md § How it works)
- BMAD `bmad-project-context` writes an AGENTS.md block that records pitfalls. (notes/github_repositories/save-tokens/BMAD-METHOD.md § Skills (32))
- Automatic memory: claude-mem hooks capture observations, compress and store them in a local DB, inject into future sessions; `mem-search`, `timeline-report`. (notes/github_repositories/save-tokens/claude-mem.md § How it works)
- Memory file diet: `caveman-compress` shrinks CLAUDE.md-type files and keeps a backup. (notes/github_repositories/save-tokens/caveman.md § Skills (22))
- Subagents as roles: BMAD personas Mary (analyst), John (PM), Winston (architect), Sally (UX), Sofia (PO), Amelia (dev). (BMAD-METHOD.md § Agents (7))
- Writing skills: `skill-creator` (create, eval, benchmark), superpowers `writing-skills`, mattpocock `writing-for-agents`, gstack `write-skill`. (notes/github_repositories/coding-like-engineer/anthropics-skills.md § Skills (20); superpowers.md § Skills (15); mattpocock-skills.md § Skills (40))
- Skill packs can be tested: gstack benchmarks against the bare model and drops skills that lose; ECC has `skill-comply`, `skill-stocktake`. (gstack.md § What it is for; ECC.md § Skills (330))

### L2 Idea to spec
- Interview until clear: agent-skills `interview-me` asks one question at a time until about 95% confidence; mattpocock `grill-me` / `grilling` / `grill-with-docs`; superpowers `brainstorming`. (agent-skills.md § Skills (26); mattpocock-skills.md § Skills (40); superpowers.md § Skills (15))
- Idea to spec: `/spec` runs `spec-driven-development` after `idea-refine`; mattpocock `to-spec`. (agent-skills.md § Slash commands (10); mattpocock-skills.md § Skills (40))
- Ambiguity as a number: `gsd-spec-phase` scores ambiguity then writes SPEC.md. (gsd-core.md § Skills (72))
- Pre-build challenge: gstack `/office-hours` then `/plan-ceo-review`; its `spec` skill has 5 phases. (gstack.md § Slash commands)
- Should it exist at all: first-principles Phase 0 "Delete First", then Problem Essence -> Challenge Assumptions -> Ground Truths -> Reason Upward -> Validate, triggered by `/first-principles`. (notes/github_repositories/coding-like-engineer/first-principles-skill.md § How it works)
- Shared language: mattpocock `domain-modeling` keeps GLOSSARY.md and ADRs. (mattpocock-skills.md § Skills (40))
- Research first: ECC `search-first`, `spec-miner`, `product-lens`; BMAD `bmad-deep-recon`, `bmad-forge-idea`. (ECC.md § Skills (330); BMAD-METHOD.md § Skills (32))
- Cheap experiments: mattpocock `prototype` (throwaway to answer a design question); gsd `gsd-sketch` / `gsd-spike`. (mattpocock-skills.md; gsd-core.md)
- Fresh-data research: `/last30days` ranks last-30-day findings by votes and engagement. (notes/github_repositories/research-and-understanding/last30days-skill.md § Skills (1))

### L3 Planning
- `/plan` runs `planning-and-task-breakdown`; superpowers `writing-plans`. (agent-skills.md § Slash commands (10); superpowers.md § Skills (15))
- Isolate first: superpowers `using-git-worktrees` sits between brainstorming and writing-plans. (superpowers.md § How it works)
- Tracer-bullet tickets with blocking edges: mattpocock `to-tickets`; huge work gets `wayfinder`, a decision-ticket map. (mattpocock-skills.md § Skills (40))
- Plan checked backward from the goal: `gsd-plan-phase` runs researcher, planner, plan-checker (goal-backward analysis); `gsd-mvp-phase` does vertical slice (SPIDR); `gsd-plan-review-convergence` does cross-AI review. (gsd-core.md § Skills (72))
- Parallel plan reviews: gstack `/plan-ceo-review`, `/plan-eng-review`, `/plan-design-review`, `/plan-devex-review`; `/autoplan` runs all. (gstack.md § Slash commands)
- One-PR-sized steps: ECC `blueprint`; `ralphinho-rfc-pipeline` turns an RFC into a DAG; `plan-canvas`, `plan-orchestrate`. (ECC.md § Skills (330))
- Plan then subagents: claude-mem `make-plan` + `do`; paperclip `paperclip-converting-plans-to-tasks`, `task-planning`. (claude-mem.md § Skills (36); notes/github_repositories/coding-like-engineer/paperclip.md § Skills)

### L4 TDD
- Red-green-refactor in three packs: superpowers `test-driven-development`, agent-skills `/test` (`test-driven-development`), mattpocock `tdd`; README routes all three for TDD. (README.md § When to use what)
- Bug fixes start red: paperclip `fix-failed-paperclip-run` reproduces a regression red, then green. (paperclip.md § Skills)
- ECC `tdd-workflow`, `tdd-guide` agent (80%+ coverage target), per-language `<lang>-tdd`. (ECC.md § Skills (330); § Agents (77))
- Test value, not count: archify `test-value` (slow, flaky, redundant, brittle tests); `test-audit` in paperclip and gstack. (notes/github_repositories/uiux-diagram-design/archify.md § Skills (6); gstack.md § Skills)
- Testable design: mattpocock `codebase-design`, `setup-ts-deep-modules` (dependency-cruiser). (mattpocock-skills.md § Skills (40))
- E2E by agents: `playwright-test-planner`, `-generator`, `-healer`. (notes/github_repositories/uiux-diagram-design/playwright.md § Agents (3))

### L5 Implementation loop (autonomy, orchestration, effort, cost/tokens)
- Thin slices: `/build` runs `incremental-implementation`; superpowers `subagent-driven-development` (or `executing-plans` inline); `gsd-execute-phase` uses wave parallelization and atomic commits. (agent-skills.md; superpowers.md; gsd-core.md)
- Size the ceremony: `gsd-fast` (inline, no subagents), `gsd-quick`, `gsd-autonomous`; BMAD "sizes process to work"; ponytail has lite/full/ultra. (gsd-core.md § Skills (72); BMAD-METHOD.md § What it is for; notes/github_repositories/coding-like-engineer/ponytail.md § Skills (6))
- Minimal change: ponytail `shortcut:` comments for known limits and `ponytail-debt` ledger; karpathy "surgical changes". (ponytail.md § Skills (6); andrej-karpathy-skills.md § What it is for)
- Loop design: `loop-engineering` covers premature "done", fake success and endless loops via verifiers, stop conditions and proposer-reviewer. (ai-agent-book.md § Skills (22))
- Autonomy packs: ECC `autonomous-loops`, `continuous-agent-loop`, `loop-operator`, `devfleet`, `dmux-workflows`. (ECC.md § Skills (330))
- Org-chart orchestration: paperclip has budgets, governance, audit trail, adapters for Claude Code, Codex, Cursor; `channels-queues-and-workflows` adds leases, DAG deps, human gates. (paperclip.md § What it is for; § Skills)
- gstack `captain`: a crew whose lanes send READY blocks and never merge. (gstack.md § Skills)
- Scope limits on subagents: caveman cavecrew `builder` refuses jobs touching 3+ files; `investigator` is read-only and returns file:line. (caveman.md § Agents (3))
- Cost levers: ECC `cost-aware-llm-pipeline`, `token-budget-advisor`, `prompt-caching-strategy`, `model-route`, `context-budget`; paperclip `token-auditor` agent; claude-mem `agent-cost-report`. (ECC.md § Skills (330); paperclip.md § Agents; claude-mem.md § Skills (36))
- Token cut with numbers: headroom `compress()` on tool output, logs and JSON cuts input tokens 21-57%, keeps errors, stack traces, first/last items and outliers, caches originals locally. (notes/github_repositories/save-tokens/headroom.md § What it is for)
- Terse output: caveman `/caveman`, `/ultracave`, `/megacave` (Classical Chinese); `caveman-review` format `path:line: severity: problem. fix.`. (caveman.md § Skills (22))
- Structure instead of rereading: code-review-graph (tree-sitter -> SQLite, kept current by git hooks, served over MCP) for impact analysis with fewer tokens. (notes/github_repositories/coding-like-engineer/code-review-graph.md § What it is for)
- Pause and resume: `gsd-pause-work` / `gsd-resume-work`; claude-mem `handoff` writes HANDOFF.md (goal, state, files, failed attempts, next steps); mattpocock `handoff`, `claude-handoff`. (gsd-core.md; claude-mem.md; mattpocock-skills.md)
- Pre-register spend: gstack `eval-plan` preregisters a paid eval with a three-item priced pilot. (gstack.md § Skills)
- Rescue: `gsd-undo`, `gsd-forensics`; `gsd-debug` keeps state across context resets. (gsd-core.md § Skills (72))

### L6 Verification
- Evidence before claims: superpowers `verification-before-completion`. (superpowers.md § Skills (15))
- Six-phase loop: ECC `verification-loop` = build, types, lint, tests, security grep, diff. (ECC.md § Skills (330))
- Stop hook that refuses "done": ECC `delivery-gate`. (ECC.md § Skills (330))
- Anti-weakening: agent-skills `constraint-driven-development` writes CONSTRAINTS.md and flags new `@ts-ignore`, skipped tests, stripped assertions, lowered thresholds. (agent-skills.md § Skills (26))
- Drive the app as a user: paperclip `create-verification-skill` makes a project-local skill that does it; gstack `/qa` uses a real browser (`qa-only` reports without fixing). (paperclip.md § Skills; gstack.md § Slash commands)
- Browser checks: agent-skills `browser-testing-with-devtools`; ECC `browser-qa`, `click-path-audit`, `e2e-testing`; `gsd-behavior-verifier`, `gsd-dom-verifier`; anthropics `webapp-testing` (Playwright). (agent-skills.md; ECC.md; gsd-core.md; anthropics-skills.md)
- Conversational UAT: `gsd-verify-work`; `gsd-verifier` writes VERIFICATION.md. (gsd-core.md § Skills (72))
- Adversarial: Cloudflare phase 3 verifier tries to DISPROVE findings, phase 5 is an independent record check; agent-skills `doubt-driven-development` does fresh-context review. (notes/github_repositories/coding-like-engineer/security-audit-skill.md § How it works; agent-skills.md § Skills (26))
- Compare to ground truth: reanimate films the copy the same way and compares frame by frame; Game-Anything `ga-blind-playtest` (player who never saw the code) and fresh-session `ga-art-review`. (notes/github_repositories/research-and-understanding/reanimate.md § What it is for; Game-Anything.md § Skills (35))
- Post-deploy: gstack `/canary`; ECC `canary-watch`, `ai-regression-testing`. (gstack.md; ECC.md)

### L7 Code review
- Five axes: agent-skills `code-reviewer` (correctness, readability, architecture, security, performance) via `/review`, plus `security-auditor`. (agent-skills.md § Agents (5))
- Two axes in parallel sub-agents: mattpocock `code-review` (Standards + Spec). (mattpocock-skills.md § Skills (40))
- Independent reviewers then triage: BMAD `bmad-code-review`; human-guided `bmad-walkthrough`. (BMAD-METHOD.md § Skills (32))
- Two must pass: ECC `santa-method`; specialists `silent-failure-hunter`, `pr-test-analyzer`, `type-design-analyzer`, `comment-analyzer`, `<lang>-reviewer`. (ECC.md § Skills (330); § Agents (77))
- Receiving review: superpowers `receiving-code-review` (rigor, not performative agreement), `requesting-code-review`. (superpowers.md § Skills (15))
- Blast radius: code-review-graph `review-delta`, `review-pr`, `review-changes`, `refactor-safely`. (code-review-graph.md § Skills)
- "Is every line needed": `ponytail-review`; whole repo `ponytail-audit`. (ponytail.md § Skills (6))
- Review then fix: `gsd-code-review` + `gsd-code-fixer`, `gsd-secure-phase`; gstack `/review`, `/codex` (second opinion). (gsd-core.md; gstack.md)
- Security audit structure: six phases (Recon with architecture.md and coverage ledger; isolated hunter agents per unit; verifier; structured findings; record check; report). (security-audit-skill.md § How it works)
- PR visuals: archify `archify-pr` (architecture, sequence, ERD views); `understand-diff`. (archify.md § Skills (6); Understand-Anything.md § Skills (9))
- Design review: `impeccable-finish-reviewer`; ui-ux-pro-max `design-review` agent "after any front-end change". (impeccable.md § Agents (5); ui-ux-pro-max-skill.md § Agents (1))

### L8 Shipping & validation
- `/ship` runs `shipping-and-launch` (pre-launch checklist, staged rollout, rollback); also `ci-cd-and-automation`, `observability-and-instrumentation`, `deprecation-and-migration`. (agent-skills.md § Skills (26))
- Branch finish: superpowers `finishing-a-development-branch`. (superpowers.md § Skills (15))
- gstack chain `/ship` + `/land-and-deploy` -> `/canary` -> `/retro`. (gstack.md § Slash commands)
- `gsd-ship` (PR + review); claude-mem `babysit` watches a PR to merge, `childhood` observes post-ship. (gsd-core.md; claude-mem.md)
- paperclip `pr-gardening`, `prcheckloop`, `check-pr`. (paperclip.md § Skills)
- Human-only steps: mattpocock `wizard` generates a bash wizard for credentials, CI secrets, cutovers; `pr` writes the PR body. (mattpocock-skills.md § Skills (40))
- Docs stay true: agent-skills `documentation-and-adrs` (drift check); paperclip `doc-maintenance`. (agent-skills.md; paperclip.md)
- Retrospective: mattpocock `retro`, BMAD `bmad-retrospective`, gstack `/retro`. (mattpocock-skills.md; BMAD-METHOD.md; gstack.md)
- CI feedback: `playwright-devops` (CI failure analysis), `playwright-test-results` (flaky-test DuckDB). (playwright.md § Skills (11))

### L9 Evals
- Metrics: `agent-evaluation` names Pass@k, Pass^k, cost, deterministic verifiers vs LLM-as-judge; `eval-dataset-design` gives four parts of a task and anti-cheating fixes. (ai-agent-book.md § Skills (22))
- ECC eval-driven development: `eval-harness`, `agent-eval`, `agent-self-evaluation` (5-axis score), `harness-optimizer` (pass@k / pass^k), `benchmark-optimization-loop`, `loop-design-check`. (ECC.md § Skills (330))
- GAN-style harness: planner, generator, evaluator agents, based on Anthropic's March 2026 harness design. (ECC.md § Skills (330))
- Skill evals: BMAD `bmad-eval` (baseline vs bare model, rubric, trigger accuracy); `skill-creator` evals and benchmarks; `skill-comply`. (BMAD-METHOD.md § Skills (32); anthropics-skills.md § Skills (20))
- Product evals: paperclip `paperclip-evals`, `add-runner-eval`, `add-product-e2e-eval`. (paperclip.md § Skills)
- Eval coverage audit: `gsd-eval-planner`, `gsd-eval-review`, `gsd-eval-auditor` (COVERED / PARTIAL / MISSING). (gsd-core.md § Skills (72))
- Learn from failures: `agent-evolution` (trajectory signals) and `bad-case-to-dpo` (bad cases to DPO pairs, checked on boundary and holdout sets). (ai-agent-book.md § Skills (22))
- Model comparison: gstack `benchmark-models`. (gstack.md § Skills)

### L10 Staying the engineer
- Learn while building: `find-your-level` (10-question placement), `learn`, `check-understanding`, `build-project` ("gives hints, never full solutions"), `interview-prep`. (notes/github_repositories/ai-learning/ai-engineering-from-scratch.md § Skills (19))
- Socratic drilling: Jane Street `socratic-tutor` (diagnostic placement, skill map levels 0-5, one question at a time, spaced review, final assessment). (notes/github_repositories/ai-learning/agent_skills.md § Skills (1))
- Human reads the code: BMAD `bmad-walkthrough`; agent-skills `constraint-driven-development` targets "an agent writes more code than anyone will read". (BMAD-METHOD.md; agent-skills.md)
- Human keeps decisions: mattpocock `grill-me`, `wait-what`; ponytail ends replies with what was skipped and the risk. (mattpocock-skills.md; ponytail.md)
- `discernment-nudge` fires after a substantive answer the user may act on. (anthropics-skills.md § Skills (20))
- Delete first: first-principles Phase 0; ponytail "the best code is the code never written". (first-principles-skill.md; ponytail.md)
- Mistake memory: napkin; ponytail-debt ledger. (napkin.md; ponytail.md)
- Understand before changing: `understand-explain`, `code-lesson-writer`; ECC `codebase-onboarding`, `inherit-legacy-style`. (Understand-Anything.md; ECC.md)
- Output shaped for the reader: `i-have-adhd` leads with the next action and restates state each turn. (notes/github_repositories/writing-videoediting/i-have-adhd.md § What it is for)

### LA Agent theory
- Single vs multi-agent: `multi-agent-design` (peer, manager, decentralized topologies; shared vs separate context). (ai-agent-book.md § Skills (22))
- Memory: `memory-system` (three-level framework, trajectory vs long-term, notes -> JSON cards -> executable code); `knowledge-org` (RAPTOR, GraphRAG, L0/L1/L2 loading). (ai-agent-book.md § Skills (22))
- Tools: `tool-design`, `mcp-skill-hub` (MCP vs Skill, token cost). (ai-agent-book.md § Skills (22))
- Post-training: SFT vs DPO vs RL; `reward-design` for reward hacking. (ai-agent-book.md § Skills (22))
- Tool-calling failures: `tool-calling-tutor` has a four-branch diagnosis and five-step schema repair. (notes/github_repositories/ai-learning/awesome-agentic-ai-zh.md § Skills (1))
- Reading path: Track A (use CLI agents) vs Track B (build agents), 240+ resources. (awesome-agentic-ai-zh.md § What it is for)
- Hands-on theory: GenAI_Agents (64 notebooks: reflection, plan-then-execute, thinking budgets); nanochat (one `--depth` dial, about $15-$50 GPU time). (GenAI_Agents.md § What it is for; notes/github_repositories/save-tokens/nanochat.md § What it is for)

### UI
- Anti-slop family: hallmark, taste-skill `design-taste-frontend`, unslop (finds purple gradients, glows, emoji labels first), impeccable verbs `polish`, `bolder`, `critique`, `audit`. (notes/github_repositories/uiux-diagram-design/hallmark.md; taste-skill.md; unslop.md; impeccable.md § Skills)
- Design systems: ui-ux-pro-max `design-system` (three-layer tokens primitive -> semantic -> component); awesome-design-md has 134 DESIGN.md files to borrow from. (ui-ux-pro-max-skill.md § Skills (7); awesome-design-md.md § What it is for)
- Ready components: 21st MCP `21st-ui` (10,000+ shadcn-compatible components); astryx (150+ React 19 + StyleX components, `/create-component`, `/create-theme`). (magic-mcp.md § What it is for; notes/github_repositories/coding-like-engineer/astryx.md § What it is for)
- UI spec and gate: `gsd-ui-phase` writes UI-SPEC.md, `gsd-ui-checker` scores 7 dimensions BLOCK/FLAG/PASS, `gsd-ui-review` 6-pillar; gstack `/design-consultation`, `/design-shotgun`, `/design-review`. (gsd-core.md; gstack.md)
- Accessibility: `accessibility-engineering`, `/a11y`, `accessibility-auditor`; `ga-accessibility`. (agent-skills.md; Game-Anything.md)
- Real-browser truth: `browser-testing-with-devtools`; `playwright-cli`. (agent-skills.md; playwright.md § Skills (11))
- Diagrams to explain: archify (10 diagram types), diagram-design (54 types, `/import-mermaid`). (archify.md § What it is for; diagram-design.md § What it is for)
- Motion: `/reanimate` (default matches motion only, "match it exactly" for pixel level); ui-skills registry `npx ui-skills list --category motion`. (reanimate.md; ui-skills.md)
- Anthropic `frontend-design`, `theme-factory`, `brand-guidelines`. (anthropics-skills.md § Skills (20))

## Skill map

| Practice | Repos / packs | Specific skill or command |
|---|---|---|
| Clarify idea | agent-skills, mattpocock, superpowers, BMAD, gstack | `interview-me`, `grill-me`, `brainstorming`, `bmad-brainstorming`, `/office-hours` |
| Spec | agent-skills, mattpocock, gsd | `/spec`, `to-spec`, `gsd-spec-phase` |
| Delete / first principles | first-principles-skill, ponytail | `/first-principles` Phase 0, `ponytail` |
| Plan | superpowers, agent-skills, mattpocock, gsd, ECC | `writing-plans`, `/plan`, `to-tickets`, `gsd-plan-phase`, `blueprint` |
| Parallel plan review | gstack, gsd | `/autoplan`, `gsd-plan-review-convergence` |
| TDD | superpowers, agent-skills, mattpocock, ECC | `test-driven-development`, `/test`, `tdd`, `tdd-workflow` |
| Implement | superpowers, agent-skills, gsd, claude-mem | `subagent-driven-development`, `/build`, `gsd-execute-phase`, `make-plan` + `do` |
| Minimal change | ponytail, karpathy | `ponytail`, `karpathy-guidelines` |
| Debug | mattpocock, superpowers, agent-skills, code-review-graph, gsd | `diagnosing-bugs`, `systematic-debugging`, `debugging-and-error-recovery`, `debug-issue`, `gsd-debug` |
| Verification | superpowers, ECC, paperclip, gstack | `verification-before-completion`, `verification-loop`, `create-verification-skill`, `/qa` |
| Quality bar | agent-skills, ECC | `constraint-driven-development`, `delivery-gate` |
| Browser / E2E | Playwright, agent-skills, anthropics, gsd | planner/generator/healer agents, `browser-testing-with-devtools`, `webapp-testing`, `gsd-dom-verifier` |
| Code review | agent-skills, mattpocock, BMAD, ECC, ponytail, gstack | `code-reviewer`, `code-review`, `bmad-code-review`, `santa-method`, `ponytail-review`, `/review` |
| Security audit | Cloudflare, agent-skills, ECC, gsd | `security-audit-skill`, `security-auditor`, `gsd-secure-phase` |
| Ship | agent-skills, superpowers, gstack, gsd | `/ship`, `finishing-a-development-branch`, `/land-and-deploy`, `gsd-ship` |
| Evals | ECC, BMAD, gsd, paperclip, ai-agent-book | `eval-harness`, `bmad-eval`, `gsd-eval-auditor`, `paperclip-evals`, `agent-evaluation` |
| Guardrails / hooks | mattpocock, ECC, gstack | `git-guardrails-claude-code`, `gateguard`, `/freeze` |
| Memory | claude-mem, napkin, BMAD, ECC | hooks + `mem-search`, `.claude/napkin.md`, `bmad-project-context`, `continuous-learning-v2` |
| Handoff | claude-mem, mattpocock, gsd | `handoff`, `claude-handoff`, `gsd-pause-work` |
| Token saving | caveman, headroom, ECC, code-review-graph | `/caveman`, `compress()`, `context-budget`, graph over MCP |
| Orchestration | paperclip, gstack, ECC, gsd | org chart, `captain`, `devfleet`, 36 gsd agents |
| Skill authoring | anthropics, superpowers, mattpocock | `skill-creator`, `writing-skills`, `writing-for-agents` |
| Codebase understanding | Understand-Anything, graphify, code-review-graph, archify | `understand`, `graphify`, `explore-codebase`, `archify` |
| UI quality | hallmark, taste-skill, unslop, impeccable, ui-ux-pro-max, gsd | `hallmark`, `design-taste-frontend`, `unslop`, `impeccable`, `design-review`, `gsd-ui-checker` |
| Learning | ai-engineering-from-scratch, Jane Street, crash course | `learn`, `socratic-tutor`, exercise repo |

## Disagreements

- Ceremony vs minimalism. Heavy: gsd-core (72 skills, 36 agents, .planning/ artifacts), BMAD persona chain, ECC (~330 skills). Light: ponytail ("the best code is the code never written"), karpathy-guidelines (one skill), and gsd's own `gsd-fast` (no subagents). BMAD says process sized to the work saves tokens on rework; ponytail and caveman save tokens by producing less. (save-tokens/gsd-core.md § What it is for; coding-like-engineer/ponytail.md § What it is for; save-tokens/BMAD-METHOD.md § What it is for)
- Who plans. agent-skills and superpowers plan in the main session, then build; gstack and gsd split planning into separate reviewers (CEO/eng/design/devex; researcher/planner/plan-checker) and treat the plan as a reviewed artifact. (agent-skills.md § Slash commands (10); gstack.md § Slash commands; gsd-core.md § Skills (72))
- Where TDD sits. superpowers and agent-skills make TDD a core step before implementation; the gstack flow lists plan -> build -> review -> qa and the gsd loop lists Discuss -> Plan -> Execute -> Verify -> Ship, with no TDD step named in either note (only `test-audit` / verify). (superpowers.md § How it works; gstack.md § Slash commands; gsd-core.md § What it is for)
- Fresh context vs accumulated memory. gsd restarts phases in fresh ~200k subagents to avoid rot; claude-mem injects accumulated memory into every new session; napkin keeps a hand-curated top-10 list. (gsd-core.md; claude-mem.md; napkin.md)
- Reviewer independence. mattpocock runs two axes (Standards, Spec) in parallel sub-agents; ECC `santa-method` requires two independent reviewers to both pass; Cloudflare adds a verifier whose job is to disprove; agent-skills has one 5-axis `code-reviewer`. (mattpocock-skills.md; ECC.md; security-audit-skill.md; agent-skills.md)
- Force skills vs install selectively. superpowers `using-superpowers` mandates a skill check before any response; the README and ECC `agent-sort` advise picking pieces; gstack drops skills that lose to the bare model. (superpowers.md § Skills (15); README.md § When to use what; ECC.md § Skills (330); gstack.md § What it is for)
- Terse output vs readability. caveman compresses prose to save tokens (Classical Chinese at `/megacave`); `i-have-adhd` and ponytail optimize for a human reading it in one pass. (caveman.md § Skills (22); i-have-adhd.md § What it is for; ponytail.md § What it is for)
- Roles vs pipeline orchestration. paperclip and BMAD model org charts and personas; ECC `orch-*` and gsd model gated phases. (paperclip.md § What it is for; BMAD-METHOD.md § Agents (7); ECC.md § Skills (330))

## Out of scope

- Agent-Reach: read-only access to Xiaohongshu, Bilibili, X, Reddit and similar.
- Scrapling: adaptive web scraping (already installed as scrapling-official).
- video-to-subtitle-summary-skill: Douyin/Bilibili video transcripts and summaries.
- yt-dlp: media downloader CLI.
- career-ops and ai-job-search: job-application agents.
- Handy: offline speech-to-text desktop app.
- rea: reverse-engineering MCP server (its rea-* skills maintain REA itself).
- Game-Anything: 35 game-studio skills (art, audio, level design); only its verification ideas used above.
- hyperframes and OpenMontage: programmatic video and AI video production.
- marketingskills: 53 marketing/SEO/ads skills.
- humanizer: de-AI-ify prose.
- ppt-master: editable PPTX decks.
- hairline: interactive isometric SVG figures.
- VideoCode: sample code for a Chinese tech video channel.
- system-design-primer and AI-For-Beginners: general CS/AI curricula with no skills.
- ECC niche domain skills (healthcare, homelab, logistics, language-specific): skimmed, not catalogued.
- sync-report.md: sync log only.
