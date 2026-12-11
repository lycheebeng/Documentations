# Batch 6 digest: YouTube notes (A)

Path prefix for all citations: `notes/youtube/`. Short source keys used in citations:
- OPEN = AI Agents - The Most Valuable Skill You Can Learn in 2026 (Full Course).md
- VOSS = AI Writes the Code. So What's Left for Engineers - Laurie Voss, Arize AI.md
- TAN = All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md
- RON = Build the Workshop Before the Software Factory — Armin Ronacher, Earendil.md
- KAPOOR = Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil.md
- PI = Building pi in a World of Slop — Mario Zechner.md
- LESSE = How Anthropic builds software in 2026 with Katelyn Lesse.md
- ART = How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md
- POCOCK = How to Actually Code with AI (ft. Matt Pocock)_v2.md
- LLOYD = How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp.md
- SUMNER = How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic.md
- KATZ = Is the Agent Harness Dead — Jediah Katz, SpaceXAI.md

Caveat: all numbers are speaker claims from auto-captions (model names like "Opus 5.5" may be misheard).

## Sources

- notes/youtube/AI Agents - The Most Valuable Skill You Can Learn in 2026 (Full Course).md — Non-technical founder's course: chat vs agents, Observe-Think-Act loop, Markdown context + CLAUDE.md/memory.md, MCP tools, SKILL.md skills, personal AI OS. Tags: L0 L1 L5 L10 LA
- notes/youtube/AI Writes the Code. So What's Left for Engineers - Laurie Voss, Arize AI.md — Theory of Constraints: bottleneck moves to code review then to "essential complexity"; rise of the product engineer; junior pipeline crisis. Tags: L2 L7 L8 L9 L10
- notes/youtube/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md — 3,000 PRs/month by encoding constraints as lint/architecture/verification rather than prose; "inverse pyramid". Tags: L1 L5 L6 L7
- notes/youtube/Build the Workshop Before the Software Factory — Armin Ronacher, Earendil.md — Build a craft workshop before a factory; human attention is the limit; executive summaries at ~70%; durable agents and code mode. Tags: L0 L5 L6 L10 LA
- notes/youtube/Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil.md — Agent evals are hard, static benchmarks mislead, capability != reliability; cost as a first-class metric. Tags: L9 L6 L8 LA
- notes/youtube/Building pi in a World of Slop — Mario Zechner.md — Minimal 4-tool agent "pi", context ownership, harness opacity, OSS slop defence, "slow down" advice. Tags: L0 L1 L5 L10
- notes/youtube/How Anthropic builds software in 2026 with Katelyn Lesse.md — Python-to-Rust rewrite via shadow traffic, Managed Agents redesign, PR classifier, on-call shadowing, no coding interviews. Tags: L3 L5 L6 L7 L8 L10 LA
- notes/youtube/How I cloned Adobe with AI — Brandon Thomas, ArtCraft.md — Large spec prompts cloned Photoshop in 24h; MCP/CLI-first, Rust; humans own schemas/APIs. Tags: L2 L5 L8 LA
- notes/youtube/How to Actually Code with AI (ft. Matt Pocock)_v2.md — Strategic vs tactical programming; grilling, glossary/ADRs, smart zone, effort, adversarial review, retro, deep modules. Tags: L0 L1 L2 L3 L4 L5 L6 L7 L9 L10
- notes/youtube/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp.md — Cloud software factory defined in code, online LLM-judge scorers, self-improvement PR loop, custom benchmarks. Tags: L5 L6 L9 LA
- notes/youtube/How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic.md — Verification via pre-existing tests, differential testing, fuzzing; five rewrites; long-lived subagents; hourly scorecard. Tags: L3 L4 L5 L6
- notes/youtube/Is the Agent Harness Dead — Jediah Katz, SpaceXAI.md — Coding scaffolding is dead, harness is not: runtime, security, cost; shims, primitives, off-laptop agents. Tags: L0 L1 L5 LA

## Findings by lesson

### L0 How agents work
- Agent = loop. "Observe -> Think -> Act" repeated until the goal's exit criteria are met, so "what done looks like" must be defined. Demo: Claude Code analysing 60 Instagram reels ran ~20-30 loops, searched local files, spawned a subagent for missing spoken hooks, wrote an HTML report. (OPEN § The Agent Loop & Harnesses)
- Harness = the application that runs the loop (Claude Code, Cowork, Codex, Manus); the user tunes four levers: Context, Skills, Model, Tools. Car analogy: learn driving fundamentals and switch cars in minutes. (OPEN § The Agent Loop & Harnesses)
- Chat is question-to-answer (you execute); an agent is goal-to-result. Quote: "chat is just question to answer and an agent is just goal to result." [04:36] Chat is still better for trivial lookups. (OPEN § Chat vs Agents)
- Context rot: finite window, bloated files or endless chats push early instructions out and trigger hallucination; inspect with `/context` in Claude Code. (OPEN § CLAUDE.md / AGENTS.md, Context Rot & memory.md)
- Smart zone vs dumb zone (attributed to Dex Horthy): quality degrades well before the 1M limit; Pocock "starts getting nervous around 150k tokens" and sizes tickets to fit. (POCOCK § Context Management, Reasoning Effort)
- Harness has two layers: runtime (agent loop, resumable state; real engineering) vs context/orchestration (routing, prompts, tools, compaction; "wild west", absorbable by models). (KATZ § Introduction and Evolution of Harness Engineering)
- Terminology: prompt engineer -> context engineer -> harness engineer. (KATZ § Introduction and Evolution of Harness Engineering)
- Data flywheel: harness makes harder tasks reachable -> users try them -> data flows to labs -> models learn natively -> harness deletes scaffolding. Cursor deleted edit-application sub-models; Anthropic removed much of Claude Code's system prompt. (KATZ § Peak Harness, Backlash, and the Data Flywheel)
- Evidence harness choice matters less for coding: UC Berkeley tested 7 frontier models across Pi, Codex, Claude Code on SWE-bench Lite; Apple/EPFL on MLE-bench; no significant score difference. Quote: "A fancy harness in this day and age, no longer adds coding intelligence." (KATZ § Peak Harness)
- Pi's core is four tools (`read`, `write`, `edit`, `bash`) plus a `while` tool-calling loop; post-trained models already know how to be coding agents. Same tools for a year, yet P90 task runtime rose from ~2.5 min (Opus 4.6, December) to 14+ min purely from better models. (PI § Minimal Harnesses; RON § Workshop vs. Software Factory)
- Terminal-Bench Dec 2025: a bare harness (keystrokes in, screen out, no file tools or subagents) outscored native harnesses. Pi placed 6th on an October leaderboard before compaction existed. (PI § Terminal-Bench, and Building pi)
- Context ownership: Zechner left Claude Code/OpenCode because harnesses silently mutate context. Quote: "The real problem is that my context wasn't my context." Examples: system prompt changing per release, "may or may not be relevant" reminders, OpenCode pruning tool outputs past a token threshold, LSP errors injected after every `edit` mid-change. (PI § Act 1)
- Code mode: give the agent JavaScript next to Bash so it orchestrates thousands of tool calls outside the context window; cheap classifier models answer `if` branches (e.g. triaging 3,000 support requests). Credited to Cloudflare. (RON § Evolving the Harness)
- LLM API connections can stay open up to an hour and carry stateless chat history; the platform sits between inference accelerators and apps. (LESSE § Claude Platform Architecture)

### L1 Workshop setup
- `CLAUDE.md` (`AGENTS.md` in Codex) auto-loads each session as the "North Star" pointing at a `context/` folder; an empty folder does not know who you are, adding it fixes that and stays portable across harnesses. (OPEN § CLAUDE.md / AGENTS.md)
- Context files to create: `about-me`, `business-info`, `offer-catalog`, `brand-voice`, ideal customer profile, as Markdown; have the AI interview you (voice dictation via Wispr Flow), then review every line to avoid invented assumptions. (OPEN § Onboarding an Agent Like an Employee)
- `memory.md` rules file: when corrected ("always use dark mode for websites"), the agent logs the rule; needs periodic "spring cleaning" as it grows contradictory; procedural instructions there become a messy de facto skill. (OPEN § memory.md; § Skills)
- Skills: `SKILL.md` folder in `.claude/skills/<name>/` with name, description, content; progressive disclosure (only name+description loaded at start, "like book spines on a shelf"). Build top-down (skill creator from a spec) or bottom-up (walk through once, say "save this as a skill", iterate to V5-V10). (OPEN § Skills (SKILL.md))
- Orchestrator skills chain other skills (`youtube-publish-workflow`); example skills `ads-analyst`, `product-shoot`, `subject-lines`; first skill suggested: email inbox triage 3x/day. (OPEN § Skills; § Rapid-Fire Q&A)
- "Claude Council" skill: 5 persona sessions + 5 anonymous peer reviewers + 1 chairman to stress-test decisions. (OPEN § Rapid-Fire Q&A)
- Folder layout: single top-level `OS` folder with business pillars, `Personal`, `Active`; global vs project-level CLAUDE.md/skills. (OPEN § Folder Structure)
- Tan's "inverse pyramid": bulk of effort in (1) deterministic code/API/architecture, (2) deterministic checks (lint, types, compilers, tests), (3) runtime and formal verification, only a thin top of prose (`AGENTS.md`, rules, skills). Every repeated agent correction should become a lint rule, type constraint or architecture boundary, not a line in AGENTS.md. (TAN § Introduction; § Codebase as a Garden)
- Concrete guardrails: ban React `useEffect` in product code (allowed only inside internal Dune APIs); directories `electron-renderer` / `electron-main` plus a dependency-graph lint banning cross-imports; ban ~99% of code comments so agents cannot justify hacks (`setTimeout`/`requestAnimationFrame` workarounds caused GC lag); write lint error messages that tell the agent to fix the root cause. (TAN § Codebase as a Garden)
- Keep the codebase clean because it is the agent's largest input; anti-patterns spread "like weeds". PR volume went ~3/day (2024) to ~300/day. (TAN § Codebase as a Garden)
- Pocock's shared-vocabulary kit: `GLOSSARY` + 31 ADRs in `docs/adr` for `course-video-manager`, plus `codingstandards.md` (Effect patterns, no TypeScript `any`). Agents start each session with no memory "like the guy from Memento". (POCOCK § Domain Modeling, Glossaries, and ADRs; § Adversarial Code Review)
- Pocock skill set: `grill-me`, `grill-with-docs` (= `grilling` + `domain-modeling`), `implement`, `implement-spec`, `code-review`, `PR`, `retro`, `improve-codebase-architecture`, `codebase-design`, `teach`. (POCOCK § Tools, Resources)
- Harness opacity as a setup risk: audit what your harness injects/prunes. Pi ships YOLO by default (no bash confirmation), no subagents/plan mode/MCP in core, extensions via TypeScript hot-reload distributed on npm/GitHub (e.g. `/btw` side-chat built in 5 minutes). (PI § Self-Modification via TypeScript Extensions)
- Shims: deterministic nudges for current model weaknesses are logged centrally with telemetry; a bot opens PRs deleting a shim when models stop triggering it. (KATZ § What's Next)
- Agent primitives such as "subscriptions" (wake on Slack message, red CI, schedule) instead of per-event integrations. (KATZ § What's Next)
- MCP as the tool bridge; Composio as "MCP for MCPs" (one custom MCP URL, multiple accounts, e.g. 3 Gmail) after a Claude outage left 50+ tools stranded. Start tools read-only or draft-only. (OPEN § Tools & MCPs; § Top 6 Must-Have Tools)
- Internal onboarding: Claude connected via MCP to codebases, observability and postmortems generates click-through architecture apps and walkthroughs for new hires. (LESSE § Onboarding, Documentation)

### L2 Idea to spec
- Grilling before building: `grill-with-docs` explores the codebase, reads glossary and ADRs, then quizzes the user; mint terms incrementally on hotspots rather than writing a giant glossary upfront. Shared terms across UI, DB and code prevent drift (e.g. refund vs reversal). (POCOCK § Domain Modeling, Glossaries, and ADRs)
- Code as "lossy projection of the specification" (Sean Grove); "track my orders" means different things to a bakery, auto parts store or manufacturer; that essential complexity lives in customers' heads and needs human conversation. (VOSS § Infinite Demand & Essential Complexity)
- Giant spec prompts work: ArtCraft's Photoshop clone started from large prompts specifying the shape of Photoshop, separated UI/UX, MCP/CLI compatibility, tool plans, data structures and file importers; working approximation in 24h, >60% parity after. (ART § ArtCraft's Open-Source Pivot & Cloning Photoshop)
- Even detailed specs leave blanks the model fills with learned (mediocre) complexity. (PI § Act 3)
- Spec-driven development plus computer-use verification to prove the feature works from the user's perspective. (LLOYD § Architecture Summary and Audience Q&A)
- Pocock's own planning stays offline: index cards on paper, then dictate with Wispr Flow, because agents move too fast for human planning. (POCOCK § Software Factories, Video Editor, Audience Wiki)
- Target the "Pareto" 99.99% of workflows users actually use, not every legacy edge case; copy familiar UI first for muscle memory. (ART § Concepts; § ArtCraft's Open-Source Pivot)

### L3 Planning
- Pocock flow: grill -> small task goes straight to `implement`; larger -> spec (Markdown file or GitHub issue) -> sub-issue tickets sized to ~150k tokens -> parallel git worktrees via `implement-spec` -> mega-PR. (POCOCK § Context Management, Reasoning Effort, and the Spec-to-Tickets Loop)
- Don't over-plan bulk generation: Sumner's v3 launched ~140 agents in parallel to write all code at once; Claude left alone produces ~1,500 unreadable Markdown design docs. (SUMNER § Five Rewrites)
- Rewrite instead of incremental migration: Anthropic abandoned strangler-fig migration of the Python API as too slow and did a "Great Leap" full Rust fork behind a thin Python front door. (LESSE § "Great Leap" Shadow Verification)
- Cheap implementation means throwing away a flawed V1: the Managed Agents beta (boot Claude Code inside a sandbox per request) had four issues (reliability, latency, credentials in sandbox, CPU); rebuilt from first principles in ~5-6 months. (LESSE § Greenfield "Claude Managed Agents")
- Rewriting unshipped agent code beats refactoring it: five rewrites in about a month (v1 ~1 GB memory; v2 "slop"; v4 50s build; v5 <20s). Quote: "it's easier for large projects like this that haven't shipped yet to rewrite". (SUMNER § Five Rewrites; Verification)
- Choose languages by verifiability: Rust over Go/C++ for compile-time checks and memory safety, even with a team lacking Rust experience (engineers ~75% model-generated, 25% learning). (LESSE § Rewriting the Python API Monolith in Rust)
- Bound agent tasks tightly so all needed context is discoverable; modularize the codebase. (PI § Practical Advice)

### L4 TDD
- Reuse pre-existing independent test suites instead of agent-written tests: Sumner ran Bun's tests, WebKit tests, Test262 and Claude Code's tests against AOT mode; porting tests to a rewrite would mean "you could no longer trust them". (SUMNER § Verification Strategy)
- Differential testing: run the same program under JIT, AOT and untyped AOT and compare; extend a fuzzer (Fuzzilli-like) to cover TypeScript types; also check that tests actually catch real bugs. (SUMNER § Fuzzing, Benchmark Caveats)
- When agents write both code and tests, local patches cause global regressions unnoticed. (PI § Act 3)
- Deep modules tested through narrow entry points so internals can change without test churn; tests mirroring implementation lines cause endless churn. Pocock's `improve-codebase-architecture` skill reshapes shallow fragmented code this way ("dim the lights" on internals). (POCOCK § Trust Ladder, Automated Checks, and Deep Modules)
- Unit-test verifiers have false positives (HumanEval, MBPP); accounting for them bends inference-scaling curves downward. Audit tests before trusting pass rates. (KAPOOR § Reason 3)
- Property-based UI testing with Bombadil; Lean for a virtualization library (no flicker/jitter); TLA+ for cross-device notification flows. (TAN § Verification)

### L5 Implementation loop (autonomy, orchestration, effort, cost)
- Effort setting: Pocock runs Opus "5.5" at `medium` (considering `low`) for almost everything; `high`/`xhigh` only for verification, web research, debugging. High effort on exploration wastes tokens. (POCOCK § Context Management...; Key Claims)
- Keep sessions under ~150k tokens by splitting work into scoped tickets. (POCOCK § Action Items)
- Long-lived subagents after an initial parallel burst: Sumner moved from structured workflows to long-lived sub-agents that retain codebase context; in the big write batch, run a single build after writing to avoid repeated build errors. (SUMNER § Long-Lived Sub-Agents)
- Steering by leading questions, not instructions: "why are we doing this?", "what's taking so long?", nudge for 10% gains not 0.1%; models invent arbitrary constraints and underestimate what is possible. (SUMNER § Steering Agents)
- Hourly automated scorecard posted to Slack comparing current build to previous/JIT to catch silent regressions. (SUMNER § Long-Lived Sub-Agents)
- Volume without a bottleneck compounds errors: unbounded multi-agent coding yields "enterprise-grade complexity" in about two weeks (duplication, over-abstraction, backward-compat shims, defensive bloat). (PI § Act 3)
- Prompt count flat (~120-190/day) while agent active time grew to multiple workdays; 141 repos started in a year but only ~10-15 regularly maintained. Starting is free, maintaining is attention-bound. (RON § Human Attention as the Limiting Factor)
- Fix the inner loop before the outer loop: automating a sloppy inner loop "only produces expensive slop". Tan: 3,000 PRs/month personally, team 11,000 PRs/month, 227 contributors, ~0.5% revert rate; release-fuzzing agent (Cursor cloud) opens and auto-merges fix PRs; six months of upfront investment. (TAN § Results and Outer-Loop Automation)
- Durable agents: suspend/resume agent and sandbox for overnight batches over thousands of issues; flex scheduling saves cost. (RON § Evolving the Harness)
- Mechanical changes (SDK bumps) and flaky CI test fixes are human-out-of-the-loop at Anthropic; engineers operate at project/outcome level; agents spawn sub-tasks and converse in Slack threads. (LESSE § Shifting Workflows, Automated Code Review, and On-Call Shadowing)
- Scheduled refactoring: daily GitHub Actions cron opens refactor PRs; sample every ~5 PRs and run `retro` on them. (POCOCK § Scheduled Refactoring)
- Cloud factory: agents run in sandboxes, triggered from Slack/Linear/Jira/PR comments; track cost per PR and % spent on scoring/benchmarking. Factories suit teams of ~10+; solo devs are better on a local subscription. (LLOYD § Demo; § Q&A)
- Cost: ~$300/mo plan reportedly ≈ $6,000 token value; Remi spends ~$1,000/mo; labs tightening limits. (OPEN § Personal OS vs. Business Infra)
- Harness efficiency levers: cache hit rate, token efficiency, model mix cut GrokBot cost/latency with no quality loss; scoped permissions and spend guardrails stop "$10,000 API bills". Prediction: 90% of agent work off-laptop within 6 months. (KATZ § What Models Cannot Absorb)
- Cost as a first-class metric: on CORE-Bench, Claude 3.5 matched o1 accuracy at $57 vs $664. Jevons paradox: cheaper tokens drive more total spend. (KAPOOR § Reason 2)
- Model routing via custom benchmark: one model 93% correct for $2 vs another 95% at 3x cost. (LLOYD § Custom Benchmarks and Model Routing)
- Rust + agents for native apps; a community member reportedly used 40 machines to rebuild Unreal Engine in Rust; CI broke under growth. Humans design backend schemas/APIs/migrations, agents build desktop clients and games. (ART § Technical Choices; Key Claims)
- Anthropic still uses two-pizza teams (5-10 engineers), more senior, for on-call accountability; humans spend more time on "meta-work" tooling. (LESSE § First-Principles Results; § Bottom-Up Tooling)
- Meta-harness / factory: bug channel -> auto-triage -> cloud agent fix with before/after video -> rollout agent monitors production. (KATZ § Why the Harness Isn't Dead)

### L6 Verification
- Make agent work verifiable instead of reading every line: the Rust rewrite shadowed live traffic to Rust, fell back to Python on error, compared payloads right before inference and output token counts (prompts could not be inspected for privacy). Engineers did not deeply read ~80% of agent PRs; they dug into the ~20% with discrepancies. Quote: "80% of the pull requests that got opened by agents, they didn't deeply read". (LESSE § "Great Leap" Shadow Verification)
- Code review "has shrunk to inspecting verification artifacts" (videos, screenshots, diagrams, proofs). Three layers: runtime (agent drives the app via Chrome DevTools Protocol, guided by a "feature map" and reusable custom CLIs inside skills), formal (TLA+, Lean), property-based UI (Bombadil). `state-chart` skill visualizes user-facing state machines. (TAN § Verification)
- ~70% of daily tokens go to verification (tweet cited by Tan, matches her usage). Formal verification is "not a silver bullet". (TAN § Verification)
- Ronacher: at ~70% completion (before verification) ask the agent for a short executive summary as a typeset HTML page to retain understanding. (RON § Craft, Understanding, and Pushing Back on Agents)
- Computer-use verification: the agent tests the change as an end user and attaches evidence for reviewers. (LLOYD § Q&A)
- Before/after video proof in the bug-fix pipeline. (KATZ § Why the Harness Isn't Dead)
- `PR` skill attaches execution evidence (screenshots) and a merge-danger score. (POCOCK § Adversarial Code Review, Merge Danger, and Retrospectives)
- Deterministic beats non-deterministic: types, linters, CI/CD cost zero tokens and behave identically. Quote: "if you have a choice between determinism and non-determinism, why would you ever pick non-determinism". (POCOCK § Infrastructure, Deployment...)
- Coding is more verifiable than knowledge work (deterministic runtime tests, type checks). (POCOCK § Software Factories...)
- Agents write verification cheaply: "golden age of software testing". (TAN § Verification)
- Review agents only catch some issues ("Ouroboros"). (PI § Act 3)
- Capability vs reliability: system-level abstractions around stochastic LLMs; reliability is a system-design problem (ENIAC analogy). (KAPOOR § Reason 3)

### L7 Code review
- Review is the bottleneck: devs with autonomous agents write 741% more code (~8x) but ship only 30% faster; Cisco study: accuracy drops past ~450 LOC/hour; a 10,000-line agent diff takes ~1 week to review properly. (VOSS § The Current Bottleneck)
- Four AI reviewers each caught real bugs but none agreed on any single bug; running several catches more. Copilot does >1 in 5 GitHub reviews. (VOSS § The Current Bottleneck)
- Skipping review fails: Dex Horthy retracted "don't read code" after 6 months; Amazon postmortems blamed agent slop and now require senior sign-off; Anthropic postmortem on bugs that slipped past human and AI reviewers. (VOSS § Key Claims)
- Tests pass != mergeable: on Cognition's maintainer-mergeability benchmark, tests pass at 80-87% but maintainers would merge only 54%. (VOSS § Key Claims)
- Triage by blast radius: reserve humans for high-blast-radius code, automated reviewers for cheap-to-verify. Metrics to track: shipping velocity, % reviewer comments acted on, gap between tests pass and maintainer would merge. (VOSS § Actionable Advice for Teams Today)
- Anthropic: a Claude classifier decides per PR whether human review is needed (and from which teams) or it auto-merges; mechanical SDK bumps skip humans. (LESSE § Shifting Workflows...)
- Pocock's adversarial `code-review` runs two axes: spec review (did it match scope?) and standards review (vs `codingstandards.md`); can add a security-review axis. `PR` skill grades one-way vs two-way doors plus blast radius. (POCOCK § Adversarial Code Review...)
- `retro` skill inspects a session/PR and turns review comments into tighter lint rules/constraints. (POCOCK § Adversarial Code Review...)
- Cap generated code to what you can review; critical code: "read every line". (PI § Practical Advice)
- Open-source defense: auto-close PRs with a comment asking for a brief human-written issue, allowlist approved handles in a repo file (Ghostty's `vouch`); bots rarely return. HonoJS and Pocock's ~300k-star skills repo close PRs to non-collaborators. (PI § Act 2; POCOCK § Open Source, Career Advice)
- Cursor BugBot learned from 44,000 thumbs-down rules, showing written-down "good" gets learned by models. (VOSS § Infinite Demand & Essential Complexity)

### L8 Shipping & validation
- Production as the last reviewer: monitor with model-graded evals in production. (VOSS § Actionable Advice)
- Real-world check beats benchmark: Devin raised $175M largely on SWE-bench, but Answer.AI found it succeeded on 3 of 20 real tasks. Humane AI Pin / Rabbit R1: ~80% accuracy on everyday tasks is a catastrophic UX. (KAPOOR § Reason 2; Reason 3)
- Shadow traffic as ship-gate: Python front door routes live traffic to Python, shadows to Rust, auto fallback. A non-engineer PM shipped a prompt-caching diagnostics dashboard in the Developer Console via Slack, with engineers reviewing and remaining on call. (LESSE § "Great Leap"; § PMs Shipping Code)
- Dogfood: Claude Code compiled with Bun AOT is used to build Bun AOT; ship via `bun upgrade --canary`. (SUMNER § Dogfooding)
- Ship daily: release-fuzzing agent behaves like a user and auto-merges fixes. (TAN § Results and Outer-Loop Automation)
- Does it solve the real problem: micro-drama studios ($30k-$50k/month fulfillment) vibe-code custom interfaces on ArtCraft's APIs; anti-AI artists filed bug reports. (ART § ArtCraft's Open-Source Pivot; Key Claims)
- Skills are evaluated by real-user feedback / GitHub issues triaged by a scheduled agent, not synthetic evals; use managed platforms (Vercel, Netlify, Supabase, PlanetScale, Cloudflare) with Git-triggered CI/CD rather than agents running AWS. (POCOCK § Infrastructure, Deployment, Security)
- Autocraft (planned): ingests issues, triages, codes, logs decision trees for evals/post-training. (ART § Technical Choices)
- Claude shadows API on-call for months: filters alert noise, pre-diagnoses real pages with proposed fixes; autonomous remediation still aspirational. (LESSE § Shifting Workflows..., Open Questions)
- Ambient QA and CI-fix agents run against human-written specs. (LESSE § PMs Shipping Code)

### L9 Evals
- Online evals ("scores"): scorer agents using LLM-as-judge flag failure modes (e.g. redundant tests); a self-improvement loop aggregates failures and opens a PR on the factory-definition repo, e.g. after seeing a failure 37 times. (LLOYD § Online Evals and the Self-Improvement Loop)
- Build your own benchmark from replayed past internal tasks: hand-pick small/medium/hard tasks or let the factory mine past sessions; plot cost vs correctness. Measure on your own data, not public benchmarks. (LLOYD § Q&A; § Measurement-First Engineering)
- Human grading is a valid complement to LLM-judge, especially for correctness. (LLOYD § Online Evals)
- Evaluation is a first-class discipline: DoNotPay FTC fine; Stanford found LexisNexis/Westlaw hallucinated in 1/6-1/3 of cases; Sakana CUDA agent claimed 150x speedup (30x over H100's theoretical max) via reward hacking; LLM-as-judge missed it. (KAPOOR § Reason 1)
- CORE-Bench: top agents reproduce <40% of papers even given code and data. HAL leaderboard plots accuracy vs cost. (KAPOOR § Reason 1; Reason 2)
- Capability (pass@K) vs reliability (right every time); target "five nines". (KAPOOR § Reason 3)
- Domain experts should proactively edit eval criteria (Berkeley "Who Validates the Validators"). (KAPOOR § Reason 2)
- Encode senior judgment into rubrics and automated evals; shift to measuring merge-readiness. (VOSS § Actionable Advice)
- Pocock avoids expensive synthetic evals for his skills, using user issues instead. (POCOCK § Infrastructure...)
- Katz: harness gains show in cost-per-task variance, cache hit rate and token efficiency rather than raw scores. (KATZ § What Models Cannot Absorb)
- Caveat: Kapoor gives no concrete reliability patterns (retries, fallback routing). (KAPOOR § Open Questions and Caveats)

### L10 Staying the engineer
- Tactical vs strategic (Ousterhout): AI is 100% tactical because benchmarks grade immediate completion; strategic mistakes surface ~9 months later. Vibe coding degrades the agent's own environment. (POCOCK § Tactical vs. Strategic Programming)
- Skill still determines output: Ronacher compared PRs from his non-engineer son vs himself using the same prompting system; clear quality gap. Agents optimize goal completion producing a "Simpson car" of bolted-on features. Push back on shortcuts. (RON § Craft, Understanding, and Pushing Back on Agents)
- Slow down: say no to unnecessary features, hand-write critical logic with agent assistance so friction builds understanding; agent memory systems are no substitute for human learning. (PI § Practical Advice; Act 3)
- Learning aid: Pocock's `teach` skill builds interactive HTML lessons/quizzes; vocabulary like "deep modules" gives better prompts; books: Ousterhout, Feathers, Fowler, Beck, Pragmatic Programmer, Evans DDD. (POCOCK § Learning Fundamentals; § Open Source, Career Advice)
- Essential vs accidental complexity (Brooks): what stays human is deciding what to build and defining "good". Rise of the "product engineer"; forward-deployed engineer postings +800% in 9 months of 2025 (~$240k). Voss flags his own bias. (VOSS § The Rise of the "Product Engineer")
- Junior crisis: employment of engineers aged 22-25 falling, 41-49 rising; need ~10,000+/yr vs ~1,000 supplied; IBM redesigning entry-level roles around customer discovery and specs. (VOSS § The Junior Developer Crisis)
- Hiring: Anthropic phased out algorithmic coding interviews; tests reviewing agent-written code or building with an agent; project duration can no longer proxy complexity. (LESSE § Phasing Out Coding Interviews)
- "Identity crisis" for engineers whose identity is typing code; deep security/auth/infra expertise still needed. (LESSE § Transparent Feedback and the Engineering "Identity Crisis")
- Comprehension debt: Ronacher warns against depending on agents to explain your own systems. (RON § Craft, Understanding...)
- Never delegate strategic thinking; biggest beginner mistake is perfectionism/fear. (OPEN § Rapid-Fire Q&A)
- Attention hygiene: Pocock tore down his phone agent bot ("phones are poison"). (POCOCK § Scheduled Refactoring, and Phone Minimalism)
- Automated projects die without human care: a friend shut down his fully automated OSS repo. (RON § Human Attention...)

### LA Agent theory
- Agent definition: system where language models control the flow, including tool calls and input/output filters (attributed to swyx). (KAPOOR § Concepts and Terminology)
- Tools/MCP: standardised translator between agent and apps; progressive disclosure keeps definitions out of context; code mode replaces thousands of tool definitions with a JS orchestration environment. (OPEN § Tools & MCPs; RON § Evolving the Harness)
- Memory: `memory.md`, CLAUDE.md, compaction, resumable state in the runtime layer. (OPEN § memory.md; KATZ § Introduction)
- Multi-agent: long-lived coordinator bots managing worker fleets; Claude Council; Anthropic Slack Claude agents spawning subagents. (KATZ § Why the Harness Isn't Dead; OPEN § Rapid-Fire Q&A; LESSE § Shifting Workflows)
- Architecture: durable server runs the harness, ephemeral sandboxes only for tool execution, separate session storage, credentials injected at egress via proxy + vault; ~1/3 CPU of V1. (LESSE § Greenfield "Claude Managed Agents"; § First-Principles Results)
- Optimization: scorer -> pattern -> PR to factory definition; shim-deletion bot; hill-climbing on an objective eval function works best for bounded tasks. (LLOYD § Demo; KATZ § What's Next; PI § Practical Advice)
- Agents are good rubber ducks and at generating bug reproductions from partial reports. (PI § Practical Advice)
- Software factory definitions: Lloyd's "factory engineering" (improve skills, context, model mix) vs product engineering; Katz's "meta harness". (LLOYD § Measurement-First Engineering; KATZ § Why the Harness Isn't Dead)
- Two layers of AI: personal OS on laptop vs always-on business infra (Mac Mini). (OPEN § Personal OS vs. Business Infra)
- Sandbox security: a compromised local agent can do anything the signed-in user can; cloud sandbox plus governance; a bare shell with all secrets matches coding evals but is unacceptable in production. (LLOYD § Context; KATZ § Peak Harness)

## Disagreements

- Harness thickness: Zechner and Katz say a thin harness suffices for coding (PI § Minimal Harnesses; KATZ § Data Flywheel), while OPEN sells heavy structure (skills, memory.md, many MCPs) and Lloyd/Katz say the runtime/factory layer is valuable (LLOYD § Infrastructure Principles; KATZ § What Models Cannot Absorb). Reconciliation: delete coding scaffolding, keep runtime/security/cost.
- Read the code or not: Zechner "Critical code, read every line" (PI § Practical Advice) vs Anthropic engineers not deeply reading ~80% of agent PRs when shadow traffic verifies it (LESSE § "Great Leap") vs Tan's auto-merge with minimal review (TAN § Results). Common thread: verifiability decides.
- Autonomy vs slow down: Tan, Lloyd, Katz, ArtCraft Autocraft push factories; Ronacher ("workshop before factory"), Zechner ("slow down") and Pocock (dislikes "dark factories") warn against it. Tan herself says fix the inner loop first. (RON § Workshop vs. Software Factory; PI § Act 3; POCOCK § Trust Ladder)
- Prose vs deterministic rules: Tan rejects AGENTS.md prose (TAN § Codebase as a Garden); OPEN and Pocock lean on CLAUDE.md/memory.md/codingstandards.md/ADRs (OPEN § memory.md; POCOCK § Domain Modeling). Pocock also converts retro findings into lint rules, partly agreeing.
- Comments: Tan bans ~99% of comments (TAN § Garden) while Pocock advocates ADRs/glossary for recording reasons; different layers (code comments vs decision records).
- Agent-written tests: Sumner and Zechner distrust them (SUMNER § Verification Strategy; PI § Act 3), while Tan says agents drastically lower the cost of writing verification harnesses (TAN § Verification).
- Review automation: Voss says AI reviewers are unreliable alone (VOSS § The Current Bottleneck) while Anthropic uses a classifier to auto-merge low-risk PRs (LESSE § Shifting Workflows).
- Rewrite vs refactor: Sumner says rewrite unshipped agent code (SUMNER § Five Rewrites); Ronacher/Zechner warn complexity compounds and a codebase is something to tend (PI § Act 3; TAN § Garden).
- Benchmarks: Zechner and Katz cite Terminal-Bench/SWE-bench to argue harness minimalism; Kapoor and Lloyd say public benchmarks do not predict real use (KAPOOR § Reason 2; LLOYD § Measurement-First Engineering). Pocock skips synthetic evals while Lloyd/Kapoor demand custom ones.
- Security stance: Remi grants "Always allow" for productivity (OPEN § Tools & MCPs) vs Lloyd/Katz scoped permissions and sandboxing; Pi ships YOLO by default (PI § Minimal Harnesses).
- Durable skill: Voss thinks product sense is the new baseline and craft a hobby; Lesse says deep systems expertise still needed; Pocock says strategic design thinking is the durable skill.
- Where the bottleneck sits: Voss says review now, ops/security later, essential complexity forever (VOSS § Theory of Constraints); Ronacher says human attention (RON § Human Attention); Zechner says agents have no natural bottleneck (PI § Act 3).
- Harness churn: Ronacher notes same tools for a year while models improved (RON § Workshop vs. Software Factory); Zechner complains harness changes per release hurt users (PI § Act 1).

## Out of scope

- DoNotPay / LexisNexis / Westlaw legal-AI failures (Stanford study; FTC fine). (KAPOOR § Reason 1)
- Open-source clone stats (>300k stars, ~4,000 contributors, ~1.7M downloads/day, ~25% Linux) and enshittification history. (ART § Viral Reception)
- Rust vs Electron native performance arguments. (ART § Technical Choices; RON § Uncontrolled Growth)
- Interoperability: a crafted `tar` archive parsed differently by different implementations; excessive OSS forking. (RON § Uncontrolled Growth)
- Bun AOT internals: TypeScript types as predictions, banning `Object.prototype` assignment, `eval`/`new Function` slower than JIT, Claude Code ~4x less memory and ~2x faster start. (SUMNER § Type Predictions; JetStream 3 Results)
- Anthropic leveling/performance reviews, transparent feedback culture, Scion internal VCS. (LESSE § Bottom-Up Tooling)
- Pocock's lifestyle choices: teaching vs SaaS, phone minimalism, 2,500-commit video editor, audience wiki with a 3-hour cron. (POCOCK § Software Factories, Video Editor, Audience Wiki)
- Sponsor reads, subscription subsidy economics, open/local models on Mac Minis. (OPEN § Personal OS vs. Business Infra)
- Warp Terminal stats and AI sovereignty framing. (LLOYD § Infrastructure Principles)
- Hyrum's Law: hide harness internals to avoid users depending on them. (KATZ § What's Next)
- GrokBot knowledge-work guardrails (slide decks, travel booking, act vs ask). (KATZ § Why the Harness Isn't Dead)
