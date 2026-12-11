# Topic coverage gaps: essential practices for building with AI coding agents (late 2026) vs. "AI 101: Building with Coding Agents"

Method: read `course/README.md`, grepped all 12 lesson HTML files (00–10, a) for ~40 keywords (counts and context lines), and read each lesson's "Gaps worth a note" line. Web research: Claude Code docs (best practices, security, GitHub Actions, data usage), Anthropic engineering, Simon Willison, Addy Osmani, Thoughtworks Radar, OWASP GenAI, DORA 2025, Stack Overflow 2025, METR, slopsquatting reports. Grep evidence is quoted with tags stripped. "Covered" = a lesson teaches it with an example; "partly" = mentioned in passing or only one facet; "missing" = no grep hit.

## Overall coverage matrix

### Takeaway
The course is strong on the core loop (context, steering, spec, plan, TDD, verify, review, ship) and already touches permissions, sandbox, compaction, worktrees, schedules and browser checks. The clear gaps are: **security as a topic** (prompt injection/lethal trifecta, untrusted inputs, supply-chain/slopsquatting, MCP trust), **legacy/brownfield codebases**, **headless/CI agents and agent PRs in a team**, **team adoption and measuring impact**, and **data privacy/licensing**. A few context-window framings in lesson 0 now read as older advice per the current Claude Code docs.

### Cited Findings

| # | Practice | Evidence it matters (source) | Course status (file + grep evidence) | Suggested placement |
|---|---|---|---|---|
| 1 | Prompt injection / untrusted input (lethal trifecta) | Agents with private data + untrusted content + external comms can be made to exfiltrate data; "avoid that lethal trifecta combination entirely" — [Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/). Claude Code docs list "Avoid piping untrusted content directly to Claude", "Use VMs… especially when interacting with external web services" — [Claude Code security](https://code.claude.com/docs/en/security). OWASP Agentic Top 10 (Dec 2025) puts "Agent Goal Hijack" at ASI01 — [OWASP](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [Palo Alto summary](https://paloaltonetworks.com/blog/cloud-security/owasp-agentic-ai-security/) | **Partly.** Only one hit, as a reason to prefer hooks: `01-workshop-setup.html`: "Under pressure, in a long session or after a prompt injection, a model 'can fail to follow a prompted rule'." No hit for "untrusted", "lethal trifecta", "OWASP". | New section in **L1** (or a short new "Security" lesson between 1 and 2): threat model = issues, PR comments, web pages, READMEs, MCP outputs are untrusted; trifecta check per agent; worked example (GitHub MCP exploit). Cross-link from **L5** autonomy checklist. |
| 2 | Permission modes, deny rules, sandbox | Auto mode is the default start mode in terminal/VS Code; a classifier reviews actions. `deny` rules hold in every mode incl. auto and bypassPermissions; rules "match tool calls, not intent" (a script opening `.env` is not covered); sandbox enforces Read-deny and domain rules at OS level; strict sandbox mode disables retry outside — [best practices](https://code.claude.com/docs/en/best-practices), [security](https://code.claude.com/docs/en/security) | **Covered (L1), partly elsewhere.** `01`: "commit deny rules for irreversible actions (reading .env or keys, force-push). Auto mode can be configured in plain English… Enable the sandbox so deny rules also apply to child processes." and "Permissions don't cover child processes… a compromised dependency it runs can still read .env." Exercise: PreToolUse hook blocking `.env`. `05`: "What are its boundaries? Permissions, sandbox, worktree, the one branch it may push to." No hit for "permission mode"/manual mode/`--dangerously`. | Keep in L1; add one line naming the modes (manual, accept edits, auto, bypass) and "deny rules hold in all modes". |
| 3 | Secrets | Never commit keys; store as CI secrets — [GitHub Actions docs](https://code.claude.com/docs/en/github-actions). Hooks scanning commits for secrets should fail closed (`onFailure: "block"`) — [best practices](https://code.claude.com/docs/en/best-practices). Local transcripts stored plaintext under `~/.claude/projects/` for 30 days — [data usage](https://code.claude.com/docs/en/data-usage) | **Partly.** `.env` deny/hook in L1 (above); `00` handoff "redacts secrets"; `08` /ship "won't commit files that look like secrets". `06` lists as gap: "security verification (scans, secrets)". | L1 (deny + fail-closed secret-scan hook) and **L6** (fill the stated gap: secret scanning as a verification gate). |
| 4 | Supply-chain risk from agent-added dependencies (slopsquatting) | Attackers register package names models hallucinate; ~1 in 5 AI-recommended packages didn't exist in one study; 43% of hallucinated names recurred on every repeat; agents install them themselves; Jan 2026 `react-codeshift` case spread via agent skills — [Trend Micro](https://www.trendmicro.com/vinfo/tr/security/news/cybercrime-and-digital-threats/slopsquatting-when-ai-agents-hallucinate-malicious-packages), [TechTarget](https://www.techtarget.com/it-strategy/feature/Slopsquatting-explained-When-AI-code-turns-malicious), [The Register](https://www.theregister.com/2025/04/12/ai_code_suggestions_sabotage_supply_chain/). OWASP ASI04 "Agentic Supply Chain Vulnerabilities" — [Palo Alto summary](https://paloaltonetworks.com/blog/cloud-security/owasp-agentic-ai-security/) | **Missing** (as a practice). No hit for "supply chain", "slopsquat", "hallucinated package". Nearest: `01` compromised dependency reading `.env`; `08` "kept dependencies minimal and vendored". Skills/plugins/MCP servers as supply chain also not discussed. | **L7** code review checklist: "every new dependency: does it exist, is it the intended one, pinned in lockfile?"; **L1**: treat third-party skills/plugins/MCP servers as dependencies (read before install). |
| 5 | Reviewing agent-run commands / security review of agent code | "You're responsible for reviewing proposed code and commands for safety before approval"; `/security-review`, security-guidance plugin — [security](https://code.claude.com/docs/en/security) | **Covered (L7).** `07`: "/security-review locally before you push", "Security review that can block", Cloudflare security-audit skill. | Fine; add pointer from L1 security section. |
| 6 | MCP servers: when to use, risks, context cost | "If that system has a CLI, that's usually the easiest way in… For systems without a CLI, there's MCP"; connected servers add tool names to context even when unused, so turn off unneeded ones — [best practices](https://code.claude.com/docs/en/best-practices). Tool definitions consumed 134K tokens before optimization; Jira server ~17K — [Anthropic advanced tool use](https://anthropic.com/engineering/advanced-tool-use); code-execution pattern cut one workflow 150K→2K tokens — [Anthropic code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp). Anthropic "does not security-audit or manage any MCP server"; `.mcp.json` doesn't show every server a session loads — [security](https://code.claude.com/docs/en/security). MCP makes trifecta easy to assemble — [Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) | **Partly.** Cost: `00`: "MCP tools are often the biggest avoidable cost." Uses: `06` iOS/Android MCP; `07` code-review-graph over MCP; `08` "Give the agent your telemetry through an MCP server." `05`: "Plugins and connectors reach the tracker, chat and GitHub." Theory only in `a-`. `a-agent-theory` gap line: "nothing in your notes compares MCP with plain CLI tools". No trust/risk guidance. | **L1** steering table: add "MCP vs CLI" row (CLI first; MCP when no CLI; disable unused; trust only known providers; project `.mcp.json` approval). Risk part goes in the new security section. |
| 7 | Cost/token management, model selection | `/usage` breaks down by skill, subagent, plugin, MCP; `/clear` between unrelated tasks; Sonnet cheaper for routine, Haiku for simple subagents; `max` effort tends to overthink on ordinary tasks; `--max-turns`/`--max-budget-usd` for unattended runs — [best practices](https://code.claude.com/docs/en/best-practices) | **Covered (L0, L5).** `00`: "/usage (also /cost) shows what a session cost…", price table "Sonnet 5.5 $2 / $10 Well-scoped tasks", "Don't switch models mid-session. The cache belongs to the model", "Cheap subagent… model: haiku". `05`: "A turn or spend limit. For scheduled runs, cap at three to five times a normal run's cost." | Fine. Add one line on `--max-budget-usd` with `-p`. |
| 8 | Rate/usage limits | Subagents "count against the same usage as your main conversation" — [best practices](https://code.claude.com/docs/en/best-practices) | **Missing** (no hit for "rate limit" / "usage limit"). Spend limits covered (`00`: "scoped permissions and spend limits"). | One line in **L5** (parallel agents burn plan limits faster). Low priority. |
| 9 | Legacy/brownfield codebases | Addy Osmani (Sep 2026): zone the codebase green/yellow/red; "Lock today's behavior before you let anything improve it" (characterization tests, and not in the same session that makes them pass); start with zero-risk work (explain, mechanical transforms, dead-code inventory); save a cited comprehension memo; migration done "when the new path works and the old dependency is demonstrably gone" — [Addy Osmani, Brownfield Agentic Engineering](https://addyosmani.com/blog/brownfield-agentic-engineering/). DORA 2025: teams with loosely coupled architecture and fast feedback gain; tightly coupled systems see little or no benefit — [DORA 2025 via Google blog](https://blog.google/technology/developers/dora-report-2025/). Code intelligence plugin lets Claude jump to definitions instead of reading many files — [best practices](https://code.claude.com/docs/en/best-practices) | **Partly / mostly missing.** No hit for "brownfield"/"existing codebase"/"onboard". Pieces exist: `03` migration recipe ("one subagent per fix in its own worktree; an adversarial review; then merge"), `/batch`; `01` "an unreferenced legacy service" as a gotcha; `03` gap: "how to slice data migrations". Course project (Cadence) appears greenfield. | New section in **L3 Planning** ("Starting in an existing codebase": research pass → memo, zones, characterization tests) + a TDD tie-in in **L4** (characterization tests). Addy is a course-default source, so this fits the README's tie-break rule. |
| 10 | Headless/CI agents, GitHub Actions, scheduled/background agents | `claude -p` runs once and exits, "which is how Claude Code ends up in CI jobs, git hooks, and shell loops"; `--bare`; `/loop`, `/schedule`; "protect `main` with a GitHub branch rule the task can't bypass" and "watch the first few runs" — [best practices](https://code.claude.com/docs/en/best-practices). GitHub Action: `@claude` mentions, review workflow, only users with write access trigger runs, bots rejected unless allowed, cost controls (`--max-turns`, timeouts, concurrency) — [GitHub Actions docs](https://code.claude.com/docs/en/github-actions). A `-p` session shows neither the workspace trust nor `.mcp.json` prompt — [security](https://code.claude.com/docs/en/security) | **Partly.** `05`: "GitHub Actions keeps a loop running after you close the laptop", "Automations start the loop on a schedule or an event", skills `loop`, `schedule`; spend caps for scheduled runs. `08`: /ship watches PR up to 7 days. `08`: "triaged by a scheduled agent". No hit for `claude -p`/headless except a skill name in `06`. No branch-protection advice. | **L5**: worked example `claude -p` in a script + GitHub Action review/`@claude` workflow + "protect main, watch first runs". **L8**: agent-written PRs (who reviews, labels, attribution). |
| 11 | Team adoption: shared CLAUDE.md, settings, review policy, measuring impact | Team security: managed settings, "Share approved permission configurations through version control", "Monitor Claude Code usage through OpenTelemetry metrics" — [security](https://code.claude.com/docs/en/security); analytics dashboard — [GitHub Actions docs](https://code.claude.com/docs/en/github-actions). DORA 2025: 90% use AI; AI linked to higher throughput but **lower delivery stability**; "AI is an amplifier"; seven-capability AI model — [Google blog](https://blog.google/technology/developers/dora-report-2025/), [DORA](https://dora.dev/dora-report-2025/). METR 2025 RCT: experienced OSS devs 19% slower while believing they were ~20% faster; Feb 2026 update suggests speedup now but wide intervals and METR flags its method as compromised — [METR 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), [METR 2026 update](https://metr.org/blog/2026-02-24-uplift-update/) | **Partly.** `01`: "In monorepos, give each team a subdirectory CLAUDE.md… Org-wide policy can be deployed as a managed CLAUDE.md via MDM", "commit deny rules", memory triage "team-wide and still true". `05`: "Commits carry a Claude-Session trailer linking to the transcript". `07`: GitClear numbers. No hit for DORA, METR, OpenTelemetry, analytics. `10` gap: "any research on parallel agents and productivity". | **L10** (or L8): "Measuring whether it helps" — DORA stability finding, METR perception gap, measure delivery metrics not felt speed. **L1**: commit `.claude/settings.json` + project skills as team artifacts. |
| 12 | Context engineering and compaction | Current docs: 1M window + auto-compaction make running out rare; `/clear` still worth it; "Use subagents to protect your context window" is listed as old advice — [best practices, "What you can stop doing"](https://code.claude.com/docs/en/best-practices) | **Covered, with framing to update (L0, L1).** `00`: "Context rot: the smart zone and the dumb zone", "Compacting by habit… Tell it what to keep", "/compact keep the failing test names…", compaction cost ~$0.25 at 150K; `01` steering table "After compaction" column. | **Flag (possibly outdated):** L0 "smart zone/dumb zone" and "write spec, clear, start in the smart zone" remain good hygiene, but add the docs' 2026 position that the window is rarely the binding constraint; the reason to `/clear` is focus and cost. Also `01` "Facts it needs all the time: … monorepo layout" sits against the docs' "Describe your architecture and file layout in CLAUDE.md" now listed as old advice ("Claude reads the repo itself"). |
| 13 | Multi-agent orchestration | Subagents cost tokens and can be slower; "A fresh reviewer does help" vs. "Delegate to a subagent for a better answer" (old advice) — [best practices](https://code.claude.com/docs/en/best-practices) | **Covered (L5, L3).** `05`: "Multi-agent systems almost always cost more. On CooperBench…", orchestration levels, "low single digit" parallel agents; `03` parallel vs serial debate. | Fine. |
| 14 | Git worktrees | `claude -w`, `.worktreeinclude` for gitignored files like `.env`, cleanup of `-p --worktree` runs, `/batch` 5–30 units each in own worktree — [best practices](https://code.claude.com/docs/en/best-practices) | **Covered (L3, L5).** `05`: "Worktrees give each run its own checkout"; `03`: "/batch splits 5 to 30 tasks into separate worktrees with one PR each"; `05` gap: "merging parallel branches in practice". | Add `.worktreeinclude` / fresh-checkout gotcha (no `.env`, no deps) to L5. |
| 15 | Frontend/UI work (browser verification, screenshots) | Give Claude "a browser screenshot next to the mockup"; ask for evidence (the screenshot) — [best practices](https://code.claude.com/docs/en/best-practices); paste a screenshot of the design into the prompt (same) | **Covered for verification (L6), partly for build.** `06`: "boots the app, drives it like a user… the Chrome extension or Chrome DevTools Protocol for web", "Browser verification: the Claude in Chrome extension"; `01` playwright skill row; `04`/`05`: prove "the boring 80%" with "a passing test or a screenshot". No hit for mockup-as-input, visual regression, accessibility checks. | Small addition to **L6**: screenshot-vs-mockup loop and a11y check (agent-skills `accessibility-engineering` exists). |
| 16 | Data privacy | Consumer plans (Free/Pro/Max/Ultra): training on Claude Code data if setting on, 5-year retention if opted in, 30 days if not; commercial (Team/Enterprise/API): no training under commercial terms, 30-day standard, ZDR on request; `/feedback` transcripts kept 5 years; local plaintext transcripts 30 days (`cleanupPeriodDays`) — [data usage](https://code.claude.com/docs/en/data-usage). 81% of SO 2025 agent respondents have security/privacy concerns — [InfoWorld on SO 2025](https://www.infoworld.com/article/4031673/) | **Missing** as a practice. Only `08` (privacy rule in a story) and `a-` (PrivacyLens). | One box in **L1** ("What leaves your machine"): plan type decides training/retention; don't paste customer data; transcripts on disk. |
| 17 | Licensing / IP of agent-written code | Predominantly AI-generated code without meaningful human authorship likely not copyrightable under current US doctrine (not settled) — [O'Reilly](https://oreilly.com/radar/who-owns-the-code-claude-wrote); Red Hat suggests disclosing substantial AI contributions — [Red Hat](https://www.redhat.com/en/blog/ai-assisted-development-and-open-source-navigating-legal-issues); QEMU banned AI-generated contributions in 2025 (per search summary, via [TechTarget](https://www.techtarget.com/ai/tip/Does-AI-generated-code-violate-open-source-licenses)) | **Missing** (no hit for "licen"). | Short note in **L8** (shipping: check the target project's AI-contribution policy; disclose) or **L10**. Low priority for a 101. |
| 18 | Trust calibration / complacency | Thoughtworks Radar "Complacency with AI-generated code" (Hold): agents make larger change sets harder to review; reinforce TDD and static analysis — [Thoughtworks](https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code). SO 2025: trust in AI accuracy fell to 29%; only 38% of agent users say agents improved code quality — [Stack Overflow blog](https://stackoverflow.blog/2025/07/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/), [InfoWorld](https://www.infoworld.com/article/4031673/) | **Covered (L7, L10).** `10` "cognitive surrender", `07` GitClear numbers, `06` evidence before claims. | Fine; could cite DORA stability finding next to GitClear in L7. |

### Inferences
- Security is the largest gap relative to practitioner consensus: OWASP, Anthropic docs and Willison all treat untrusted input and supply chain as first-order concerns, while the course treats security mostly as "block `.env` + `/security-review`". Because auto mode is now the default start mode, a 101 course should explain what the classifier does and doesn't protect against.
- The course is built around a greenfield project, but most working engineers use agents in existing code. Addy Osmani's brownfield post (a course-default source) gives a ready-made section.
- Team/CI topics are touched as tools (`/schedule`, GitHub Actions, /ship) but not as practice (who may trigger, branch protection, how agent PRs are reviewed, how to measure impact).

### Gaps
- I could not fetch the full OWASP ASI01–ASI10 list (the page gives only a download link); ASI01/ASI04 names come from a vendor summary.
- No Anthropic primary source specifically on brownfield onboarding was found in this pass; Addy's post and practitioner blogs carry it.
- Stack Overflow trust figures differ by outlet (29%/33%/46% framings); the blog's 29% is cited, but check the survey page before quoting.
- No 2026 Stack Overflow survey results found in this pass.

## Security: prompt injection, permissions, sandboxing, secrets, supply chain

### Takeaway
Partly covered: L1 teaches deny rules, hooks and the sandbox well, but there is no threat model for untrusted inputs (issues, web pages, MCP outputs, third-party skills), and no supply-chain check for agent-added dependencies.

### Cited Findings
- Lethal trifecta: private data + untrusted content + external communication; guardrail products are unreliable — [Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
- Claude Code untrusted-content practices: review commands, avoid piping untrusted content, verify critical-file changes, use VMs for external web work; WebFetch passes a model's summary, not the raw page — [Claude Code security](https://code.claude.com/docs/en/security)
- Rules match tool calls, not intent; a script that opens `.env` bypasses a `Read` rule; a WebFetch domain deny does nothing about `curl` unless sandbox is on — [best practices](https://code.claude.com/docs/en/best-practices)
- Course evidence: `01-workshop-setup.html` deny rules, sandbox, PreToolUse `.env` exercise; single prompt-injection mention (see matrix row 1).
- Slopsquatting stats and the react-codeshift case — [Trend Micro](https://www.trendmicro.com/vinfo/tr/security/news/cybercrime-and-digital-threats/slopsquatting-when-ai-agents-hallucinate-malicious-packages), [TechTarget](https://www.techtarget.com/it-strategy/feature/Slopsquatting-explained-When-AI-code-turns-malicious)

### Inferences
- A compact "security for agent users" section (trifecta check, untrusted-input list, dependency check, third-party skill/MCP vetting) would close most of this without a new lesson.

### Gaps
- No measured data found on how often prompt injection hits coding agents in practice (vs. demos).

## MCP servers and connectors

### Takeaway
Partly covered: the course notes MCP's token cost and uses MCP in examples, but gives no "CLI first, MCP when needed" rule and no trust guidance.

### Cited Findings
- CLI first, MCP for systems without a CLI; disable unused servers — [best practices](https://code.claude.com/docs/en/best-practices)
- Tool-definition overhead 134K tokens; ~17K for a Jira server — [Anthropic advanced tool use](https://anthropic.com/engineering/advanced-tool-use); 150K→2K with code execution — [Anthropic](https://www.anthropic.com/engineering/code-execution-with-mcp)
- Anthropic doesn't audit MCP servers; use your own or trusted providers — [security](https://code.claude.com/docs/en/security)

### Inferences
- The course's own gap note (`a-agent-theory.html`: "nothing in your notes compares MCP with plain CLI tools") is answered by the current Claude Code best-practices page.

### Gaps
- None material.

## Cost, tokens, model selection, rate limits

### Takeaway
Well covered (L0, L5). Only rate/usage-limit behaviour and `--max-budget-usd` are absent.

### Cited Findings
- See matrix row 7 — [best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- No change needed beyond one line.

### Gaps
- None.

## Existing/legacy codebases

### Takeaway
Mostly missing. The course has a migration recipe and `/batch` but no onboarding/brownfield workflow.

### Cited Findings
- Zones, characterization tests, comprehension memo, migration completion criteria — [Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)
- Tight coupling limits AI gains — [DORA 2025](https://blog.google/technology/developers/dora-report-2025/)
- Practitioner reports (not peer-reviewed): agent fixes the caller and breaks unseen downstream services; preprint raising coverage 0.85%→16.78% with characterization-first workflow — [Tian Pan](https://tianpan.co/blog/2026/04/19/ai-coding-agents-brownfield-legacy-code), [Zenodo preprint](https://zenodo.org/records/19640171)

### Inferences
- Best fit is L3 (plan) + L4 (characterization tests), using Addy as the default per course rules.

### Gaps
- No Anthropic primary doc found specifically on onboarding to a large legacy repo.

## Headless/CI, scheduled agents, agent PRs in teams

### Takeaway
Partly covered as tool names; missing the operational guardrails (who triggers, branch protection, first-run supervision, `-p` skips trust prompts).

### Cited Findings
- See matrix row 10 — [best practices](https://code.claude.com/docs/en/best-practices), [GitHub Actions](https://code.claude.com/docs/en/github-actions), [security](https://code.claude.com/docs/en/security)

### Inferences
- One worked example in L5 (`claude -p` + Action + branch rule) covers it.

### Gaps
- No survey data found on how teams review agent-authored PRs.

## Team adoption and measuring impact

### Takeaway
Partly covered (shared/managed CLAUDE.md, commit deny rules); measuring impact (DORA, METR) is missing.

### Cited Findings
- See matrix row 11 — [DORA](https://dora.dev/dora-report-2025/), [METR 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), [METR 2026](https://metr.org/blog/2026-02-24-uplift-update/), [security (team section)](https://code.claude.com/docs/en/security)
- DORA 2025: 61% "never" used an autonomous agent mode; 30% trust AI "a little" or "not at all" — [Google blog](https://blog.google/technology/developers/dora-report-2025/)

### Inferences
- The perception gap (METR) and the stability drop (DORA) are the strongest evidence for the course's own L6/L7 themes and are worth citing there.

### Gaps
- DORA 2025 surveyed adoption mostly pre-2026; agent usage has likely grown since (unverified).

## Context engineering, compaction, orchestration, worktrees

### Takeaway
Covered. Flag lesson 0's "smart zone / dumb zone" emphasis and lesson 1's "monorepo layout" CLAUDE.md row against the 2026 docs' "What you can stop doing" table.

### Cited Findings
- "The context window is your main constraint, manage it aggressively" and "Describe your architecture and file layout in CLAUDE.md" are listed as old advice — [best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- Keep the lesson 0 material (it is evidence-backed), but add the current default so learners don't over-manage context.

### Gaps
- None.

## Frontend/UI work

### Takeaway
Covered for verification (L6 browser checks); thin on design-to-code (mockup as input, visual diff, accessibility).

### Cited Findings
- Screenshot next to mockup as the check; paste design screenshots into prompts — [best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- A small L6 addition suffices.

### Gaps
- No practitioner data found on visual-regression tooling with agents in this pass.

## Data privacy and licensing

### Takeaway
Missing. Both deserve a short box rather than a lesson.

### Cited Findings
- See matrix rows 16–17 — [data usage](https://code.claude.com/docs/en/data-usage), [O'Reilly](https://oreilly.com/radar/who-owns-the-code-claude-wrote), [Red Hat](https://www.redhat.com/en/blog/ai-assisted-development-and-open-source-navigating-legal-issues)

### Inferences
- Plan type (consumer vs commercial) is the single most useful fact for learners.

### Gaps
- Licensing law is unsettled; no court or Copyright Office ruling on license contamination found.
